USE uneeq_ecommerce;

-- Monthly sales growth
WITH monthly_sales AS (
    SELECT
        DATE_FORMAT(
            o.order_purchase_timestamp, '%Y-%m'
        ) AS sales_month,
        ROUND(SUM(oi.price), 2) AS total_sales
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
        AND o.order_purchase_timestamp >= '2017-01-01'
        AND o.order_purchase_timestamp < '2018-09-01'
    GROUP BY sales_month
),
monthly_comparison AS (
    SELECT
        sales_month,
        total_sales,
        LAG(total_sales) OVER (
            ORDER BY sales_month
        ) AS previous_month_sales
    FROM monthly_sales
)
SELECT
    sales_month,
    total_sales,
    previous_month_sales,
    ROUND(
        (total_sales - previous_month_sales)
        * 100.0 / NULLIF(previous_month_sales, 0),
        2
    ) AS monthly_growth_pct
FROM monthly_comparison
ORDER BY sales_month;

-- Cumulative sales
WITH monthly_sales AS (
    SELECT
        DATE_FORMAT(
            o.order_purchase_timestamp, '%Y-%m'
        ) AS sales_month,
        ROUND(SUM(oi.price), 2) AS total_sales
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY sales_month
)
SELECT
    sales_month,
    total_sales,
    ROUND(
        SUM(total_sales) OVER (
            ORDER BY sales_month
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
        ), 2
    ) AS cumulative_sales
FROM monthly_sales
ORDER BY sales_month;

-- Year-over-year growth
WITH yearly_sales AS (
    SELECT
        YEAR(o.order_purchase_timestamp) AS sales_year,
        COUNT(DISTINCT o.order_id) AS total_orders,
        COUNT(*) AS units_sold,
        SUM(oi.price) AS total_sales
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
        AND YEAR(o.order_purchase_timestamp) IN (2017, 2018)
        AND MONTH(o.order_purchase_timestamp) <= 8
    GROUP BY sales_year
)
SELECT
    a.sales_year AS previous_year,
    b.sales_year AS current_year,
    ROUND(a.total_sales, 2) AS previous_sales,
    ROUND(b.total_sales, 2) AS current_sales,
    ROUND(
        (b.total_sales - a.total_sales)
        * 100.0 / NULLIF(a.total_sales, 0),
        2
    ) AS sales_growth_pct,
    a.total_orders AS previous_orders,
    b.total_orders AS current_orders,
    ROUND(
        (b.total_orders - a.total_orders)
        * 100.0 / NULLIF(a.total_orders, 0),
        2
    ) AS order_growth_pct,
    ROUND(
        (b.units_sold - a.units_sold)
        * 100.0 / NULLIF(a.units_sold, 0),
        2
    ) AS unit_growth_pct
FROM yearly_sales a
JOIN yearly_sales b
    ON b.sales_year = a.sales_year + 1;

-- Customer segmentation
WITH customer_sales AS (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS total_orders,
        SUM(oi.price) AS total_spending
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
),
customer_segments AS (
    SELECT
        customer_unique_id,
        total_orders,
        total_spending,
        NTILE(4) OVER (
            ORDER BY total_spending DESC,
                     customer_unique_id
        ) AS segment
    FROM customer_sales
)
SELECT
    CASE segment
        WHEN 1 THEN 'High value'
        WHEN 2 THEN 'Medium-high value'
        WHEN 3 THEN 'Medium-low value'
        WHEN 4 THEN 'Low value'
    END AS customer_segment,
    COUNT(*) AS total_customers,
    ROUND(MIN(total_spending), 2) AS minimum_spending,
    ROUND(MAX(total_spending), 2) AS maximum_spending,
    ROUND(AVG(total_spending), 2) AS average_spending,
    ROUND(SUM(total_spending), 2) AS total_sales,
    ROUND(
        SUM(total_spending) * 100.0 /
        SUM(SUM(total_spending)) OVER (),
        2
    ) AS sales_share_pct,
    ROUND(
        SUM(total_orders > 1) * 100.0 / COUNT(*),
        2
    ) AS repeat_customer_rate
FROM customer_segments
GROUP BY segment
ORDER BY segment;

-- Payment reconciliation
WITH item_totals AS (
    SELECT
        order_id,
        SUM(price) AS merchandise_value,
        SUM(freight_value) AS freight_value
    FROM order_items
    GROUP BY order_id
),
payment_totals AS (
    SELECT
        order_id,
        SUM(payment_value) AS payment_value
    FROM payments
    GROUP BY order_id
),
reconciliation AS (
    SELECT
        o.order_id,
        i.merchandise_value + i.freight_value
            AS expected_value,
        p.payment_value,
        COALESCE(p.payment_value, 0) -
            (i.merchandise_value + i.freight_value)
            AS difference,
        CASE
            WHEN p.order_id IS NULL
                THEN 'Missing payment'
            WHEN ABS(
                p.payment_value -
                (i.merchandise_value + i.freight_value)
            ) <= 0.01
                THEN 'Matched'
            WHEN p.payment_value >
                i.merchandise_value + i.freight_value
                THEN 'Above expected'
            ELSE 'Below expected'
        END AS reconciliation_status
    FROM orders o
    JOIN item_totals i ON o.order_id = i.order_id
    LEFT JOIN payment_totals p
        ON o.order_id = p.order_id
    WHERE o.order_status = 'delivered'
)
SELECT
    reconciliation_status,
    COUNT(*) AS total_orders,
    ROUND(SUM(expected_value), 2) AS expected_value,
    ROUND(SUM(COALESCE(payment_value, 0)), 2)
        AS recorded_payments,
    ROUND(SUM(difference), 2) AS total_difference
FROM reconciliation
GROUP BY reconciliation_status
ORDER BY total_orders DESC;

-- Category rankings
WITH category_sales AS (
    SELECT
        COALESCE(
            ct.product_category_name_english,
            p.product_category_name,
            'Unknown'
        ) AS category,
        COUNT(*) AS units_sold,
        SUM(oi.price) AS total_sales
    FROM order_items oi
    JOIN orders o ON oi.order_id = o.order_id
    JOIN products p ON oi.product_id = p.product_id
    LEFT JOIN category_translation ct
        ON p.product_category_name =
           ct.product_category_name
    WHERE o.order_status = 'delivered'
    GROUP BY category
)
SELECT
    category,
    units_sold,
    ROUND(total_sales, 2) AS total_sales,
    DENSE_RANK() OVER (
        ORDER BY total_sales DESC
    ) AS sales_rank,
    DENSE_RANK() OVER (
        ORDER BY units_sold DESC
    ) AS volume_rank,
    ROUND(
        total_sales * 100.0 /
        SUM(total_sales) OVER (),
        2
    ) AS sales_share_pct
FROM category_sales
ORDER BY sales_rank
LIMIT 15;
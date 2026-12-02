USE uneeq_ecommerce;

-- Order performance
SELECT
    COUNT(*) AS total_orders,
    SUM(order_status = 'delivered') AS delivered_orders,
    SUM(order_status = 'canceled') AS canceled_orders,
    ROUND(
        SUM(order_status = 'delivered') * 100.0 / COUNT(*),
        2
    ) AS delivery_completion_rate,
    ROUND(
        SUM(order_status = 'canceled') * 100.0 / COUNT(*),
        2
    ) AS cancellation_rate
FROM orders;

-- Sales performance
SELECT
    ROUND(SUM(oi.price), 2) AS total_sales,
    ROUND(SUM(oi.freight_value), 2) AS total_freight,
    COUNT(*) AS units_sold,
    COUNT(DISTINCT o.order_id) AS completed_orders,
    ROUND(
        SUM(oi.price) / COUNT(DISTINCT o.order_id),
        2
    ) AS average_order_value
FROM order_items oi
JOIN orders o ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered';

-- Purchasing customers
SELECT
    COUNT(DISTINCT c.customer_unique_id) AS unique_customers
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_status = 'delivered';

-- Payment value
SELECT
    ROUND(SUM(p.payment_value), 2) AS total_payment_value
FROM payments p
JOIN orders o ON p.order_id = o.order_id
WHERE o.order_status = 'delivered';
-- Monthly sales
SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS sales_month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(*) AS units_sold,
    ROUND(SUM(oi.price), 2) AS total_sales,
    ROUND(SUM(oi.freight_value), 2) AS total_freight,
    ROUND(
        SUM(oi.price) / COUNT(DISTINCT o.order_id),
        2
    ) AS average_order_value
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY sales_month
ORDER BY sales_month;

-- Yearly sales
SELECT
    YEAR(o.order_purchase_timestamp) AS sales_year,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(*) AS units_sold,
    ROUND(SUM(oi.price), 2) AS total_sales,
    ROUND(
        SUM(oi.price) / COUNT(DISTINCT o.order_id),
        2
    ) AS average_order_value
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY sales_year
ORDER BY sales_year;

-- Top five sales months
SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS sales_month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS total_sales
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY sales_month
ORDER BY total_sales DESC
LIMIT 5;

-- Top categories by sales
SELECT
    COALESCE(
        ct.product_category_name_english,
        p.product_category_name,
        'Unknown'
    ) AS category,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(*) AS units_sold,
    ROUND(SUM(oi.price), 2) AS total_sales,
    ROUND(AVG(oi.price), 2) AS average_price
FROM order_items oi
JOIN orders o ON oi.order_id = o.order_id
JOIN products p ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY category
ORDER BY total_sales DESC
LIMIT 10;

-- Top categories by units sold
SELECT
    COALESCE(
        ct.product_category_name_english,
        p.product_category_name,
        'Unknown'
    ) AS category,
    COUNT(*) AS units_sold,
    ROUND(SUM(oi.price), 2) AS total_sales
FROM order_items oi
JOIN orders o ON oi.order_id = o.order_id
JOIN products p ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY category
ORDER BY units_sold DESC
LIMIT 10;

-- Top products by sales
SELECT
    p.product_id,
    COALESCE(
        ct.product_category_name_english,
        p.product_category_name,
        'Unknown'
    ) AS category,
    COUNT(*) AS units_sold,
    ROUND(SUM(oi.price), 2) AS total_sales
FROM order_items oi
JOIN orders o ON oi.order_id = o.order_id
JOIN products p ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY p.product_id, category
ORDER BY total_sales DESC
LIMIT 10;

-- Sales by state
SELECT
    c.customer_state AS state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT c.customer_unique_id) AS unique_customers,
    COUNT(*) AS units_sold,
    ROUND(SUM(oi.price), 2) AS total_sales,
    ROUND(
        SUM(oi.price) / COUNT(DISTINCT o.order_id),
        2
    ) AS average_order_value
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_state
ORDER BY total_sales DESC;

-- Top cities by sales
SELECT
    c.customer_city AS city,
    c.customer_state AS state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT c.customer_unique_id) AS unique_customers,
    ROUND(SUM(oi.price), 2) AS total_sales
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_city, c.customer_state
ORDER BY total_sales DESC
LIMIT 10;

-- Freight cost by state
SELECT
    c.customer_state AS state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(oi.freight_value), 2) AS total_freight,
    ROUND(
        SUM(oi.freight_value) / COUNT(DISTINCT o.order_id),
        2
    ) AS average_freight_per_order,
    ROUND(
        SUM(oi.freight_value) * 100.0 /
        NULLIF(SUM(oi.price), 0),
        2
    ) AS freight_to_sales_pct
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_state
ORDER BY average_freight_per_order DESC;

-- Customer retention
SELECT
    COUNT(*) AS total_customers,
    SUM(order_count = 1) AS one_time_customers,
    SUM(order_count > 1) AS repeat_customers,
    ROUND(
        SUM(order_count > 1) * 100.0 / COUNT(*),
        2
    ) AS repeat_customer_rate
FROM (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS order_count
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
) AS customer_orders;

-- Purchase frequency
SELECT
    order_count,
    COUNT(*) AS total_customers
FROM (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS order_count
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
) AS customer_orders
GROUP BY order_count
ORDER BY order_count;

-- Top customers by spending
SELECT
    c.customer_unique_id,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(*) AS units_purchased,
    ROUND(SUM(oi.price), 2) AS total_spending,
    ROUND(
        SUM(oi.price) / COUNT(DISTINCT o.order_id),
        2
    ) AS average_order_value
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_unique_id
ORDER BY total_spending DESC
LIMIT 10;

-- Top sellers by sales
SELECT
    s.seller_id,
    s.seller_city,
    s.seller_state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(*) AS units_sold,
    ROUND(SUM(oi.price), 2) AS total_sales
FROM sellers s
JOIN order_items oi ON s.seller_id = oi.seller_id
JOIN orders o ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY s.seller_id, s.seller_city, s.seller_state
ORDER BY total_sales DESC
LIMIT 10;

-- Seller performance by state
SELECT
    s.seller_state AS state,
    COUNT(DISTINCT s.seller_id) AS active_sellers,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(*) AS units_sold,
    ROUND(SUM(oi.price), 2) AS total_sales,
    ROUND(
        SUM(oi.price) / COUNT(DISTINCT s.seller_id),
        2
    ) AS average_sales_per_seller
FROM sellers s
JOIN order_items oi ON s.seller_id = oi.seller_id
JOIN orders o ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY s.seller_state
ORDER BY total_sales DESC;

-- Seller participation
SELECT
    COUNT(*) AS total_sellers,
    SUM(order_count > 0) AS active_sellers,
    SUM(order_count = 0) AS inactive_sellers,
    ROUND(
        SUM(order_count > 0) * 100.0 / COUNT(*),
        2
    ) AS active_seller_rate
FROM (
    SELECT
        s.seller_id,
        COUNT(DISTINCT o.order_id) AS order_count
    FROM sellers s
    LEFT JOIN order_items oi
        ON s.seller_id = oi.seller_id
    LEFT JOIN orders o
        ON oi.order_id = o.order_id
        AND o.order_status = 'delivered'
    GROUP BY s.seller_id
) AS seller_orders;

-- Payment methods
SELECT
    p.payment_type,
    COUNT(*) AS payment_records,
    COUNT(DISTINCT p.order_id) AS total_orders,
    ROUND(SUM(p.payment_value), 2) AS total_payment_value,
    ROUND(AVG(p.payment_value), 2) AS average_payment_value
FROM payments p
JOIN orders o ON p.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY p.payment_type
ORDER BY total_payment_value DESC;

-- Credit card installments
SELECT
    p.payment_installments AS installments,
    COUNT(*) AS payment_records,
    COUNT(DISTINCT p.order_id) AS total_orders,
    ROUND(SUM(p.payment_value), 2) AS total_payment_value,
    ROUND(AVG(p.payment_value), 2) AS average_payment_value
FROM payments p
JOIN orders o ON p.order_id = o.order_id
WHERE o.order_status = 'delivered'
    AND p.payment_type = 'credit_card'
    AND p.payment_installments > 0
GROUP BY p.payment_installments
ORDER BY installments;

-- Multiple payment methods
SELECT
    COUNT(*) AS total_orders,
    SUM(method_count = 1) AS single_method_orders,
    SUM(method_count > 1) AS multiple_method_orders,
    ROUND(
        SUM(method_count > 1) * 100.0 / COUNT(*),
        2
    ) AS multiple_method_rate
FROM (
    SELECT
        p.order_id,
        COUNT(DISTINCT p.payment_type) AS method_count
    FROM payments p
    JOIN orders o ON p.order_id = o.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY p.order_id
) AS order_payments;

-- Delivery performance
SELECT
    COUNT(*) AS evaluated_orders,
    ROUND(AVG(
        TIMESTAMPDIFF(
            HOUR,
            order_purchase_timestamp,
            order_delivered_customer_date
        ) / 24.0
    ), 2) AS average_delivery_days,
    SUM(
        DATE(order_delivered_customer_date) <=
        DATE(order_estimated_delivery_date)
    ) AS on_time_orders,
    SUM(
        DATE(order_delivered_customer_date) >
        DATE(order_estimated_delivery_date)
    ) AS late_orders,
    ROUND(
        SUM(
            DATE(order_delivered_customer_date) <=
            DATE(order_estimated_delivery_date)
        ) * 100.0 / COUNT(*),
        2
    ) AS on_time_delivery_rate
FROM orders
WHERE order_status = 'delivered'
    AND order_delivered_customer_date IS NOT NULL
    AND order_estimated_delivery_date IS NOT NULL
    AND order_delivered_customer_date >=
        order_purchase_timestamp;

-- Delivery delays
SELECT
    COUNT(*) AS late_orders,
    ROUND(AVG(
        DATEDIFF(
            order_delivered_customer_date,
            order_estimated_delivery_date
        )
    ), 2) AS average_delay_days,
    MAX(
        DATEDIFF(
            order_delivered_customer_date,
            order_estimated_delivery_date
        )
    ) AS maximum_delay_days
FROM orders
WHERE order_status = 'delivered'
    AND DATE(order_delivered_customer_date) >
        DATE(order_estimated_delivery_date)
    AND order_delivered_customer_date >=
        order_purchase_timestamp;

-- Delivery performance by state
SELECT
    c.customer_state AS state,
    COUNT(*) AS evaluated_orders,
    ROUND(AVG(
        TIMESTAMPDIFF(
            HOUR,
            o.order_purchase_timestamp,
            o.order_delivered_customer_date
        ) / 24.0
    ), 2) AS average_delivery_days,
    SUM(
        DATE(o.order_delivered_customer_date) >
        DATE(o.order_estimated_delivery_date)
    ) AS late_orders,
    ROUND(
        SUM(
            DATE(o.order_delivered_customer_date) >
            DATE(o.order_estimated_delivery_date)
        ) * 100.0 / COUNT(*),
        2
    ) AS late_delivery_rate
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
    AND o.order_delivered_customer_date IS NOT NULL
    AND o.order_estimated_delivery_date IS NOT NULL
    AND o.order_delivered_customer_date >=
        o.order_purchase_timestamp
GROUP BY c.customer_state
ORDER BY average_delivery_days DESC;

-- Review score distribution
SELECT
    review_score,
    COUNT(*) AS total_reviews,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM reviews),
        2
    ) AS review_percentage
FROM reviews
GROUP BY review_score
ORDER BY review_score;

-- Customer satisfaction
SELECT
    COUNT(*) AS total_reviews,
    COUNT(DISTINCT order_id) AS reviewed_orders,
    ROUND(AVG(review_score), 2) AS average_review_score,
    SUM(review_score >= 4) AS positive_reviews,
    SUM(review_score = 3) AS neutral_reviews,
    SUM(review_score <= 2) AS negative_reviews,
    ROUND(
        SUM(review_score >= 4) * 100.0 / COUNT(*),
        2
    ) AS positive_review_rate
FROM reviews;

-- Delivery punctuality and reviews
WITH order_reviews AS (
    SELECT
        order_id,
        AVG(review_score) AS average_review_score
    FROM reviews
    GROUP BY order_id
)
SELECT
    CASE
        WHEN DATE(o.order_delivered_customer_date) <=
             DATE(o.order_estimated_delivery_date)
        THEN 'On time'
        ELSE 'Late'
    END AS delivery_status,
    COUNT(*) AS reviewed_orders,
    ROUND(AVG(r.average_review_score), 2)
        AS average_review_score,
    ROUND(
        SUM(r.average_review_score >= 4)
        * 100.0 / COUNT(*),
        2
    ) AS positive_review_rate
FROM orders o
JOIN order_reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
    AND o.order_delivered_customer_date IS NOT NULL
    AND o.order_estimated_delivery_date IS NOT NULL
    AND o.order_delivered_customer_date >=
        o.order_purchase_timestamp
GROUP BY delivery_status;
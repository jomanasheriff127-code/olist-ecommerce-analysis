USE uneeq_ecommerce;

-- Customer uniqueness
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT customer_id) AS unique_customer_ids,
    COUNT(DISTINCT customer_unique_id) AS unique_customers
FROM customers;

-- Order statuses
SELECT
    order_status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;

-- Dataset period
SELECT
    MIN(order_purchase_timestamp) AS first_order,
    MAX(order_purchase_timestamp) AS last_order
FROM orders;

-- Missing product information
SELECT
    COUNT(*) AS total_products,
    SUM(product_category_name IS NULL) AS missing_category,
    SUM(product_name_length IS NULL) AS missing_name_length,
    SUM(product_description_length IS NULL) AS missing_description,
    SUM(product_photos_qty IS NULL) AS missing_photos,
    SUM(product_weight_g IS NULL) AS missing_weight,
    SUM(product_length_cm IS NULL) AS missing_length,
    SUM(product_height_cm IS NULL) AS missing_height,
    SUM(product_width_cm IS NULL) AS missing_width
FROM products;

-- Missing order dates
SELECT
    COUNT(*) AS total_orders,
    SUM(order_approved_at IS NULL) AS missing_approval,
    SUM(order_delivered_carrier_date IS NULL) AS missing_shipping,
    SUM(order_delivered_customer_date IS NULL) AS missing_delivery
FROM orders;

-- Missing review information
SELECT
    COUNT(*) AS total_reviews,
    SUM(review_score IS NULL) AS missing_score,
    SUM(review_comment_title IS NULL) AS missing_title,
    SUM(review_comment_message IS NULL) AS missing_comment
FROM reviews;

-- Duplicate review IDs
SELECT
    COUNT(*) AS total_reviews,
    COUNT(DISTINCT review_id) AS unique_review_ids,
    COUNT(review_id) - COUNT(DISTINCT review_id) AS duplicate_ids
FROM reviews;

-- Geolocation uniqueness
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT geolocation_zip_code_prefix) AS unique_zip_codes
FROM geolocation;

-- Invalid review scores
SELECT COUNT(*) AS invalid_scores
FROM reviews
WHERE review_score NOT BETWEEN 1 AND 5
   OR review_score IS NULL;

-- Invalid prices and freight
SELECT
    SUM(price <= 0 OR price IS NULL) AS invalid_prices,
    SUM(freight_value < 0 OR freight_value IS NULL) AS invalid_freight
FROM order_items;

-- Payment validation
SELECT
    SUM(payment_value < 0) AS negative_payments,
    SUM(payment_value = 0) AS zero_payments,
    SUM(payment_installments = 0) AS zero_installments,
    SUM(payment_value IS NULL) AS missing_payments
FROM payments;

-- Missing dates in delivered orders
SELECT
    COUNT(*) AS delivered_orders,
    SUM(order_approved_at IS NULL) AS missing_approval,
    SUM(order_delivered_carrier_date IS NULL) AS missing_shipping,
    SUM(order_delivered_customer_date IS NULL) AS missing_delivery
FROM orders
WHERE order_status = 'delivered';

-- Repeated review IDs
SELECT
    review_id,
    COUNT(*) AS review_count,
    COUNT(DISTINCT order_id) AS distinct_orders,
    COUNT(DISTINCT review_score) AS distinct_scores
FROM reviews
GROUP BY review_id
HAVING COUNT(*) > 1
ORDER BY review_count DESC
LIMIT 10;

-- Unusual payments
SELECT *
FROM payments
WHERE payment_value = 0
   OR payment_installments = 0;

-- Inconsistent delivery dates
SELECT
    SUM(order_approved_at < order_purchase_timestamp)
        AS approval_before_purchase,
    SUM(order_delivered_carrier_date < order_purchase_timestamp)
        AS shipping_before_purchase,
    SUM(order_delivered_customer_date < order_purchase_timestamp)
        AS delivery_before_purchase,
    SUM(order_delivered_customer_date < order_delivered_carrier_date)
        AS delivery_before_shipping
FROM orders;

-- Referential integrity
SELECT 'Orders without customers' AS integrity_check,
       COUNT(*) AS unmatched_records
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id
WHERE c.customer_id IS NULL

UNION ALL

SELECT 'Items without orders', COUNT(*)
FROM order_items oi
LEFT JOIN orders o ON oi.order_id = o.order_id
WHERE o.order_id IS NULL

UNION ALL

SELECT 'Items without products', COUNT(*)
FROM order_items oi
LEFT JOIN products p ON oi.product_id = p.product_id
WHERE p.product_id IS NULL

UNION ALL

SELECT 'Items without sellers', COUNT(*)
FROM order_items oi
LEFT JOIN sellers s ON oi.seller_id = s.seller_id
WHERE s.seller_id IS NULL

UNION ALL

SELECT 'Payments without orders', COUNT(*)
FROM payments p
LEFT JOIN orders o ON p.order_id = o.order_id
WHERE o.order_id IS NULL

UNION ALL

SELECT 'Reviews without orders', COUNT(*)
FROM reviews r
LEFT JOIN orders o ON r.order_id = o.order_id
WHERE o.order_id IS NULL;

-- Category translation validation
SELECT
    COUNT(*) AS total_categories,
    SUM(LOCATE(CHAR(13), product_category_name_english) > 0)
        AS english_with_cr
FROM category_translation;

-- Delivered orders without payments
SELECT
    o.order_id,
    o.order_status,
    o.order_purchase_timestamp
FROM orders o
LEFT JOIN payments p ON o.order_id = p.order_id
WHERE o.order_status = 'delivered'
    AND p.order_id IS NULL;
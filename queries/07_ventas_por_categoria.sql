-- Ventas por categoría
SELECT
    category,
    SUM(total_amount) AS total_ventas
FROM etl_ecommerce_colab.v_transactions_base
GROUP BY category
ORDER BY total_ventas DESC;

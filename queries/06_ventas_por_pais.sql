-- Ventas por país
SELECT
    country,
    SUM(total_amount) AS total_ventas
FROM etl_ecommerce_colab.v_transactions_base
GROUP BY country
ORDER BY total_ventas DESC;

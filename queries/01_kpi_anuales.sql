-- KPI Anuales (Total de ventas)
SELECT
    SUM(total_amount) AS total_ventas
FROM etl_ecommerce_colab.v_transactions_base;

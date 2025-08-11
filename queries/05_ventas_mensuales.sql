-- Ventas mensuales por año y mes
SELECT
    year  AS anio,
    month AS mes,
    SUM(total_amount) AS total_ventas
FROM etl_ecommerce_colab.v_transactions_base
GROUP BY anio, mes
ORDER BY anio, mes;

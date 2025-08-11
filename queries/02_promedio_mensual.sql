-- Promedio mensual de ventas (promedio de las ventas mensuales)
SELECT
    AVG(mensual_ventas) AS promedio_mensual
FROM (
    SELECT
        year   AS anio,
        month  AS mes,
        SUM(total_amount) AS mensual_ventas
    FROM etl_ecommerce_colab.v_transactions_base
    GROUP BY anio, mes
) t;

-- Órdenes totales (cuenta de órdenes únicas)
SELECT
    COUNT(DISTINCT order_id_synth) AS ordenes_totales
FROM etl_ecommerce_colab.v_transactions_base;

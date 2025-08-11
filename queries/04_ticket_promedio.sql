-- Ticket promedio (total ventas / cantidad de órdenes únicas)
SELECT
    SUM(total_amount) / COUNT(DISTINCT order_id_synth) AS ticket_promedio
FROM etl_ecommerce_colab.v_transactions_base;

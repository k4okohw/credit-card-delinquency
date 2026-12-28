CREATE OR REPLACE VIEW credit_transitions AS
WITH states AS (
    SELECT client_id, month,
           CASE WHEN status_code > 0 THEN 'Есть просрочка'
                WHEN status_code = -1 THEN 'Оплата вовремя'
                WHEN status_code = 0 THEN 'Код 0'
                ELSE 'Код -2' END AS state
    FROM credit_payments
)
SELECT a.month, a.state AS from_state, b.state AS to_state,
       count(*) AS clients
FROM states AS a
JOIN states AS b ON a.client_id = b.client_id
                AND b.month = a.month + interval '1 month'
GROUP BY a.month, a.state, b.state;

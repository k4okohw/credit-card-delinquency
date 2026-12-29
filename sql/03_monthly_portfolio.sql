-- Одна строка на месяц, возрастную группу, диапазон лимита и статус.
CREATE OR REPLACE VIEW monthly_portfolio AS
WITH portfolio AS (
    SELECT p.month,
           CASE WHEN c.age < 30 THEN 'До 30'
                WHEN c.age < 40 THEN '30–39'
                WHEN c.age < 50 THEN '40–49'
                ELSE '50+' END AS age_group,
           CASE WHEN c.credit_limit_ntd < 100000 THEN 'До 100 тыс.'
                WHEN c.credit_limit_ntd < 300000 THEN '100–<300 тыс.'
                ELSE '300 тыс. и выше' END AS limit_group,
           p.status_code,
           CASE WHEN p.status_code = -2 THEN 'Код -2'
                WHEN p.status_code = -1 THEN 'Оплата вовремя'
                WHEN p.status_code = 0 THEN 'Код 0'
                WHEN p.status_code = 1 THEN 'Задержка 1 месяц'
                WHEN p.status_code = 2 THEN 'Задержка 2 месяца'
                ELSE 'Задержка 3+ месяца' END AS payment_status
    FROM credit_payments p
    JOIN credit_profiles c USING (client_id)
)
SELECT month, age_group, limit_group, payment_status,
       count(*) AS observations,
       count(*) FILTER (WHERE status_code > 0) AS overdue
FROM portfolio
GROUP BY month, age_group, limit_group, payment_status;

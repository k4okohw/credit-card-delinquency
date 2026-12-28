CREATE TABLE IF NOT EXISTS credit_payments (
    client_id integer NOT NULL,
    month date NOT NULL,
    status_code smallint NOT NULL CHECK (status_code BETWEEN -2 AND 9),
    PRIMARY KEY (client_id, month)
);

CREATE TABLE IF NOT EXISTS credit_payments (
    client_id integer NOT NULL,
    month date NOT NULL,
    status_code smallint NOT NULL CHECK (status_code BETWEEN -2 AND 9),
    PRIMARY KEY (client_id, month)
);

-- Источник: data/profiles.csv (ID, возраст, кредитный лимит в NT$).
CREATE TABLE IF NOT EXISTS credit_profiles (
    client_id integer PRIMARY KEY,
    age integer NOT NULL CHECK (age > 0),
    credit_limit_ntd integer NOT NULL CHECK (credit_limit_ntd >= 0)
);

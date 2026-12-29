"""Подготовка помесячной истории платежей для PostgreSQL."""
from pathlib import Path

import pandas as pd

data_dir = Path(__file__).resolve().parents[1] / "data"
source = data_dir / "uci350.csv"
url = "https://archive.ics.uci.edu/static/public/350/data.csv"

# В исходной таблице одна строка соответствует одному клиенту.
clients = pd.read_csv(source if source.exists() else url)
print("Размер исходной таблицы (строки, столбцы):", clients.shape)
print(clients.head())

months = {
    "X11": "2005-04-01",
    "X10": "2005-05-01",
    "X9": "2005-06-01",
    "X8": "2005-07-01",
    "X7": "2005-08-01",
    "X6": "2005-09-01",
}
if len(clients) != 30_000 or clients["ID"].isna().any() or not clients["ID"].is_unique:
    raise ValueError("Ожидалось 30 000 клиентов с уникальными ID.")

# Собираем шесть колонок в одну: теперь строка — это клиент за месяц.
payments = clients.rename(columns={"ID": "client_id", **months}).melt(
    id_vars="client_id",
    value_vars=list(months.values()),
    var_name="month",
    value_name="status_code",
)
if not payments["status_code"].isin(range(-2, 10)).all():
    raise ValueError("В истории платежей есть пропуски или неизвестные коды.")

payments = payments.sort_values(["client_id", "month"], ignore_index=True)
print("Размер таблицы платежей:", payments.shape)
print(payments.head(6))
print("Частоты кодов статуса:")
print(payments["status_code"].value_counts().sort_index())

payments.to_csv(data_dir / "payments.csv", index=False, lineterminator="\r\n")

profiles = clients[["ID", "X5", "X1"]].copy()
profiles.columns = ["client_id", "age", "credit_limit_ntd"]
profiles.to_csv(data_dir / "profiles.csv", index=False)

"""Build an analytics star schema in SQLite; PostgreSQL DDL is supplied separately."""
import sqlite3
import pandas as pd
from src.config import CLEAN_PARQUET, DB_PATH


def build_star_schema(data: pd.DataFrame | None = None) -> None:
    x = pd.read_parquet(CLEAN_PARQUET) if data is None else data.copy()
    customers = x.groupby("customer_id", as_index=False).agg(first_purchase=("invoice_date", "min"), last_purchase=("invoice_date", "max"), home_country=("country", lambda s: s.mode().iat[0]))
    products = x.groupby("stock_code", as_index=False).agg(description=("description", lambda s: s.dropna().mode().iat[0] if not s.dropna().empty else "UNKNOWN"))
    geography = pd.DataFrame({"country": sorted(x.country.dropna().unique())})
    dates = pd.DataFrame({"full_date": pd.date_range(x.invoice_date.min().date(), x.invoice_date.max().date())})
    dates["date_key"] = dates.full_date.dt.strftime("%Y%m%d").astype(int)
    dates["year"] = dates.full_date.dt.year; dates["quarter"] = dates.full_date.dt.quarter
    dates["month"] = dates.full_date.dt.month; dates["month_name"] = dates.full_date.dt.month_name().str[:3]
    dates["week"] = dates.full_date.dt.isocalendar().week.astype(int); dates["day_of_week"] = dates.full_date.dt.day_name()
    customers.insert(0, "customer_key", range(1, len(customers)+1)); products.insert(0, "product_key", range(1, len(products)+1)); geography.insert(0, "geography_key", range(1, len(geography)+1))
    fact = x.merge(customers[["customer_key","customer_id"]], on="customer_id").merge(products[["product_key","stock_code"]], on="stock_code").merge(geography, on="country")
    fact["date_key"] = fact.invoice_date.dt.strftime("%Y%m%d").astype(int)
    fact = fact[["transaction_id","invoice_id","customer_key","product_key","date_key","geography_key","invoice_date","quantity","unit_price","gross_revenue"]]
    with sqlite3.connect(DB_PATH) as conn:
        for name, frame in {"dim_customer": customers, "dim_product": products, "dim_date": dates, "dim_geography": geography, "fact_sales": fact}.items():
            frame.to_sql(name, conn, if_exists="replace", index=False)
        conn.executescript("CREATE UNIQUE INDEX IF NOT EXISTS ux_fact_transaction ON fact_sales(transaction_id); CREATE INDEX IF NOT EXISTS ix_fact_date ON fact_sales(date_key); CREATE INDEX IF NOT EXISTS ix_fact_customer ON fact_sales(customer_key); CREATE INDEX IF NOT EXISTS ix_fact_product ON fact_sales(product_key); CREATE INDEX IF NOT EXISTS ix_fact_geography ON fact_sales(geography_key);")


if __name__ == "__main__":
    build_star_schema()

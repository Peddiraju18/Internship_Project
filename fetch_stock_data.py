# fetch_stock_data.py
import os, requests, psycopg2
from psycopg2.extras import execute_values

API_KEY = os.getenv("ALPHAVANTAGE_API_KEY")

def main():
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=AAPL&apikey={API_KEY}"
    data = requests.get(url).json().get("Time Series (Daily)", {})
    rows = []
    for date, v in data.items():
        rows.append(("AAPL", date, float(v["1. open"]), float(v["2. high"]), float(v["3. low"]), float(v["4. close"]), int(v["5. volume"])))

    conn = psycopg2.connect(dbname="stocks", user="postgres", password="postgres", host="postgres")
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS stock_prices (
        symbol TEXT, date DATE, open FLOAT, high FLOAT, low FLOAT, close FLOAT, volume BIGINT,
        PRIMARY KEY (symbol, date))""")
    execute_values(cur, """INSERT INTO stock_prices VALUES %s ON CONFLICT (symbol,date)
    DO UPDATE SET open=EXCLUDED.open, close=EXCLUDED.close""", rows)
    conn.commit()
    cur.close()
    conn.close()

if __name__ == "__main__":
    main()

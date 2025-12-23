import requests
import sqlite3

# -----------------------------
# EXTRACT
# -----------------------------
URL = "https://restcountries.com/v3.1/all?fields=name,population,region"
response = requests.get(URL)
countries = response.json()

# -----------------------------
# TRANSFORM
# -----------------------------
clean_data = []

for country in countries:
    if not isinstance(country, dict):
        continue

    name = country.get("name", {}).get("common", "Unknown")
    population = country.get("population", 0)
    region = country.get("region", "Unknown")

    clean_data.append((name, population, region))

# -----------------------------
# LOAD
# -----------------------------
conn = sqlite3.connect("countries.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS countries (
    name TEXT,
    population INTEGER,
    region TEXT
)
""")

cursor.executemany(
    "INSERT INTO countries VALUES (?, ?, ?)",
    clean_data
)

conn.commit()
conn.close()

print("ETL completed successfully 🚀")

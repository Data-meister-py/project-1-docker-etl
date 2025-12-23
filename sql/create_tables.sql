CREATE TABLE IF NOT EXISTS countries (
    id SERIAL PRIMARY KEY,
    country_name TEXT,
    capital TEXT,
    region TEXT,
    population BIGINT,
    area NUMERIC,
    ingestion_date TIMESTAMP
);



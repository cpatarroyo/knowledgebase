CREATE DATABASE knowledge IF NOT EXISTS;

CREATE TABLE documents(
    doc_id VARCHAR(64) PRIMARY KEY,
    name VARCHAR,
    collection VARCHAR,
)

CREATE TABLE snippets(
    snip_id SERIAL PRIMARY KEY,
    doc_id VARCHAR(64),
    chunk VARCHAR,
    embedding vector()
)
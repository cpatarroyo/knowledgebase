CREATE DATABASE knowledge IF NOT EXISTS;
GRANT ALL PRIVILEGES ON DATABASE knowledge TO knowledge_agent;

\c knowledge

CREATE EXTENSION vector;

CREATE TABLE documents(
    doc_id VARCHAR(64) NOT NULL,
    name VARCHAR,
    collection VARCHAR NOT NULL,
    text TEXT,
    PRIMARY KEY (doc_id, collection)
);

CREATE TABLE snippets(
    snip_id SERIAL PRIMARY KEY,
    doc_id VARCHAR(64) REFERENCES documents(doc_id) ON DELETE CASCADE,
    chunk VARCHAR,
    embedding vector(1024)
);

GRANT SELECT, INSERT, UPDATE, DELETE ON documents TO knowledge_agent;
GRANT SELECT, INSERT, UPDATE, DELETE ON snippets TO knowledge_agent;
GRANT USAGE, UPDATE, SELECT ON snippets_snip_id_seq TO knowledge_agent; 
CREATE TABLE predictions (
    id SERIAL PRIMARY KEY,
    prediction FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
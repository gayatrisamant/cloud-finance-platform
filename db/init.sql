CREATE TABLE IF NOT EXISTS transactions (
    id SERIAL PRIMARY KEY,
    account_id VARCHAR(64) NOT NULL,
    amount NUMERIC(12, 2) NOT NULL,
    currency VARCHAR(8) NOT NULL,
    description TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO transactions (account_id, amount, currency, description)
VALUES
    ('acc-1000', 250.00, 'USD', 'Initial funding'),
    ('acc-1000', -45.50, 'USD', 'Cloud monitoring'),
    ('acc-2000', 1250.00, 'USD', 'Invoice payment')
ON CONFLICT DO NOTHING;

-- ONLY for an isolated TEST PostgreSQL database.
-- Never point these commands at the genuine gpay_v2 / gpay_analytics_b tables.
CREATE SCHEMA IF NOT EXISTS gpay_synthetic_demo;

CREATE TABLE IF NOT EXISTS gpay_synthetic_demo.transactions (
    upi_transaction_id text PRIMARY KEY,
    transaction_date date NOT NULL,
    transaction_type text NOT NULL CHECK (transaction_type IN ('Sent','Received')),
    counterparty text NOT NULL,
    amount_inr numeric(14,2) NOT NULL CHECK (amount_inr > 0),
    review_status text NOT NULL CHECK (review_status = 'ACCEPTED'),
    category text NOT NULL,
    payment_group text NOT NULL,
    outflow_amount_inr numeric(14,2) NOT NULL DEFAULT 0,
    inflow_amount_inr numeric(14,2) NOT NULL DEFAULT 0,
    is_synthetic boolean NOT NULL CHECK (is_synthetic)
);

CREATE OR REPLACE VIEW gpay_synthetic_demo.monthly_cashflow AS
SELECT date_trunc('month', transaction_date)::date AS month,
       count(*) FILTER (WHERE transaction_type = 'Sent') AS accepted_sent_count,
       coalesce(sum(outflow_amount_inr) FILTER (WHERE transaction_type = 'Sent'),0) AS outflow_inr
FROM gpay_synthetic_demo.transactions
GROUP BY 1;

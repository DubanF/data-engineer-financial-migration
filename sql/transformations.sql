-- 1. Transformación de registros
-- Crea la vista base con validaciones de fecha y existencia de cuenta
CREATE VIEW transformed_entries AS
SELECT 
    j.transaction_id,
    j.transaction_date,
    j.account_number,
    a.account_name,
    CASE WHEN j.amount > 0 THEN j.amount ELSE 0 END AS debit_amount,
    CASE WHEN j.amount < 0 THEN ABS(j.amount) ELSE 0 END AS credit_amount,
    CASE 
        WHEN strftime('%Y', j.transaction_date) = '2024' AND a.account_number IS NOT NULL 
        THEN TRUE 
        ELSE FALSE 
    END AS is_valid_transaction
FROM journal_entries j
LEFT JOIN accounts a ON j.account_number = a.account_number;

-- 2. Validación de Saldos
-- Identifica las 10 transacciones donde débitos y créditos no cuadran
SELECT 
    transaction_id,
    SUM(debit_amount) AS total_debit,
    SUM(credit_amount) AS total_credit
FROM transformed_entries
GROUP BY transaction_id
HAVING total_debit <> total_credit
LIMIT 10;

-- 3. Resumen de Cuentas
-- Calcula saldo final de cuentas válidas ordenado de mayor a menor
SELECT 
    account_name,
    SUM(debit_amount - credit_amount) AS final_balance
FROM transformed_entries
WHERE is_valid_transaction = TRUE
GROUP BY account_name
ORDER BY final_balance DESC;
import pandas as pd
import os

def transform_records():
    # Usar rutas relativas para que funcione en cualquier PC
    df_entries = pd.read_csv('data/journal_entries.csv')
    df_accounts = pd.read_csv('data/accounts.csv')
    
    df = pd.merge(df_entries, df_accounts, on='account_number', how='left')
    df['debit_amount'] = df['amount'].apply(lambda x: x if x > 0 else 0)
    df['credit_amount'] = df['amount'].apply(lambda x: abs(x) if x < 0 else 0)
    
    df['transaction_date'] = pd.to_datetime(df['transaction_date'])
    df['is_valid_transaction'] = df['account_name'].notnull()
    
    # Validación de calidad (Sección 3)
    invalid_pct = (df['is_valid_transaction'] == False).mean() * 100
    if invalid_pct > 5:
        raise Exception(f"CALIDAD FALLIDA: {invalid_pct:.2f}% de transacciones inválidas.")
        
    return df

def generate_report():
    df_transformed = transform_records()
    
    # Descuadres
    balances = df_transformed.groupby('transaction_id').agg({
        'debit_amount': 'sum', 'credit_amount': 'sum'
    }).reset_index()
    mismatches = balances[balances['debit_amount'] != balances['credit_amount']]
    
    # Saldos
    summary = df_transformed.groupby('account_name').apply(
        lambda x: x['debit_amount'].sum() - x['credit_amount'].sum(),
        include_groups=False
    ).sort_values(ascending=False)
    
    # Guardar reporte
    with open('output/report.txt', 'w', encoding='utf-8') as f:
        f.write("--- REPORTE DE MIGRACIÓN FINANCIERA ---\n\n")
        f.write(f"Registros procesados: {len(df_transformed)}\n\n")
        f.write("1. TRANSACCIONES CON DESCUADRE (TOP 10):\n")
        f.write(mismatches.head(10).to_string(index=False))
        f.write("\n\n2. RESUMEN DE SALDOS POR CUENTA:\n")
        f.write(summary.to_string())

if __name__ == "__main__":
    generate_report()
    print("Proceso finalizado con éxito.")
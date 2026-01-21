# Migración de Datos Financieros - Rappi

## Descripción
Este proyecto automatiza la transformación y validación de registros contables para la migración a un nuevo ERP.

## Estructura
- `sql/`: Consultas de transformación y validación (Sección 1).
- `src/data_migration_flow.py`: Lógica de procesamiento en Python (Sección 2).
- `src/data_migration_dag.py`: Orquestación del flujo en Airflow (Sección 2).
- `output/report.txt`: Resultados finales del proceso.

## Resultados
El proceso analizó **1842 registros**. 
Se identificó un descuadre en la **transacción ID 5** (Débito: 150.0, Crédito: 100.0).
Se generó un resumen de saldos por cuenta, liderado por **Accounts Receivable** con 502,200.0.
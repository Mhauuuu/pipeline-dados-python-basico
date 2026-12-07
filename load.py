from pathlib import Path
import pandas as pd
import sqlite3
import logging

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DB_PATH = BASE_DIR / "meu_banco.db"


def carregar_dados(df: pd.DataFrame, data_referencia: str, db_path: str | Path = DEFAULT_DB_PATH):
    db_file = Path(db_path)
    logging.info(f"[LOAD] Conectando ao banco {db_file}...")

    with sqlite3.connect(db_file) as conn:
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cotacoes_mercado (
                codigo TEXT,
                par_moeda TEXT,
                cotacao_compra REAL,
                cotacao_venda REAL,
                variacao_percentual REAL,
                spread REAL,
                status_oscilacao TEXT,
                data_consulta TEXT
            )
        ''')

        logging.info(f"[LOAD] Removendo registros antigos da data {data_referencia}...")
        cursor.execute("DELETE FROM cotacoes_mercado WHERE data_consulta = ?", (data_referencia,))

        logging.info("[LOAD] Gravando cotacoes tratadas no banco...")
        df.to_sql('cotacoes_mercado', conn, if_exists='append', index=False)

    logging.info("[LOAD] Carga finalizada com sucesso!")
import pandas as pd
import numpy as np
import logging


def transformar_dados(df: pd.DataFrame) -> pd.DataFrame:
    logging.info("[TRANSFORM] Processando indicadores financeiros...")

    df_tratado = df.copy()

    
    df_tratado['spread'] = (df_tratado['cotacao_venda'] - df_tratado['cotacao_compra']).round(4)

    
    condicoes = [
        df_tratado['variacao_percentual'] > 1.0,
        df_tratado['variacao_percentual'] < -1.0,
    ]
    escolhas = ['Alta Forte', 'Queda Forte']
    df_tratado['status_oscilacao'] = np.select(condicoes, escolhas, default='Estavel')

    logging.info(f"[TRANSFORM] {len(df_tratado)} registros transformados e enriquecidos.")
    return df_tratado


import requests
import pandas as pd
import logging


def _obter_dados_resgate() -> dict:
    return {
        "USDBRL": {"name": "Dólar Americano/Real Brasileiro", "bid": "5.00", "ask": "5.01", "pctChange": "0.0"},
        "EURBRL": {"name": "Euro/Real Brasileiro", "bid": "5.30", "ask": "5.31", "pctChange": "0.0"},
        "BTCBRL": {"name": "Bitcoin/Real Brasileiro", "bid": "300000.00", "ask": "300500.00", "pctChange": "0.0"},
    }


def extrair_dados(data_referencia: str) -> pd.DataFrame:
    logging.info(f"[EXTRACT] Consultando cotacoes na API para {data_referencia}...")

    url = "https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        dados_json = response.json()

    except requests.exceptions.HTTPError as e:
        status = e.response.status_code if e.response is not None else "desconhecido"
        logging.warning(f"[EXTRACT] Alerta HTTP ({status}): usando dados de resgate.")
        dados_json = _obter_dados_resgate()

    except requests.exceptions.RequestException as e:
        logging.warning(f"[EXTRACT] Sem acesso externo ou falha de rede ({e}). Ativando fallback offline.")
        dados_json = _obter_dados_resgate()

    registros = []
    for chave, info in dados_json.items():
        registros.append({
            'par_moeda': info.get('name'),
            'codigo': chave,
            'cotacao_compra': float(info.get('bid', 0.0)),
            'cotacao_venda': float(info.get('ask', 0.0)),
            'variacao_percentual': float(info.get('pctChange', 0.0)),
            'data_consulta': data_referencia
        })

    df_bruto = pd.DataFrame(registros)
    logging.info(f"[EXTRACT] {len(df_bruto)} cotacoes geradas.")
    return df_bruto
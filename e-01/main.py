
#%%

# Importes libs

import pandas as pda
import os
import logging
from pathlib import Path

# Importar funcoes 
from src.transform.calcular_metrica_vendas import _criar_dataframe, _tratamento_faturamento_cliente
from data.raw.vendas_01 import vendas
# configurando loggin

logging.basicConfig(
    level=logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s", # Data/Hora - Nível - Mensagem
    datefmt = "%Y-%m-%d %H:%M:%S"

)

def main():

    # 1. Define caminhos (usando pathlib)
    path = Path(__file__).parent.parent / 'e-01' / 'data'/ 'raw' / 'vendas_01.py'

    # check if path exists
    if path.exists():

        logging.info('[DADOS]: encontrados!')

        data = vendas

    else:

        logging.exception(f'[Caminho]: {path} Não encontrado')

        return None


    # 2 - Gerar Df
    df = _criar_dataframe(data)

    # 3 - tratamento dos dados
    faturamento_por_cliente = _tratamento_faturamento_cliente(df)

    return faturamento_por_cliente


# Main final


if __name__ == "__main__":

    print( main() )
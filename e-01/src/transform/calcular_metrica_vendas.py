#%%

## Bibliotecas

import pandas as pd
import logging

## configuracao do loggin

logging.basicConfig(
    level=logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s", # Data/Hora - Nível - Mensagem
    datefmt = "%Y-%m-%d %H:%M:%S"
)


## Dados de vendas

VENDAS  = [
    {"produto": "Notebook", "categoria": "Eletrônicos", "preco": 3500, "quantidade": 2},
    {"produto": "Mouse", "categoria": "Periféricos", "preco": 80, "quantidade": 5},
    {"produto": "Teclado", "categoria": "Periféricos", "preco": 150, "quantidade": 3},
    {"produto": "Monitor", "categoria": "Eletrônicos", "preco": 1200, "quantidade": 2},
    {"produto": "Headset", "categoria": "Periféricos", "preco": 250, "quantidade": 4},
]


## Tranformar em DF

def _criar_dataframe(lista:list):

    data = lista

    try:
        
        df = pd.DataFrame(data)

        logging.info('Dados carregados')


        if df.empty:

            logging.info('DF não possui dados')

        return df

    except Exception as e:
        
        logging.exception(f'Erro ao ciar df: {e}')



def _validacao_columns(dataframe:list):

    # 1.1 separar as colunas que iremos usar
    COLUMNS = ['produto', 'preco', 'quantidade']

    # comecar coluna vazia para evitar erro
    columns_df = []

    for c in COLUMNS:


        if c in list(dataframe.columns):

            # separar colunas que iremos usar
            columns_df = [column for column in list(dataframe.columns) if column in COLUMNS]

        else:

            # loggin informativo
            logging.error(f'[COLUNA]: "{c}" não foi encontrada')

            continue

        

    if len( columns_df ) < 3:

        #informar que não tem dados
        logging.info('Há colunas faltantes!')

        return None


    return columns_df


def _valida_lista(lista:list):

    """
    verifica se uma lista não está vazia
    """

    if lista == None:
        
        logging.info('Verificar validacao!')    
        return False

    else:
        return lista



def _tratamento_faturamento_cliente(dados:list):

    """
    
    1 - Criar uma função que calcule o faturamento 
        de cada produto (preco × quantidade).

    """
    
    df_bruto = dados

    # 1.1 funcao para limpeza da base
    colunas_selecionadas = _validacao_columns(df_bruto)

    # 1.2 valida se a lista não está vazia
    valida_lista = _valida_lista(colunas_selecionadas)
    
    # 1.3 retornar dataframe com as colunas
    df_bruto = df_bruto[colunas_selecionadas]
    
    # 1.4 criar calculo por produto
    faturamento = df_bruto['preco'] * df_bruto["quantidade"]

    # # 1.5 adicionar nova coluna no dataframe
    df_bruto['faturamento'] = faturamento

    # # 1.6 orderna resultado
    logging.info('Dados Faturamento por prduto')
    df_bruto = df_bruto[['produto', 'faturamento']]
    df_bruto = df_bruto.sort_values(by='faturamento', ascending= False).reset_index(drop=True)

    return df_bruto



## 2- Calcular o faturamento total da loja.

## 3 - Identificar qual produto gerou o maior faturamento.

## 4- Agrupar o faturamento por categoria.

## 5- Criar uma função que receba uma lista de vendas e retorne um resumo dos resultados.

if __name__ == '__main__':

    # df = _criar_dataframe(VENDAS)
    # df

    df = _criar_dataframe(VENDAS)

    df_tratado = _tratamento_faturamento_cliente(df)

    # teste = _valida_lista(df_tratado)

    print(df_tratado)
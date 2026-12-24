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
    {"produto": "Mouse", "categoria": "Periféricos", "preco": '80', "quantidade": 5},
    {"produto": "Teclado", "categoria": "Periféricos", "preco": 'cem', "quantidade": 3},
    {"produto": "Monitor", "categoria": "Eletrônicos", "preco": 1200, "quantidade": 2},
    {"produto": "Headset", "categoria": "Periféricos", "preco": 250, "quantidade": '4a'},
]


## Tranformar em DF

def _criar_dataframe(lista:list):

    data = lista

    try:
        
        df = pd.DataFrame(data)

        logging.info('Criando DF carregados')


        if df.empty:

            logging.info('DF não possui dados')

        return df

    except Exception as e:
        
        logging.exception(f'Erro ao ciar df: {e}')

def _validar_columns(dataframe:list):

    # 1.1 separar as colunas que iremos usar
    COLUMNS = ['produto', 'preco', 'quantidade', 'categoria']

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

def _validar_lista_vazia(lista:list):

    """
    verifica se uma lista não está vazia
    """

    dados = lista
    if len(dados) == 0:
        
        logging.info('Sem dados!')    
        return None

    else:
        return dados

def _Tratar_numeros(lista:list):

    # 1 - Receber os dados
    dados = lista

    # 2 - Colunas numericas
    colunas_dados = dados.columns

    # 3 - Tratar colunas
    colunas_para_tratar = []
    for c in colunas_dados:
        if c in ('preco', 'quantidade'):
            colunas_para_tratar.append(c)

    # 4 - Tratar dados
    for c in colunas_para_tratar:

        valores = dados[c]


        # 4.1 tentar converter para float
        try:
            
            dados[c] = dados[c].astype(float)

        except:

            # 4.2 - Verificar quem é possivel converter
            logging.info(f'[TRATANDO]: {c}')

            for idx, valor in valores.items():

                try:
                    # 4.1 - indices convertidos
                    valor = float(valor)
                    # print(f'Convetido: {idx} - {valor}')

                except:
                    # 4.2 - indices para remover
                    print(f'Não Convetido: {idx} - {valor}')

                    # 4.3 -deleta os indices
                    dados = dados.drop(index = idx)

                    # 4.4 - converter
                    dados[c] = dados[c].astype(float)
            
    print()
            

    return dados



def _calcular_faturamento_por_cliente(dados:list):

    """
    
    1 - Criar uma função que calcule o faturamento 
        de cada produto (preco × quantidade).

    """
    
    df_bruto = dados

    # 1.1 valida se a lista não está vazia
    valida_lista = _validar_lista_vazia(df_bruto)

    # 1.2 funcao para limpeza da base
    colunas_selecionadas = _validar_columns(df_bruto)

    # 1.3 retornar dataframe com as colunas
    df_bruto = df_bruto[colunas_selecionadas]

     # 1.4 validar dados
    dados_limpos = _Tratar_numeros(df_bruto)
    
    # 1.4 criar calculo por produto
    faturamento = dados_limpos['preco'] * dados_limpos["quantidade"]

    # # 1.5 adicionar nova coluna no dataframe
    dados_limpos['faturamento'] = faturamento

    # # 1.6 orderna resultado
    logging.info('Dados Faturamento por prduto')

    # 1.7 coluna de produto e faturamento
    dados_limpos = dados_limpos[['produto', 'faturamento']]
    
    # 1.8 ordenando pelo valor de faturamento
    dados_limpos = dados_limpos.sort_values(by='faturamento', ascending= False).reset_index(drop=True)

    return dados_limpos

def _calcular_fat_total(dataframe:list):
    
    ## 2- Calcular o faturamento total da loja.

    # 2.1 - Receber os dados
    dados = dataframe

    # 2.1 - Tratar valores
    dados_tratados = _Tratar_numeros(dados)

    # 2.2 - somar valor
    total = dados_tratados['preco']*dados_tratados['quantidade'].sum()
    # total = 1

    return total

def _retornar_melhor_produto(dataframe:list):

    ## 3 - Identificar qual produto gerou o maior faturamento
    dados = dataframe

    # 3.1 - Verificar se a lista não está vazia
    validar_lista = _validar_lista_vazia(dados)

    # 3.2 - colunas úteis
    colunas_uteis = _validar_columns(validar_lista)

    # 3.3 - dados das colunas
    dados = dados[colunas_uteis]

    # 3.4 - tratar os dados
    dados_tratados = _Tratar_numeros(dados)

    # 3.4 - calcular faturamento
    faturamento = dados_tratados['preco'] * dados_tratados['quantidade']

    # 3.5 - colna faturamento
    dados_tratados['faturamento'] = faturamento

    # 3.6 - ordernar produto por faturamento
    dados_tratados = dados_tratados.sort_values(by='faturamento', ascending = False).reset_index(drop=True)

    # 3.7 - separar coluna produto e faturamento
    resultado = dados_tratados[['produto', 'faturamento']]

    # 3.8 - primeiro
    resultado = resultado.iloc[0].to_dict()

    return resultado

def _calcular_fat_por_categorgia(lista:list):
    
    ## 4- Agrupar o faturamento por categoria.

    dados = lista
    
    # 4.1 - Verificar se a lista não está vazia
    validar_lista = _validar_lista_vazia(dados)

    # 4.2 - colunas úteis
    colunas_uteis = _validar_columns(validar_lista)

    # 4.3 - dados das colunas
    dados = dados[colunas_uteis]

    # 4.4 - tratar os dados
    dados_tratados = _Tratar_numeros(dados)

    # 4.4 - calcular faturamento
    faturamento = dados_tratados['preco'] * dados_tratados['quantidade']

    # 4.5 - traze coluna faturamento
    dados_tratados['faturamento'] = faturamento

    # 4.6 - agrupar por categoria
    dados_agrupados = dados_tratados.groupby('categoria')['faturamento'].sum().reset_index()

    # 4.7 - dados dicionario
    dados_agrupados = dados_agrupados.to_dict()

    return dados_agrupados

def _resumo_dados(lista: list):
    ## 5 - Criar uma função que receba uma lista de vendas e retorne um resumo dos resultados.
    dados = lista

    # 5.1 - Verificar se a lista não está vazia
    validar_lista = _validar_lista_vazia(dados)

    # 5.2 - Colunas úteis
    colunas_uteis = _validar_columns(validar_lista)

    # 5.3 - Dados das colunas
    dados = validar_lista[colunas_uteis].copy()

    # 5.4 - Tratar os dados
    dados_tratados = _Tratar_numeros(dados)

    # 5.5 - Calcular e adicionar coluna faturamento
    dados_tratados['faturamento'] = dados_tratados['preco'] * dados_tratados['quantidade']

    # 5.6 - Calcular resumo geral
    resumo_geral = {
        'faturamento_total': float(dados_tratados['faturamento'].sum()),
        'quantidade_total': int(dados_tratados['quantidade'].sum()),
        'ticket_medio': round(float(dados_tratados['faturamento'].mean()), 2),
        'maior_venda': float(dados_tratados['faturamento'].max()),
        'menor_venda': float(dados_tratados['faturamento'].min()),
        'qtd_vendas': int(dados_tratados['faturamento'].count()),
    }


    return resumo_geral



if __name__ == '__main__':

    # 1 - Criar dataframe
    df = _criar_dataframe(VENDAS)

    # 2 - Tratar os dados
    # faturamento_cliente = _calcular_faturamento_por_cliente(df)
    # print(faturamento_cliente)

    # 3 - Resultado Faturamento total
    # faturamento_total = _calcular_fat_total(df)
    # print(faturamento_total)

    # 4 - Melhor produto
    # melhor_produto = _retornar_melhor_produto(df)
    # print(melhor_produto)

    # 5 - Faturamento por categoria
    # faturamento_por_categoria = _calcular_fat_por_categorgia(df)
    # print(faturamento_por_categoria)

    # 6 - Resumo
    resumo = _resumo_dados(df)
    print(resumo)

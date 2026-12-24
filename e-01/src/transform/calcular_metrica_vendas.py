import logging
import pandas as pd

# Configuração do logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Dados de vendas (para teste local)
VENDAS = [
    {"produto": "Notebook", "categoria": "Eletrônicos", "preco": 3500, "quantidade": 2},
    {"produto": "Mouse", "categoria": "Periféricos", "preco": '80', "quantidade": 5},
    {"produto": "Teclado", "categoria": "Periféricos", "preco": 'cem', "quantidade": 3},
    {"produto": "Monitor", "categoria": "Eletrônicos", "preco": 1200, "quantidade": 2},
    {"produto": "Headset", "categoria": "Periféricos", "preco": 250, "quantidade": '4a'},
]


# =====================================================================
# FUNÇÕES AUXILIARES INTERNAS (Com '_' na frente: uso só neste arquivo)
# =====================================================================

def _validar_lista_vazia(df: pd.DataFrame) -> pd.DataFrame | None:
    """Verifica se o DataFrame não está vazio."""
    if df is None or df.empty:
        logging.warning('[VALIDACAO]: DataFrame está vazio!')
        return None
    return df


def _validar_columns(df: pd.DataFrame) -> list[str] | None:
    """Valida e retorna apenas as colunas obrigatórias."""
    colunas_esperadas = ['produto', 'preco', 'quantidade', 'categoria']
    colunas_encontradas = []

    for c in colunas_esperadas:
        if c in df.columns:
            colunas_encontradas.append(c)
        else:
            logging.error(f'[COLUNA]: "{c}" não foi encontrada')

    if len(colunas_encontradas) < len(colunas_esperadas):
        logging.error('[COLUNA]: Há colunas obrigatórias faltantes!')
        return None

    return colunas_encontradas


def _tratar_numeros(df: pd.DataFrame) -> pd.DataFrame:
    """Converte preco e quantidade para float, removendo linhas corrompidas."""
    # [CORREÇÃO 1]: .copy() evita o aviso SettingWithCopyWarning ao alterar colunas
    dados = df.copy()
    colunas_para_tratar = [c for c in dados.columns if c in ('preco', 'quantidade')]

    for c in colunas_para_tratar:
        # 1ª Tentativa (Rápida): tenta converter a coluna inteira de uma vez
        try:
            dados[c] = dados[c].astype(float)

        # 2ª Tentativa (Fallback): se der erro, varre linha por linha para limpar
        except ValueError:
            logging.warning(f'[TRATANDO]: Valores inválidos encontrados na coluna "{c}"')
            
            for idx, valor in dados[c].items():
                try:
                    float(valor)
                except (ValueError, TypeError):
                    logging.warning(f'[REMOVIDO]: Índice {idx} | Coluna "{c}" | Valor "{valor}"')
                    dados = dados.drop(index=idx)

            # [CORREÇÃO 2]: A conversão agora fica FORA do loop interno!
            # Só converte a coluna depois que TODAS as linhas inválidas já foram removidas.
            dados[c] = dados[c].astype(float)

    return dados


def _preparar_base_limpa(df: pd.DataFrame) -> pd.DataFrame | None:
    """
    [BOAS PRÁTICAS - DRY (Don't Repeat Yourself)]:
    Como todas as suas funções abaixo repetiam os mesmos 4 passos iniciais
    (validar vazio -> validar colunas -> filtrar colunas -> tratar números),
    engenheiros agrupam isso em uma função interna única para não repetir código.
    """
    df_valido = _validar_lista_vazia(df)
    if df_valido is None:
        return None

    colunas_uteis = _validar_columns(df_valido)
    if colunas_uteis is None:
        return None

    df_filtrado = df_valido[colunas_uteis]
    df_limpo = _tratar_numeros(df_filtrado)
    
    # Já deixa a coluna 'faturamento' calculada para quem precisar
    df_limpo['faturamento'] = df_limpo['preco'] * df_limpo['quantidade']
    
    return df_limpo


# =====================================================================
# FUNÇÕES PÚBLICAS (Sem '_' na frente: feitas para importar no main.py)
# =====================================================================

# [CORREÇÃO 3]: Removido o '_' inicial das funções que serão importadas no main.py
def criar_dataframe(lista: list[dict]) -> pd.DataFrame | None:
    """Transforma uma lista de dicionários em DataFrame."""
    try:
        df = pd.DataFrame(lista)
        logging.info('[DF]: DataFrame criado com sucesso.')
        return _validar_lista_vazia(df)
    except Exception as e:
        logging.exception(f'[ERRO]: Falha ao criar DataFrame: {e}')
        return None


def calcular_faturamento_por_produto(df: pd.DataFrame) -> pd.DataFrame | None:
    """1 - Calcula o faturamento de cada produto ordenado do maior para o menor."""
    dados_limpos = _preparar_base_limpa(df)
    if dados_limpos is None:
        return None

    resultado = (
        dados_limpos[['produto', 'faturamento']]
        .sort_values(by='faturamento', ascending=False)
        .reset_index(drop=True)
    )
    return resultado


def calcular_fat_total(df: pd.DataFrame) -> float | None:
    """2 - Calcula o faturamento total da loja."""
    dados_limpos = _preparar_base_limpa(df)
    if dados_limpos is None:
        return None

    # [CORREÇÃO 4]: Agora soma a coluna 'faturamento' (preco * quantidade) e converte para float puro
    return float(dados_limpos['faturamento'].sum())


def retornar_melhor_produto(df: pd.DataFrame) -> dict | None:
    """3 - Identifica qual produto gerou o maior faturamento."""
    dados_limpos = _preparar_base_limpa(df)
    if dados_limpos is None:
        return None

    ordenado = dados_limpos.sort_values(by='faturamento', ascending=False).reset_index(drop=True)
    return ordenado[['produto', 'faturamento']].iloc[0].to_dict()


def calcular_fat_por_categoria(df: pd.DataFrame) -> list[dict] | None:
    """4 - Agrupa o faturamento por categoria."""
    dados_limpos = _preparar_base_limpa(df)
    if dados_limpos is None:
        return None

    dados_agrupados = (
        dados_limpos.groupby('categoria')['faturamento']
        .sum()
        .reset_index()
    )
    # [CORREÇÃO 5]: orient='records' transforma a tabela em uma lista limpa de dicionários:
    # [{'categoria': 'Eletrônicos', 'faturamento': 9400.0}, ...]
    return dados_agrupados.to_dict(orient='records')


def resumo_dados(df: pd.DataFrame) -> dict | None:
    """5 - Retorna um resumo geral das métricas de vendas."""
    dados_limpos = _preparar_base_limpa(df)
    if dados_limpos is None:
        return None

    return {
        'faturamento_total': float(dados_limpos['faturamento'].sum()),
        'quantidade_total': int(dados_limpos['quantidade'].sum()),
        'ticket_medio': round(float(dados_limpos['faturamento'].mean()), 2),
        'maior_venda': float(dados_limpos['faturamento'].max()),
        'menor_venda': float(dados_limpos['faturamento'].min()),
        'qtd_vendas': int(dados_limpos['faturamento'].count()),
    }


# =====================================================================
# BLOCO DE TESTE LOCAL (Só roda ao dar Play diretamente neste arquivo)
# =====================================================================
if __name__ == '__main__':
    df_teste = criar_dataframe(VENDAS)

    print("\n--- 1. Faturamento por Produto ---")
    print(calcular_faturamento_por_produto(df_teste))

    print("\n--- 2. Faturamento Total ---")
    print(calcular_fat_total(df_teste))

    print("\n--- 3. Melhor Produto ---")
    print(retornar_melhor_produto(df_teste))

    print("\n--- 4. Faturamento por Categoria ---")
    print(calcular_fat_por_categoria(df_teste))

    print("\n--- 5. Resumo Geral ---")
    print(resumo_dados(df_teste))

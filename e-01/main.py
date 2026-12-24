#%%
import logging
from pathlib import Path

# [BOA PRÁTICA - IMPORTS LIMPOS]: Importamos apenas as funções públicas (sem '_')
from data.raw.vendas_01 import vendas
from src.transform.calcular_metrica_vendas import (
    criar_dataframe,
    calcular_faturamento_por_produto,
    calcular_fat_total,
    retornar_melhor_produto,
    calcular_fat_por_categoria,
    resumo_dados,
)

# Configuração do logging para rastrear cada etapa do pipeline
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)


def main() -> dict | None:
    """Orquestra o pipeline de extração, transformação e resumo de vendas."""
    logging.info("[PIPELINE]: Iniciando processamento de vendas...")

    # 1. EXTRACT (Validação de origem e leitura dos dados brutos)
    # [BOA PRÁTICA - PATHLIB]: Garante que o caminho funcione em qualquer sistema operacional
    path = Path(__file__).parent / 'data' / 'raw' / 'vendas_01.py'

    if not path.exists():
        logging.error(f"[EXTRACT]: Arquivo não encontrado em {path}")
        return None

    logging.info("[EXTRACT]: Dados brutos validados com sucesso.")
    df_bruto = criar_dataframe(vendas)

    if df_bruto is None:
        logging.error("[EXTRACT]: Falha ao carregar DataFrame.")
        return None

    # 2. TRANSFORM (Aplicação das regras de negócio e métricas)
    logging.info("[TRANSFORM]: Calculando métricas de vendas...")
    fat_produto = calcular_faturamento_por_produto(df_bruto)
    fat_total = calcular_fat_total(df_bruto)
    melhor_produto = retornar_melhor_produto(df_bruto)
    fat_categoria = calcular_fat_por_categoria(df_bruto)
    resumo = resumo_dados(df_bruto)

    # 3. LOAD / RETORNO (Consolidação dos resultados)
    logging.info("[PIPELINE]: Processamento finalizado com sucesso!")
    return {
        "faturamento_por_produto": fat_produto,
        "faturamento_total": fat_total,
        "melhor_produto": melhor_produto,
        "faturamento_por_categoria": fat_categoria,
        "resumo_geral": resumo,
    }


# [BOA PRÁTICA - ENTRYPOINT]: Protege a execução para rodar apenas quando executado diretamente
if __name__ == "__main__":
    resultados = main()

    if resultados:
        print("\n=== RESUMO GERAL DE VENDAS ===")
        print(resultados["resumo_geral"])
        print("\n=== MELHOR PRODUTO ===")
        print(resultados["melhor_produto"])


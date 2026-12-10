"""Configurações da API: caminhos dos arquivos e dados de integridade do modelo."""

from pathlib import Path

PASTA_API = Path(__file__).resolve().parent
PASTA_ML = PASTA_API / "MachineLearning"

PASTA_PIPELINES = PASTA_ML / "pipelines"

CAMINHO_MODELO = PASTA_PIPELINES / "modelo_vinhos.pkl"
CAMINHO_DADOS_TESTE = PASTA_ML / "data" / "vinhos_teste.csv"

# SHA-256 gerado na seção 13 do notebook. Deve ser atualizado sempre que o modelo for trocado.
HASH_MODELO = "1496c6343d246b775b21e4ff36702add864bfa156b8fa1e604216191e3d8840b"

# Modelos otimizados de outros algoritmos, exportados na seção 13 do notebook.
# São usados apenas no PyTest, para mostrar que o teste de desempenho recusa modelos piores.
CAMINHO_MODELO_ARVORE = PASTA_PIPELINES / "modelo_arvore.pkl"
HASH_MODELO_ARVORE = "d85349b1d4aed1d33f3100fb13bf8ffc4cfa625b535997ec88513b83ef96b4a2"
CAMINHO_MODELO_NB = PASTA_PIPELINES / "modelo_nb.pkl"
HASH_MODELO_NB = "8b49ecacbeb89fb5084b77b51a6a00865f76a6114cd5f7d3080ec9ab1cbcb5d2"

ATRIBUTOS = [
    "acidez_fixa",
    "acidez_volatil",
    "acido_citrico",
    "acucar_residual",
    "cloretos",
    "dioxido_enxofre_livre",
    "dioxido_enxofre_total",
    "densidade",
    "ph",
    "sulfatos",
    "alcool",
    "tipo_branco",
]
COLUNA_CLASSE = "classe"
ORDEM_CLASSES = ["baixa", "media", "alta"]

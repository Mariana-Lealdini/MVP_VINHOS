"""Testes de desempenho e de integridade dos modelos.

O mesmo teste de desempenho é aplicado ao modelo escolhido (KNN) e aos modelos
otimizados da Árvore de Classificação e do Naive Bayes. Apenas o modelo escolhido atende aos
limites mínimos, e os testes da Árvore e do Naive Bayes falham, o que mostra que o PyTest
impede a implantação de um modelo com desempenho inferior.

Executar a partir da pasta api/ com: pytest -v tests/test_modelo.py
"""

import shutil
from pathlib import Path

import pandas as pd
import pytest

from config import (
    CAMINHO_DADOS_TESTE,
    CAMINHO_MODELO,
    CAMINHO_MODELO_ARVORE,
    CAMINHO_MODELO_NB,
    HASH_MODELO,
    HASH_MODELO_ARVORE,
    HASH_MODELO_NB,
)
from model import Avaliador, Carregador, Modelo, ModeloAdulteradoError

# Limites mínimos para aceitar um modelo. Resultados no conjunto de teste (acurácia e F1 macro):
# KNN 0,608 e 0,586, Árvore 0,551 e 0,516, Naive Bayes 0,548 e 0,534, linha de base 0,437 e 0,203.
LIMITE_ACURACIA = 0.58
LIMITE_F1_MACRO = 0.55


@pytest.fixture(scope="module")
def dados_teste() -> tuple[pd.DataFrame, pd.Series]:
    """Conjunto de teste exportado pelo notebook, com vinhos que os modelos nunca viram."""
    return Carregador().carregar_dados(CAMINHO_DADOS_TESTE)


def avaliar(caminho: Path, hash_esperado: str,
            dados_teste: tuple[pd.DataFrame, pd.Series]) -> dict[str, float]:
    """Carrega o modelo após a conferência do hash e calcula as métricas no teste."""
    modelo = Modelo.carregar(caminho, hash_esperado)
    entradas, classes_reais = dados_teste
    return Avaliador().avaliar(modelo, entradas, classes_reais)


def verificar_limites(metricas: dict[str, float]) -> None:
    """Falha se a acurácia ou o F1 macro ficarem abaixo dos limites mínimos."""
    assert metricas["acuracia"] >= LIMITE_ACURACIA
    assert metricas["f1_macro"] >= LIMITE_F1_MACRO


def test_modelo_knn(dados_teste):
    """Modelo escolhido no notebook, em uso pela API. Deve passar."""
    verificar_limites(avaliar(CAMINHO_MODELO, HASH_MODELO, dados_teste))


def test_modelo_arvore(dados_teste):
    """Árvore de Classificação otimizada. Deve falhar por desempenho abaixo dos limites."""
    verificar_limites(avaliar(CAMINHO_MODELO_ARVORE, HASH_MODELO_ARVORE, dados_teste))


def test_modelo_nb(dados_teste):
    """Naive Bayes otimizado. Deve falhar por desempenho abaixo dos limites."""
    verificar_limites(avaliar(CAMINHO_MODELO_NB, HASH_MODELO_NB, dados_teste))


def test_modelo_adulterado_nao_e_carregado(tmp_path):
    copia = tmp_path / CAMINHO_MODELO.name
    shutil.copy(CAMINHO_MODELO, copia)
    with open(copia, "ab") as arquivo:
        arquivo.write(b"\x00")

    with pytest.raises(ModeloAdulteradoError):
        Modelo.carregar(copia, HASH_MODELO)

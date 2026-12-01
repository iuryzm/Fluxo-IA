"""Testes do registro e formatação da última execução no modelo Projeto."""
import re
import time

from pyresumidor.gui.modelos.projeto import Projeto


def test_projeto_inicial_sem_execucao():
    """Projeto recém-criado indica que nenhuma execução ocorreu na sessão."""
    proj = Projeto(nome="Meu Projeto")
    assert proj.ultimo_comando is None
    assert proj.ultima_execucao is None
    assert proj.ultimo_sucesso is None
    assert proj.formatar_ultima_execucao() == "Nenhuma execução nesta sessão."


def test_registrar_execucao_sucesso(monkeypatch=None):
    """Registra execução com sucesso e formata com marcador ✓ e hora HH:MM:SS."""
    proj = Projeto(nome="Meu Projeto")
    antes = time.time()
    proj.registrar_execucao("Mapear", sucesso=True)
    depois = time.time()

    assert proj.ultimo_comando == "Mapear"
    assert proj.ultimo_sucesso is True
    assert proj.ultima_execucao is not None
    assert antes <= proj.ultima_execucao <= depois

    texto = proj.formatar_ultima_execucao()
    assert texto.startswith("Última execução: Mapear ✓ — ")
    assert re.search(r"— \d{2}:\d{2}:\d{2}$", texto)


def test_registrar_execucao_falha_e_sobrescrita():
    """Registra falha com marcador ✗ e sobrescreve a execução anterior."""
    proj = Projeto(nome="Meu Projeto")
    proj.registrar_execucao("Mapear", sucesso=True)
    proj.registrar_execucao("Executar sequência", sucesso=False)

    assert proj.ultimo_comando == "Executar sequência"
    assert proj.ultimo_sucesso is False
    texto = proj.formatar_ultima_execucao()
    assert texto.startswith("Última execução: Executar sequência ✗ — ")
    assert re.search(r"— \d{2}:\d{2}:\d{2}$", texto)

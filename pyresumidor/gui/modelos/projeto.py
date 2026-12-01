"""Modelo de projeto.

A fonte de verdade do caminho é o .gitignore (é o que o core consome). A raiz é
DERIVADA dele (seu diretório-pai), então nunca há dois campos podendo divergir.
Será expandido na Fase 4 com exclusões, histórico de comandos e estatísticas.
"""
from __future__ import annotations
import time
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Projeto:
    """Representa um projeto aberto em uma aba da janela principal."""

    nome: str
    gitignore: str | None = None  # caminho do .gitignore; definido na página Identificar
    ultimo_comando: str | None = None
    ultima_execucao: float | None = None
    ultimo_sucesso: bool | None = None

    @property
    def raiz(self) -> str | None:
        """Diretório-raiz do projeto: o pai do .gitignore (o core usa .parent)."""
        if not self.gitignore:
            return None
        return str(Path(self.gitignore).resolve().parent)

    def registrar_execucao(self, comando: str, sucesso: bool = True) -> None:
        """Registra em memória o último comando executado neste projeto."""
        self.ultimo_comando = comando
        self.ultima_execucao = time.time()
        self.ultimo_sucesso = sucesso

    def formatar_ultima_execucao(self) -> str:
        """Formata o texto resumido da última execução para exibição no rodapé."""
        if not self.ultimo_comando or self.ultima_execucao is None:
            return "Nenhuma execução nesta sessão."
        marcador = "✓" if self.ultimo_sucesso else "✗"
        hora = time.strftime("%H:%M:%S", time.localtime(self.ultima_execucao))
        return f"Última execução: {self.ultimo_comando} {marcador} — {hora}"

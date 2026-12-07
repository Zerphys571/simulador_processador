"""Configurações globais e constantes do simulador de processador.

Define os caminhos principais dos diretórios do projeto e a lista de
instruções suportadas pela arquitetura simulada.

Attributes:
    MARCADOR_ROOT (str): Nome do arquivo marcador usado para localizar a raiz do projeto.
    DIR_RAIZ (Path): Caminho para o diretório raiz do simulador.
    ARQUIVOS (Path): Diretório destinado aos arquivos de entrada e saída da simulação.
    SRC (Path): Diretório contendo o código-fonte do simulador.
    lista_comandos (list[str]): Lista de instruções aceitas pelo processador.
"""

from pathlib import Path
from .caminhos import encontrar_raiz

# Caminhos e diretórios do projeto
MARCADOR_ROOT = ".simulador_root"
DIR_RAIZ = encontrar_raiz(MARCADOR_ROOT)
ARQUIVOS = DIR_RAIZ / "arquivos"
SRC = DIR_RAIZ / "src"

# Instruções suportadas pelo simulador
lista_comandos = [
    "LOAD", "STORE", "MOVE", "ADD", "SUB", "AND", "OR",
    "BRANCH", "BZERO", "BNEG", "NOP", "HALT",
]
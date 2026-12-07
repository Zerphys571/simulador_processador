"""Módulo principal com a lógica do simulador de processador.

Contém as funções responsáveis por validar valores numéricos, ler e interpretar
as instruções de entrada, executar o ciclo do processador (ULA, registradores,
memória RAM e desvios) e gerar os arquivos de saída da simulação.
"""

from pathlib import Path
from .config import ARQUIVOS, lista_comandos
from .caminhos import pasta_segura


def _eh_inteiro(valor: str) -> bool:
    """Verifica se uma string representa um número inteiro válido.

    Args:
        valor (str): Texto a ser verificado (ex: "7" ou "-5").

    Returns:
        bool: True se o texto puder ser convertido para inteiro, False caso contrário.
    """
    try:
        int(valor)
        return True
    except ValueError:
        return False


def entrada_instrucoes(arquivo_entrada: str | Path) -> list:
    """Lê o arquivo de entrada e converte suas linhas em instruções ou dados.

    Ignora linhas em branco, limita a leitura a 32 entradas e transforma cada
    linha em uma lista de tokens em maiúsculo (ou em int, caso a linha contenha
    apenas um número inteiro).

    Args:
        arquivo_entrada (str | Path): Nome ou caminho do arquivo de entrada.

    Returns:
        list: Lista contendo as instruções fatiadas (list[str]) e dados inteiros (int).
    """
    arquivo_entrada = pasta_segura(arquivo_entrada, ARQUIVOS)

    contador = 0
    lista_instrucoes = []
    with open(arquivo_entrada, "r", encoding="utf-8") as entrada:
        for linha in entrada:
            linha = linha.strip()
            if linha == "":
                continue
            elif contador >= 32:
                print("Número máximo de instruções atingido\n")
                break

            # Normaliza a instrução: remove vírgulas, converte para maiúsculo e separa em lista
            # Ex: "add r1, r2, r0" -> ["ADD", "R1", "R2", "R0"]
            partes = linha.replace(", ", " ").upper().split()

            # Se a linha contiver apenas um inteiro válido, salva como int para uso da ULA;
            # caso contrário, mantém a lista de tokens da instrução.
            if len(partes) == 1 and _eh_inteiro(partes[0]):
                lista_instrucoes.append(int(partes[0]))
            else:
                lista_instrucoes.append(partes)
    return lista_instrucoes


def execucao(lista_instrucoes: list) -> dict:
    """Executa o ciclo de instruções do processador simulado.

    Carrega as instruções na memória RAM (32 posições) e processa operações
    de movimentação de dados (LOAD, STORE, MOVE), lógica e aritmética
    (ADD, SUB, AND, OR) e desvios de fluxo (BRANCH, BZERO, BNEG, NOP, HALT).

    Args:
        lista_instrucoes (list): Lista de instruções e dados carregados da entrada.

    Returns:
        dict: Estado final do processador contendo as chaves "PC", "IR",
            "ULA", "REGISTRADORES" e "RAM".
    """
    PC = 0
    IR = ""
    RAM = [0] * 32
    ULA = 0

    REGISTRADORES = {
        "R0": 0,
        "R1": 0,
        "R2": 0,
        "R3": 0,
    }

    RAM[:len(lista_instrucoes)] = lista_instrucoes

    ir_relatorio = ""

    while PC >= 0 and PC < len(RAM):
        instrucao_completa = RAM[PC]
        IR = instrucao_completa[0]
        PC += 1

        if IR not in lista_comandos:
            continue

        # Guarda a instrução atual formatada como texto para o relatório final
        ir_relatorio = " ".join(instrucao_completa)

        # Movimentação de dados (LOAD, STORE, MOVE)
        if IR == "LOAD":
            REGISTRADORES[instrucao_completa[1]] = int(RAM[int(instrucao_completa[2])])
        if IR == "STORE":
            RAM[int(instrucao_completa[1])] = REGISTRADORES[instrucao_completa[2]]
        if IR == "MOVE":
            REGISTRADORES[instrucao_completa[1]] = REGISTRADORES[instrucao_completa[2]]

        # Operações lógicas e aritméticas (ULA)
        if IR == "ADD":
            ULA = REGISTRADORES[instrucao_completa[2]] + REGISTRADORES[instrucao_completa[3]]
            REGISTRADORES[instrucao_completa[1]] = ULA
        if IR == "SUB":
            ULA = REGISTRADORES[instrucao_completa[2]] - REGISTRADORES[instrucao_completa[3]]
            REGISTRADORES[instrucao_completa[1]] = ULA
        if IR == "AND":
            ULA = REGISTRADORES[instrucao_completa[2]] & REGISTRADORES[instrucao_completa[3]]
            REGISTRADORES[instrucao_completa[1]] = ULA
        if IR == "OR":
            ULA = REGISTRADORES[instrucao_completa[2]] | REGISTRADORES[instrucao_completa[3]]
            REGISTRADORES[instrucao_completa[1]] = ULA

        # Instruções de desvio e controle de fluxo
        if IR == "BRANCH":
            PC = int(instrucao_completa[1])

        if IR == "BZERO":
            if ULA == 0:
                PC = int(instrucao_completa[1])

        if IR == "BNEG":
            if ULA < 0:
                PC = int(instrucao_completa[1])

        if IR == "NOP":
            continue

        if IR == "HALT":
            break

    dicionario_relatorio = {
        "PC": PC,
        "IR": ir_relatorio,
        "ULA": ULA,
        "REGISTRADORES": REGISTRADORES,
        "RAM": RAM,
    }

    return dicionario_relatorio


def unidade_controle(dicionario: dict) -> None:
    """Gera o arquivo 'unidade_controle.txt' com o estado final de PC e IR.

    Args:
        dicionario (dict): Dicionário de relatório retornado pela função execucao.
    """
    with open(ARQUIVOS / "unidade_controle.txt", "w", encoding="utf-8") as uninho:
        uninho.write(f"PC: {str(dicionario['PC'])}")
        uninho.write("\n")
        uninho.write(f"IR: {dicionario['IR']}")


def banco_registradores(dicionario: dict) -> None:
    """Gera o arquivo 'banco_registradores.txt' com os valores finais de R0 a R3.

    Args:
        dicionario (dict): Dicionário de relatório retornado pela função execucao.
    """
    with open(ARQUIVOS / "banco_registradores.txt", "w", encoding="utf-8") as banquinho:
        banquinho.write(f"R0: {str(dicionario['REGISTRADORES']['R0'])}")
        banquinho.write("\n")

        banquinho.write(f"R1: {str(dicionario['REGISTRADORES']['R1'])}")
        banquinho.write("\n")

        banquinho.write(f"R2: {str(dicionario['REGISTRADORES']['R2'])}")
        banquinho.write("\n")

        banquinho.write(f"R3: {str(dicionario['REGISTRADORES']['R3'])}")

def memoria_ram(dicionario: dict) -> None:
    """Gera o arquivo 'memoria_ram.txt' com o conteúdo das 32 posições da RAM.

    Args:
        dicionario (dict): Dicionário de relatório retornado pela função execucao.
    """
    with open(ARQUIVOS / "memoria_ram.txt", "w", encoding="utf-8") as memorinha:
        i = 0

        while i < 32:
            memorinha.write(f"RAM[{i}]: {str(dicionario['RAM'][i])}")
            if i < 31:
                memorinha.write("\n")

            i += 1
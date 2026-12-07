"""Ponto de entrada principal do simulador de processador.

Orquestra o fluxo completo da simulação: leitura das instruções de entrada,
execução do ciclo do processador e geração dos arquivos de saída com o estado
final da unidade de controle, dos registradores e da memória RAM.
"""

from time import sleep
from modulos.logica import (
    banco_registradores,
    entrada_instrucoes,
    execucao,
    memoria_ram,
    unidade_controle,
)


def app() -> None:
    """Executa o fluxo principal da simulação e gera os relatórios finais.

    Lê as instruções a partir de ``entrada.txt``, processa a execução na ULA
    e grava os resultados nos arquivos ``unidade_controle.txt``,
    ``banco_registradores.txt`` e ``memoria_ram.txt``.
    """
    print("Executando as instruções do processador....")
    sleep(2)

    # Lê as instruções e carrega o estado inicial antes da execução na ULA
    instrucoes = entrada_instrucoes("entrada.txt")
    resultados_execucao = execucao(instrucoes)

    # Gera os arquivos de saída da simulação
    unidade_controle(resultados_execucao)
    banco_registradores(resultados_execucao)
    memoria_ram(resultados_execucao)

    print("Resultados prontos... Confira a pasta Arquivos")
    sleep(2)


if __name__ == "__main__":
    app()
"""Utilitários para resolução e validação de caminhos do projeto.

Contém funções para localizar o diretório raiz do simulador a partir de um
arquivo marcador e garantir que operações de leitura e escrita permaneçam
restritas ao diretório base permitido.
"""

from pathlib import Path


def encontrar_raiz(marcador: str, max_niveis: int = 5) -> Path:
    """Localiza o diretório raiz do projeto buscando por um arquivo marcador.

    Sobe na hierarquia de pastas a partir do diretório deste arquivo até
    encontrar o arquivo marcador especificado ou atingir o limite de níveis.

    Args:
        marcador (str): Nome do arquivo marcador que identifica a raiz
            (ex: ".simulador_root").
        max_niveis (int, optional): Quantidade máxima de diretórios acima a
            serem verificados. O padrão é 5.

    Returns:
        Path: Caminho absoluto para o diretório raiz encontrado.

    Raises:
        FileNotFoundError: Se o arquivo marcador não for encontrado dentro
            do limite de níveis especificado.
    """
    pasta_atual = Path(__file__).resolve().parent

    for _ in range(max_niveis + 1):
        if (pasta_atual / marcador).is_file():
            return pasta_atual

        if pasta_atual.parent == pasta_atual:
            break

        pasta_atual = pasta_atual.parent

    raise FileNotFoundError(
        f"O marcador {marcador} do diretório não foi encontrado em nenhum dos últimos níveis {max_niveis}"
    )


def pasta_segura(caminho: str | Path, dir_base: Path) -> Path:
    """Valida e resolve um caminho garantindo que esteja dentro do diretório base.

    Impede que caminhos relativos com ``..`` ou links simbólicos acessem ou
    criem arquivos fora da pasta permitida.

    Args:
        caminho (str | Path): Nome do arquivo ou subcaminho relativo desejado.
        dir_base (Path): Diretório base autorizado onde o arquivo deve residir.

    Returns:
        Path: Caminho absoluto e validado dentro de ``dir_base``.

    Raises:
        ValueError: Se o caminho resolvido apontar para fora de ``dir_base``.
    """
    dir_resolvido = dir_base.resolve()
    destino = (dir_resolvido / caminho).resolve()

    if not destino.is_relative_to(dir_resolvido):
        raise ValueError(f"Acesso fora do caminho permitido {caminho}")

    return destino
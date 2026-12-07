# Simulador de Processador

Simulador em Python de uma arquitetura simples de processador. O programa lê um conjunto de instruções e dados de um arquivo de entrada, executa o ciclo de processamento (Unidade de Controle, ULA, Banco de Registradores e Memória RAM) e exporta o estado final da simulação em arquivos de texto.

---

## Arquitetura Simulada

* **Memória RAM:** 32 posições (endereços de `0` a `31`) compartilhadas entre instruções e dados.
* **Registradores:** 4 registradores de propósito geral (`R0`, `R1`, `R2` e `R3`), inicializados em `0`.
* **Registradores de Controle e ULA:**
  * `PC` (*Program Counter*): aponta para a próxima instrução a ser executada.
  * `IR` (*Instruction Register*): armazena a instrução atual.
  * `ULA`: mantém o resultado da última operação aritmética ou lógica executada.

### Conjunto de Instruções Suportadas

| Categoria | Instrução | Descrição |
| :--- | :--- | :--- |
| **Movimentação de Dados** | `LOAD` | Carrega um valor da memória RAM para um registrador. |
| | `STORE` | Armazena o valor de um registrador em uma posição da RAM. |
| | `MOVE` | Copia o valor de um registrador para outro. |
| **Aritmética e Lógica (ULA)** | `ADD` | Soma dois registradores e armazena o resultado no registrador de destino. |
| | `SUB` | Subtrai dois registradores e armazena o resultado no registrador de destino. |
| | `AND` | Executa operação lógica `AND` bit a bit entre dois registradores. |
| | `OR` | Executa operação lógica `OR` bit a bit entre dois registradores. |
| **Controle de Fluxo** | `BRANCH` | Desvio incondicional de `PC` para um endereço específico. |
| | `BZERO` | Desvia o fluxo caso o último resultado da `ULA` seja igual a `0`. |
| | `BNEG` | Desvia o fluxo caso o último resultado da `ULA` seja negativo (`< 0`). |
| | `NOP` | Nenhuma operação (*No Operation*). |
| | `HALT` | Encerra a execução do simulador. |

---

## Estrutura do Projeto

O projeto utiliza um arquivo marcador `.simulador_root` na raiz para localizar e validar os caminhos de leitura e escrita:

```text
.
├── .simulador_root               # Arquivo marcador da raiz do projeto
├── arquivos/                     # Arquivos de entrada e relatórios de saída
│   ├── entrada.txt               # Instruções e dados de entrada (até 32 linhas)
│   ├── unidade_controle.txt      # Saída: valores finais de PC e IR
│   ├── banco_registradores.txt   # Saída: valores finais de R0 a R3
│   └── memoria_ram.txt           # Saída: estado final das 32 posições da RAM
└── src/
    ├── main.py                   # Ponto de entrada e orquestração da simulação
    └── modulos/
        ├── caminhos.py           # Resolução da raiz e validação de caminhos seguros
        ├── config.py             # Constantes de diretórios e instruções suportadas
        └── logica.py             # Leitura de entrada, ciclo de execução e geração de saídas
```

---

## Como Executar

### Pré-requisitos
* Python 3.10 ou superior (utiliza apenas a biblioteca padrão: `pathlib` e `time`).

### Passo a passo
1. Certifique-se de que o arquivo marcador `.simulador_root` exista na pasta raiz do projeto e que a pasta `arquivos/` contenha o arquivo `entrada.txt`.
2. Escreva as instruções ou valores inteiros iniciais no arquivo `arquivos/entrada.txt` (máximo de 32 entradas; linhas em branco são ignoradas).
3. Execute o simulador a partir do diretório `src/`:

```bash
python main.py
```

4. Confira os arquivos gerados dentro da pasta `arquivos/`:
   * `unidade_controle.txt`: valor final de `PC` na primeira linha e última instrução (`IR`) na segunda.
   * `banco_registradores.txt`: valores finais de `R0`, `R1`, `R2` e `R3` (um por linha).
   * `memoria_ram.txt`: conteúdo final das 32 posições da memória RAM.

---

## Exemplo de Arquivo de Entrada (`entrada.txt`)

```text
LOAD R1, 4
LOAD R2, 5
ADD R0, R1, R2
STORE 6, R0
10
25
0
HALT
# net-tools-cli

Ferramenta de linha de comando (CLI) desenvolvida em Python para diagnóstico básico de redes e cálculos de endereçamento IPv4, sem dependência de bibliotecas externas.

## Funcionalidades

1. **Calculadora de Sub-rede IPv4:** Calcula endereço de rede, broadcast, máscara de sub-rede, wildcard e faixa de hosts válidos a partir da notação CIDR.
2. **Teste de Conectividade (Ping ICMP):** Verifica a alcançabilidade de hosts IPv4 ou domínios (compatível com Windows e Linux).
3. **Verificador de Portas TCP:** Testa a disponibilidade de portas TCP específicas em um destino.

## Estrutura do Projeto

    net-tools-cli/
    ├── .github/workflows/ci.yml   # Pipeline de integração contínua (GitHub Actions)
    ├── src/
    │   ├── __init__.py
    │   ├── subnet_calc.py         # Cálculo de sub-redes IPv4
    │   ├── ping_tool.py           # Teste de conectividade ICMP
    │   └── port_scanner.py        # Scanner de portas TCP
    ├── tests/
    │   └── test_net_tools.py      # Testes unitários automatizados
    ├── main.py                    # Ponto de entrada e menu CLI
    ├── .gitignore
    ├── LICENSE
    └── README.md

## Como Executar

1. Clone o repositório:

    git clone [https://github.com/cebaspc-coder/net-tools-cli.git](https://github.com/cebaspc-coder/net-tools-cli.git)
    cd net-tools-cli

2. Execute a aplicação (requer Python 3.8+):

    python main.py

3. Para rodar os testes unitários:

    python -m unittest discover -s tests -v

## Autor

* **Sebastião Paulino da Costa** — Curso Superior de Tecnologia em Redes de Computadores (IFRN)

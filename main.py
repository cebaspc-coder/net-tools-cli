
from src.subnet_calc import executar_calculadora
from src.ping_tool import executar_ping
from src.port_scanner import executar_scanner

def exibir_menu():
    print("\n=== NET-TOOLS CLI v1.0 ===")
    print("1. Calculadora de Sub-rede IPv4")
    print("2. Teste de Conectividade (Ping)")
    print("3. Verificador de Portas TCP")
    print("0. Sair")

def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            executar_calculadora()
        elif opcao == "2":
            executar_ping()
        elif opcao == "3":
            executar_scanner()
        elif opcao == "0":
            print("Encerrando o net-tools-cli...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
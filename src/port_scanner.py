import socket

def verificar_porta(host: str, porta: int, timeout: float = 1.0) -> bool:
    if not (1 <= porta <= 65535):
        raise ValueError("A porta deve estar entre 1 e 65535.")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return sock.connect_ex((host, porta)) == 0

def executar_scanner():
    host = input("Digite o IP ou domínio de destino: ").strip()
    if not host:
        print("[ERRO] O host não pode estar vazio.")
        return
    try:
        porta = int(input("Digite a porta TCP (ex: 80, 443, 22): ").strip())
        aberta = verificar_porta(host, porta)
        estado = "ABERTA" if aberta else "FECHADA/FILTRADA"
        print(f"Porta {porta}/TCP em {host}: {estado}")
    except ValueError as erro:
        print(f"[ERRO] Entrada inválida: {erro}")
    except socket.gaierror:
        print(f"[ERRO] Não foi possível resolver o host '{host}'.")

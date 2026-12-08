import ipaddress

def calcular_subrede(cidr: str) -> dict:
    rede = ipaddress.IPv4Network(cidr, strict=False)
    hosts = list(rede.hosts())
    return {
        "rede": str(rede.network_address),
        "broadcast": str(rede.broadcast_address),
        "mascara": str(rede.netmask),
        "wildcard": str(rede.hostmask),
        "total_hosts": len(hosts),
        "primeiro_host": str(hosts[0]) if hosts else "N/A",
        "ultimo_host": str(hosts[-1]) if hosts else "N/A",
    }

def executar_calculadora():
    cidr = input("Digite o IP/CIDR (ex: 192.168.1.10/24): ").strip()
    try:
        resultado = calcular_subrede(cidr)
        print(f"\n--- Resultado para {cidr} ---")
        for chave, valor in resultado.items():
            print(f"{chave.replace('_', ' ').capitalize()}: {valor}")
    except ValueError:
        print("[ERRO] Formato inválido. Utilize a notação IP/máscara (ex: 10.0.0.1/24).")

import platform
import subprocess

def testar_ping(host: str, pacotes: int = 2) -> bool:
    parametro = "-n" if platform.system().lower() == "windows" else "-c"
    comando = ["ping", parametro, str(pacotes), host]
    resultado = subprocess.run(comando, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return resultado.returncode == 0

def executar_ping():
    host = input("Digite o IP ou domínio para testar (ex: 8.8.8.8): ").strip()
    print(f"Testando conectividade com {host}...")
    if testar_ping(host):
        print(f"[OK] O host {host} está acessível!")
    else:
        print(f"[FALHA] Não foi possível alcançar {host}.")

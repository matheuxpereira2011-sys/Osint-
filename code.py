import os
import time
import random
import subprocess

# ==========================================
# CONFIGURACOES
# ==========================================

TITULO = "SubSociety"
INTERVALO = 1  # segundos entre notificacoes

MENSAGENS = [
    "Hacked by SubSociety",
  
]


# ==========================================
# TELA PRINCIPAL
# ==========================================

def show_hack_screen():
    os.system("clear")

    print("\n" * 3)
    print("╔══════════════════════════════════════╗")
    print("║                                      ║")
    print("// hackeado pela SubSociety║")
    print("║                                      ║")
    print("║                                      ║")
    print("║                                      ║")
    print("╚══════════════════════════════════════╝")

    


# ==========================================
# VOLUME
# ==========================================



# ==========================================
# NOTIFICACOES
# ==========================================

def send_notifications():
    contador = 0

    
    while True:
        mensagem = random.choice(MENSAGENS)

        resultado = subprocess.run(
            [
                "termux-notification",
                "--title", TITULO,
                "--content", mensagem
            ],
            capture_output=True,
            text=True
        )

        if resultado.returncode == 0:
            contador += 1
            print(f"[{contador}] Notificacao enviada: {mensagem}")
        else:
            print("[ERRO] Falha ao enviar notificacao.")
            print(resultado.stderr)

            break

        time.sleep(INTERVALO)


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

def main():
    try:
        show_hack_screen()
        set_volume()
        send_notifications()

    except KeyboardInterrupt:
        print("\n\n[OK] Simulacao encerrada.")

    except Exception as erro:
        print(f"\n[ERRO] {erro}")


if __name__ == "__main__":
    main()

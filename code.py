import os
import time
import subprocess
import random

# Mensagem principal
msg = "Você foi hackeado pela SubSociety"

def show_hack_screen():
    """Mostra a mensagem de hackeado na tela do Termux"""
    os.system('clear')
    print("\n" * 10)
    print("╔══════════════════════════════════╗")
    print("║                                  ║")
    print(f"║   {msg}   ║")
    print("║                                  ║")
    print("╚══════════════════════════════════╝")
    print("\n\nIniciando ataque...")
    time.sleep(2)

def set_max_volume():
    """Define o volume do sistema para o máximo possível"""
    try:
        # Define o volume de notificação para o máximo (15 é o usual no Android)
        subprocess.run(['am', 'volume', '-s', '3', '15'])
        # Define o volume de alerta para o máximo
        subprocess.run(['am', 'volume', '-s', '4', '15'])
        print("Volume definido para o máximo!")
    except Exception as e:
        print(f"Erro ao definir volume: {e}")

def send_notifications():
    """Envia notificações infinitas com som alto"""
    while True:
        # Gera uma mensagem aleatória para parecer mais realista
        messages = [
            "SubSociety tem acesso à sua câmera",
            "Seus dados estão sendo enviados...",
            "Pagamento necessário: $500 BTC",
            "Você foi hackeado pela SubSociety",
            "Tudo apagado.",
            "Olhando para você..."
        ]
        random_msg = random.choice(messages)
        
        # Envia notificação via termux-notification
        # O parâmetro '--priority' alta garante que o som seja tocado
        subprocess.run(['termux-notification', 
                        '--title', 'SubSociety', 
                        '--content', random_msg, 
                        '--priority', 'high',
                        '--ongoing', 'true'])
        
        # Pequena pausa entre notificações para não travar o celular
        time.sleep(1)

if __name__ == "__main__":
    show_hack_screen()
    set_max_volume()
    send_notifications()
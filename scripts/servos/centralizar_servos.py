"""
Leva os servos HD-1910 do Microduck para o meio (posição 2048) antes de colocar os chifres (horns).

Pode ligar os servos em corrente (um no outro pelas duas entradas) ou um por vez.
Com o USB da URT-2 como única alimentação, o script move UM servo de cada vez.

Uso (Windows, PowerShell):
    py centralizar_servos.py            # detecta a porta e procura IDs 10-14, 20-24, 30-34
    py centralizar_servos.py COM5
"""
import sys
import time

try:
    from scservo_sdk import PortHandler, PacketHandler, COMM_SUCCESS
except ImportError:
    sys.exit("Falta o SDK. Rode:  py -m pip install feetech-servo-sdk")

BAUD = 1_000_000
REG_TORQUE = 40      # 1 = liga o torque
REG_GOAL = 42        # posição alvo (2 bytes)
REG_SPEED = 46       # velocidade (2 bytes)
REG_POS = 56         # posição atual (2 bytes)
MEIO = 2048
IDS = [10, 11, 12, 13, 14, 20, 21, 22, 23, 24, 30, 31, 32, 33, 34]
NOMES = {10: "quadril yaw dir.", 11: "quadril roll dir.", 12: "quadril pitch dir.", 13: "joelho dir.",
         14: "tornozelo dir.", 20: "quadril yaw esq.", 21: "quadril roll esq.", 22: "quadril pitch esq.",
         23: "joelho esq.", 24: "tornozelo esq.", 30: "pescoço pitch", 31: "cabeça pitch",
         32: "cabeça yaw", 33: "cabeça roll", 34: "boca"}


def escolher_porta():
    if len(sys.argv) > 1:
        return sys.argv[1]
    from serial.tools import list_ports
    portas = list(list_ports.comports())
    ch = [p for p in portas if "CH34" in (p.description or "").upper() or p.vid == 0x1A86]
    if len(ch) == 1:
        print(f"Porta encontrada: {ch[0].device}")
        return ch[0].device
    for p in portas:
        print(f"  {p.device}  {p.description}")
    return input("Digite a porta da URT-2 (ex.: COM5): ").strip()


def main():
    port = PortHandler(escolher_porta())
    pkt = PacketHandler(0)
    if not port.openPort() or not port.setBaudRate(BAUD):
        sys.exit("Não consegui abrir a porta. Feche o FD se estiver aberto.")

    achados = [i for i in IDS if pkt.ping(port, i)[1] == COMM_SUCCESS]
    if not achados:
        sys.exit("Nenhum servo com ID 10-34 respondeu. Confira a ligação.")
    print("Servos encontrados:", ", ".join(f"{i} ({NOMES[i]})" for i in achados))

    for sid in achados:
        pkt.write2ByteTxRx(port, sid, REG_SPEED, 400)
        pkt.write1ByteTxRx(port, sid, REG_TORQUE, 1)
        pkt.write2ByteTxRx(port, sid, REG_GOAL, MEIO)
        pos = None
        for _ in range(40):                       # até ~4 s
            time.sleep(0.1)
            pos, res, _ = pkt.read2ByteTxRx(port, sid, REG_POS)
            if res == COMM_SUCCESS and abs(pos - MEIO) <= 5:
                break
        print(f"  ID {sid:>2} {NOMES[sid]:<20} posição {pos}  {'OK' if pos is not None and abs(pos - MEIO) <= 5 else 'VERIFIQUE'}")

    input("\nTodos no meio e com torque ligado (seguram a posição).\n"
          "Coloque os chifres agora, alinhados o mais reto possível com a peça.\n"
          "Tecle Enter para desligar o torque e sair... ")
    for sid in achados:
        pkt.write1ByteTxRx(port, sid, REG_TORQUE, 0)
    port.closePort()
    print("Torque desligado. Pronto.")


if __name__ == "__main__":
    main()

"""
Configurar os servos Feetech HD-1910 do Microduck (um de cada vez) com a URT-2.

O que faz em cada servo:
  1. Procura o servo no barramento (tem que ter só UM ligado).
  2. Liga a proteção de tensão (bit 1) e de sobrecorrente (bit 8) no registrador
     19 "condição de descarga", sem desligar as que já estavam ligadas (ex.: temperatura).
  3. Troca o ID (registrador 5).
  4. Grava na EPROM: destrava (55 = 0), escreve, trava de novo (55 = 1).
  5. Confere lendo de volta pelo ID novo.

Não mexe em baud, modo, PID nem posição do meio.

Uso (Windows, PowerShell):
    py -m pip install feetech-servo-sdk
    py configurar_servos.py            # detecta a porta COM sozinho
    py configurar_servos.py COM5       # ou informe a porta
"""
import sys
import time

try:
    from scservo_sdk import PortHandler, PacketHandler, COMM_SUCCESS
except ImportError:
    sys.exit("Falta o SDK. Rode:  py -m pip install feetech-servo-sdk")

BAUD = 1_000_000
REG_ID = 5
REG_UNLOAD = 19          # condição de descarga (proteções), bitmask
REG_LOCK = 55            # 0 = grava na EPROM, 1 = travado
PROT_VOLTAGE = 1
PROT_OVERCURRENT = 8

ORDEM = [
    (10, "quadril yaw DIREITO"), (11, "quadril roll DIREITO"), (12, "quadril pitch DIREITO"),
    (13, "joelho DIREITO"), (14, "tornozelo DIREITO"),
    (20, "quadril yaw ESQUERDO"), (21, "quadril roll ESQUERDO"), (22, "quadril pitch ESQUERDO"),
    (23, "joelho ESQUERDO"), (24, "tornozelo ESQUERDO"),
    (30, "pescoço pitch"), (31, "cabeça pitch"), (32, "cabeça yaw"),
    (33, "cabeça roll"), (34, "boca"),
]


def escolher_porta():
    if len(sys.argv) > 1:
        return sys.argv[1]
    from serial.tools import list_ports
    portas = list(list_ports.comports())
    ch34x = [p for p in portas if "CH34" in (p.description or "").upper()
             or (p.vid == 0x1A86)]
    if len(ch34x) == 1:
        print(f"Porta encontrada: {ch34x[0].device}  ({ch34x[0].description})")
        return ch34x[0].device
    print("Portas disponíveis:")
    for p in portas:
        print(f"  {p.device}  {p.description}")
    return input("Digite a porta da URT-2 (ex.: COM5): ").strip()


def procurar(pkt, port):
    """Devolve a lista de IDs que respondem (0..253). Tenta ID 1 primeiro (fábrica)."""
    model, res, _ = pkt.ping(port, 1)
    if res == COMM_SUCCESS:
        achados = [1]
        # confirma que não tem outro servo junto
        for i in range(0, 254):
            if i != 1 and pkt.ping(port, i)[1] == COMM_SUCCESS:
                achados.append(i)
        return achados
    return [i for i in range(0, 254) if pkt.ping(port, i)[1] == COMM_SUCCESS]


def escrever(pkt, port, sid, reg, val):
    res, err = pkt.write1ByteTxRx(port, sid, reg, val)
    if res != COMM_SUCCESS:
        raise RuntimeError(f"falha ao escrever reg {reg} no ID {sid}: {pkt.getTxRxResult(res)}")
    if err:
        print(f"  aviso do servo: {pkt.getRxPacketError(err)}")


def ler(pkt, port, sid, reg):
    val, res, err = pkt.read1ByteTxRx(port, sid, reg)
    if res != COMM_SUCCESS:
        raise RuntimeError(f"falha ao ler reg {reg} no ID {sid}: {pkt.getTxRxResult(res)}")
    return val


def configurar(pkt, port, atual, novo):
    prot = ler(pkt, port, atual, REG_UNLOAD)
    prot_nova = prot | PROT_VOLTAGE | PROT_OVERCURRENT
    escrever(pkt, port, atual, REG_LOCK, 0)            # destrava EPROM
    escrever(pkt, port, atual, REG_UNLOAD, prot_nova)
    escrever(pkt, port, atual, REG_ID, novo)           # a partir daqui responde no ID novo
    time.sleep(0.05)
    escrever(pkt, port, novo, REG_LOCK, 1)             # trava de novo
    time.sleep(0.05)
    # confere
    if ler(pkt, port, novo, REG_ID) != novo:
        raise RuntimeError("ID não confere na leitura de volta")
    if ler(pkt, port, novo, REG_UNLOAD) != prot_nova:
        raise RuntimeError("proteções não conferem na leitura de volta")
    print(f"  proteções: {prot} -> {prot_nova}  (tensão + sobrecorrente ligadas)")


def main():
    porta = escolher_porta()
    port = PortHandler(porta)
    pkt = PacketHandler(0)
    if not port.openPort() or not port.setBaudRate(BAUD):
        sys.exit(f"Não consegui abrir {porta} a {BAUD}. Confira a porta e feche o FD se estiver aberto.")

    print("\nLembrete: ligue o USB ANTES de conectar o servo. Um servo por vez.")
    print("Enter = configurar · v = só ver qual ID está ligado · p = pular · q = sair\n")

    for novo, nome in ORDEM:
        while True:
            r = input(f">>> Conecte o servo para {nome} (ID {novo}) e tecle Enter: ").strip().lower()
            if r == "q":
                port.closePort()
                return
            if r == "v":
                ids = procurar(pkt, port)
                print(f"  IDs respondendo: {ids or 'nenhum'}\n")
                continue
            if r == "p":
                print("  pulado\n")
                break
            print("  procurando...")
            ids = procurar(pkt, port)
            if not ids:
                print("  Nenhum servo respondeu. Confira: fio S, S/G invertidos, USB antes do servo.\n")
                continue
            if len(ids) > 1:
                print(f"  Tem mais de um servo respondendo ({ids}). Deixe só UM ligado.\n")
                continue
            atual = ids[0]
            if atual == novo:
                print(f"  Este servo já é o ID {novo}. Vou só conferir as proteções.")
            elif atual != 1 and atual in [i for i, _ in ORDEM]:
                ok = input(f"  Atenção: este servo já é o ID {atual}. Trocar para {novo}? (s/N) ").lower()
                if ok != "s":
                    continue
            try:
                configurar(pkt, port, atual, novo)
            except RuntimeError as e:
                print(f"  ERRO: {e}\n")
                continue
            print(f"  OK: ID {atual} -> {novo}. Etiquete: \"{nome} {novo}\".")
            print("  Para ter certeza que gravou na EPROM: desconecte, reconecte e tecle 'v'.\n")
            break

    port.closePort()
    print("Pronto.")


if __name__ == "__main__":
    main()

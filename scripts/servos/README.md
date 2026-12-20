# Scripts dos servos Feetech HD-1910

Rodam no Windows, Mac ou Linux com a placa **FE-URT-2** no USB. Precisa de Python 3 e do SDK da Feetech:

```
py -m pip install feetech-servo-sdk      # Windows
pip install feetech-servo-sdk            # Mac / Linux
```

| Script | O que faz |
|---|---|
| `configurar_servos.py` | Um servo por vez: grava o ID (10–14 perna direita, 20–24 esquerda, 30–34 cabeça) e liga a proteção de tensão e de sobrecorrente. |
| `centralizar_servos.py` | Com os servos já programados e encadeados: leva cada um para o meio (2048) e segura com torque enquanto você coloca os discos e monta. |

Ligação na URT-2: pino 1 (sinal) no **S** da porta branca, pino 2 (meio, V) no **V1** e pino 3 (GND) no **G** do borne azul. Chave de nível em 5 V. Ligue o USB **antes** do servo.

# Lista de materiais e preços

Tudo o que foi comprado para a primeira montagem, quase tudo no AliExpress, em dezembro de 2026.
Os valores são os **pagos de verdade, com frete e imposto**, salvo onde está indicado. Preços e anúncios
mudam; se achar mais barato, mande um *pull request* (veja "Como ajudar" no [README](README.md)).

**Total para o pato andar: ≈ R$ 3.100. Com todos os opcionais: ≈ R$ 3.640.**

## Essencial

### Servos — ≈ R$ 1.790

15 × **Feetech HD-1910** (12 kg, 6 V, eixo duplo, barramento TTL), ≈ R$ 120 cada. O preço varia bastante entre lojas e
variações (HD1910, HD1910M, HD-1910-C); vale comparar. Os anúncios usados na primeira montagem, em 8 pedidos:

[1005013705472630](https://pt.aliexpress.com/item/1005013705472630.html) ·
[1005013413792270](https://pt.aliexpress.com/item/1005013413792270.html) ·
[1005013429290333](https://pt.aliexpress.com/item/1005013429290333.html) ·
[1005013415306259](https://pt.aliexpress.com/item/1005013415306259.html) ·
[1005013390886708](https://pt.aliexpress.com/item/1005013390886708.html) ·
[1005013539301756](https://pt.aliexpress.com/item/1005013539301756.html) ·
[1005013609184988](https://pt.aliexpress.com/item/1005013609184988.html) ·
[1005013339287848](https://pt.aliexpress.com/item/1005013339287848.html)

### Eletrônica — ≈ R$ 1.150

| Item | Qtd | Pago | Link |
|---|---|---|---|
| Radxa ZERO 3W (1 GB RAM é suficiente) | 1 | ≈ R$ 232 (preço do anúncio) | [1005007614734251](https://pt.aliexpress.com/item/1005007614734251.html) |
| "Chapéu" (HAT) Microduck para a Radxa — alimentação e barramento dos servos | 1 | R$ 279,54 | [1005013589535285](https://pt.aliexpress.com/item/1005013589535285.html) |
| Conector 2×20 pinos (a Radxa vem sem o conector soldado) | 1 | R$ 39,10 | [1005012943223209](https://pt.aliexpress.com/item/1005012943223209.html) |
| Módulo IMU para réplica do Microduck (LSM6DSV16X) | 1 | R$ 396,67 junto com o hub | [1005013632938309](https://pt.aliexpress.com/item/1005013632938309.html) |
| Hub de distribuição dos servos (com cabo e parafusos) | 1 | (no pedido acima) | [1005013619647951](https://pt.aliexpress.com/item/1005013619647951.html) |
| Bateria Viltrox NP-F550 com carga USB-C | 1 | R$ 111,69 | [1005009889508088](https://pt.aliexpress.com/item/1005009889508088.html) |
| Dissipador de cobre para Radxa ZERO 3W | 1 | R$ 37,33 | [1005012750436919](https://pt.aliexpress.com/item/1005012750436919.html) |
| Cartão microSD SanDisk A1 | 1 | R$ 55,29 | [1005009230821534](https://pt.aliexpress.com/item/1005009230821534.html) |

### Mecânica e impressão — ≈ R$ 165

| Item | Qtd | Pago | Link |
|---|---|---|---|
| Parafusos autoatarraxantes M2 e M2,6, cabeça Phillips (HZYUEGOU) | 4 pedidos | ≈ R$ 49 no total | [1005002305665195](https://pt.aliexpress.com/item/1005002305665195.html) |
| Trava-rosca 243 (só para parafuso em metal) | 1 | R$ 12,12 | [1005012101049996](https://pt.aliexpress.com/item/1005012101049996.html) |
| PLA (≈ 315 g; usado Creality Hyper PLA) | — | ≈ R$ 30 | qualquer PLA de boa qualidade |
| TPU 95A 1,75 mm, 250 g (bico e mandíbula macios, ≈ 25 g) | 1 | R$ 71,95 | [1005009131466018](https://pt.aliexpress.com/item/1005009131466018.html) |

Peças de alumínio **não** são necessárias: a `placa4` imprime as mesmas peças em PLA.

## Opcional — ≈ R$ 535

| Item | Para quê | Pago | Link |
|---|---|---|---|
| Câmera **IMX219 de 160°** com cabo para Pi Zero (22 pinos) | Visão | ≈ R$ 82 (preço do anúncio + imposto estimado) | [1005007274396582](https://pt.aliexpress.com/item/1005007274396582.html), opção "160 Degree" |
| Alto-falante **3525** (35 × 25 mm), 8 Ω 2 W | Som | ≈ R$ 13 (preço do anúncio + imposto estimado) | [1005008626624201](https://pt.aliexpress.com/item/1005008626624201.html), opção "8 ohm 2W" |
| Sensor ToF VL53L5X V2 (VL53L5CX, com tampa) | Detectar obstáculos | R$ 74,67 | [1005006864257651](https://pt.aliexpress.com/item/1005006864257651.html) |
| Cabo SH1.0 de 4 pinos | Ligar o sensor ToF | R$ 13,33 | [1005007892626871](https://pt.aliexpress.com/item/1005007892626871.html) |
| Peças metálicas Microduck em alumínio (kit de 7 peças + rolamentos) | Mais rigidez que o PLA | R$ 255,93 (2 pedidos) | [1005013681691620](https://pt.aliexpress.com/item/1005013681691620.html) |
| Controle sem fio estilo Switch Pro (Bluetooth) | Pilotar o pato | R$ 96,12 | [1005011977372278](https://pt.aliexpress.com/item/1005011977372278.html) |

**Câmera:** compre a IMX219, que liga no conector de câmera da Radxa. É o sensor que o software do pato espera.
Não compre a câmera USB vendida como "acessório Microduck": o serviço de vídeo do pato não foi feito para ela.
Cuidado também com as OV5647, bem parecidas e mais baratas, que usam outro sensor. Ligue o cabo sempre com tudo
desligado e confira o lado dos contatos nas duas pontas.

**Alto-falante:** liga na saída "Speak." do HAT, que já tem o amplificador e um microfone na placa. Conforme o vendedor,
o HAT vem com borne de parafuso ou com um conector branco pequeno de 2 pinos (medido por foto: passo de 1,25 mm, o
mesmo do plugue deste alto-falante). Se não encaixar, solde os dois fios nos dois furos dourados ao lado de "Speak." (TP3 e TP4 no projeto oficial, a saída do amplificador). Nunca ligue
nenhum dos dois fios ao GND.

Sobre o controle: o guia de pareamento do software oficial
([`pair-a-gamepad.md`](https://github.com/pollen-robotics/microduck/blob/main/docs/robot/pair-a-gamepad.md))
cita controles Xbox, DualSense e os "Pro Controller" genéricos estilo Nintendo Switch. O genérico é o mais barato.
Quem já tem um desses não precisa comprar. Para parear: `sudo robotctl pad pair`.

## Dicas de compra

- **Choice:** o frete fica grátis quando os itens Choice do pedido passam de R$ 99. Junte os itens pequenos.
- **Imposto:** o AliExpress mostra o imposto estimado antes de pagar; os valores desta lista já o incluem.
- **Prazo:** a previsão de entrega dos pedidos foi de 2 a 3 semanas. Imprima as peças enquanto espera.

## Pendências

- Confirmar na montagem o encaixe da câmera de 160° nos quatro pinos da face (furos a 21 × 13,5 mm no modelo) e a
  passagem da lente pelo olho (furo de 14,4 mm).
- Confirmar com a peça na mão o plugue do alto-falante no HAT de conector branco (1,25 mm, medido por foto).

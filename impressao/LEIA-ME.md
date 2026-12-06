# Microduck (Feetech HD-1910) — impressão na Creality K1 Max

Arquivos reorganizados a partir do projeto oficial de impressão da réplica
(`microduck-replica-cad`, versão 2026-11-19, modelos de **机械行者Robo / fanhao375**,
licença CC BY-NC-SA 4.0). As peças estão na mesma orientação do autor, só redistribuídas
para a mesa de 300 × 300 mm da K1 Max e separadas por material.

## Jeito mais rápido: projetos prontos

A pasta `creality_print_k1max/` tem os projetos já configurados e fatiados no
**Creality Print 7** (impressora "K1 Max_CFS-C", bico 0,4, Creality Hyper PLA no slot 1 do CFS,
perfil de processo "Microduck PLA 0.20 - K1 Max"). Abra, confira o slot do filamento e envie:

| Arquivo | Tempo | PLA |
|---|---|---|
| `PRONTO_0_teste_quadril.3mf` | 28 min | 5 g |
| `PRONTO_placa3_pernas.3mf` | 4h54 | 89 g |
| `PRONTO_placa2_tronco.3mf` | 4h31 | 83 g |
| `PRONTO_placa1_cabeca.3mf` | 6h34 | 138 g |

Se o Creality Print avisar que a impressora "K1 Max" não é compatível com a predefinição
"K1 Max_CFS-C", é só diferença de nome no cadastro da impressora: com o CFS-C instalado,
o perfil CFS-C é o certo. Não troque para o perfil "K1 Max" simples.

As placas abaixo (`placas_3mf/`) são as mesmas peças sem configuração, para outro fatiador.

## O que imprimir

| Arquivo | Material | Peças | Altura máx. |
|---|---|---|---|
| `placa1_PLA_cabeca.3mf` | PLA | cascos da cabeça (superior e inferior), mandíbula, face, olhos, pescoço pitch | 116 mm |
| `placa2_PLA_tronco.3mf` | PLA | cascos do tronco (esq./dir.), suporte dos motores, suporte da bateria, trava da placa banana, 2 hip, 2 yaw2roll, yaw_roll_motion | 55 mm |
| `placa3_PLA_pernas.3mf` | PLA | 2 coxas, 2 canelas, 2 tornozelos, 2 pés, 2 solas | 41 mm |
| `placa4_PLA_placas_finas_opcional_se_usar_aluminio.3mf` | PLA | 2 placas de reforço da coxa, base do tronco, 2 suportes de rolamento, 2 placas do pescoço | 4 mm |
| `placa5_TPU_bico_e_mandibula.3mf` | **TPU** | mandíbula macia, bico macio | 8 mm |
| `opcional_patins/` | PLA + TPU | só para a versão com patins — **não precisa para andar** | — |

* **Placa 4:** são as peças que o seu kit de 7 peças de alumínio substitui.
  Se for usar o alumínio, pode pular. Como são finas e rápidas (uns minutos),
  vale imprimir assim mesmo como reserva.
* **Placa 5 (TPU):** no projeto original essas duas peças estavam misturadas
  numa placa de PLA, mas o autor pede TPU para elas. Por isso ficaram numa placa própria.
  A mandíbula macia foi deitada sobre o lado mais plano (primeira camada 4× maior e quase
  sem balanço), para não precisar de suporte — suporte em TPU é muito difícil de remover.
* As demais peças estão na orientação do autor, que é a melhor ou empata com a melhor
  entre as posições estáveis testadas. O suporte da bateria, a mandíbula de PLA e os cascos
  da cabeça encostam pouco na mesa nessa posição: use suporte em árvore e brim neles.
* `STL_pecas_individuais/` tem cada peça separada (a quantidade está no nome, ex. `canela_x2.stl`),
  caso queira reimprimir só uma.
* Total: 35 peças para o pato que anda (41 com os patins).

## Como abrir as placas sem configuração (Creality Print ou OrcaSlicer)

1. Abra um arquivo `.3mf` de cada vez (cada arquivo = uma placa).
   Se o programa perguntar se quer juntar tudo em **um objeto com várias partes**, responda **Não**.
2. Escolha a impressora **Creality K1 Max (bico 0.4)**.
3. Selecione o filamento (PLA ou TPU) e fatie.

## Configuração recomendada

O autor imprimiu numa Bambu P2S com: camada 0,2 mm, 2 paredes, 15 % de preenchimento grid,
suporte em árvore automático e brim automático. Para a K1 Max eu sugiro:

**PLA (placas 1 a 4)**
* Camada 0,2 mm, bico 0,4
* **3 paredes** (mais firme nos encaixes dos servos e nos parafusos autoatarraxantes)
* Topo 5 camadas, fundo 3
* Preenchimento **20 % gyroid**
* **Suporte em árvore, automático** (a cabeça e alguns suportes têm balanços)
* **Brim automático**, principalmente na placa 1 (cascos da cabeça têm 116 mm de altura)
* Pode usar o CFS normalmente

**TPU 95A (placa 5)**
* **Alimente direto na extrusora, sem passar pelo CFS** — a Creality não recomenda TPU no CFS
* 220–230 °C, mesa 40–50 °C
* Velocidade baixa: 25–40 mm/s, fluxo volumétrico máx. ~3–4 mm³/s
* Retração pequena (0,5–1 mm) ou desligada; ventilador 50–100 %
* 2–3 paredes, 15–20 % de preenchimento (fica macio, como o original)

## Dicas antes de imprimir tudo

* **Teste o encaixe primeiro:** imprima um `quadril_hip_x2.stl` sozinho e confira se o
  servo HD-1910 e os parafusos M2 entram bem. Se ficar justo ou folgado demais, ajuste a
  compensação de furos/XY no fatiador antes de imprimir o resto.
* Seque o TPU antes de usar (ele absorve umidade fácil).
* Manual de montagem em português: `../docs/Manual de montagem Microduck PT.pdf`
  (original em chinês, 21 páginas: `../docs/manual_original_chines.pdf`).
* Vídeos de montagem: playlist "MicroDuck 从零安装教程" do canal 机械行者Robo no Bilibili.

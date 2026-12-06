# Microduck — minha montagem

Montagem de uma **réplica do Microduck**, o pato bípede da Pollen Robotics. Esta versão usa servos
**Feetech HD-1910** e uma **Radxa ZERO 3W**. As peças são impressas numa **Creality K1 Max**.

Este repositório guarda os arquivos que preparei para a montagem:

| Pasta / arquivo | O que tem |
|---|---|
| [`impressao/creality_print_k1max/`](impressao/creality_print_k1max/) | Projetos **prontos** do Creality Print 7 (K1 Max + CFS-C, Hyper PLA), já com as configurações e fatiados. É só abrir e mandar imprimir. |
| [`impressao/placas_3mf/`](impressao/placas_3mf/) | As 5 placas organizadas para a mesa de 300 × 300 mm, sem configuração de fatiador (servem para qualquer slicer). |
| [`impressao/stl/`](impressao/stl/) | Cada peça separada, com a quantidade no nome (`canela_x2.stl`). |
| [`impressao/opcional_patins/`](impressao/opcional_patins/) | Peças só da versão com patins. Não precisa para andar. |
| [`impressao/LEIA-ME.md`](impressao/LEIA-ME.md) | Guia de impressão: ordem, configurações de PLA e TPU, dicas. |
| [`docs/Manual de montagem Microduck PT.pdf`](docs/) | Manual de montagem traduzido para português, com as 20 figuras. |
| [`docs/manual_original_chines.pdf`](docs/) | Manual original em chinês (21 páginas). |
| [`COMPRAS.md`](COMPRAS.md) | Lista de peças compradas, com links e preços pagos. |
| [`scripts/`](scripts/) | Scripts Python que geraram as placas e o PDF do manual. |

![Prévia das placas](impressao/previa_placas.png)

## Ordem de impressão (PLA)

| Arquivo | Tempo | PLA |
|---|---|---|
| `PRONTO_0_teste_quadril.3mf` — teste de encaixe do servo | 28 min | 5 g |
| `PRONTO_placa3_pernas.3mf` | 4h54 | 89 g |
| `PRONTO_placa2_tronco.3mf` | 4h31 | 83 g |
| `PRONTO_placa1_cabeca.3mf` | 6h34 | 138 g |

Total: cerca de 16h30 e 315 g de PLA. O bico e a mandíbula macios (placa 5) são de **TPU 95A**,
cerca de 25 g. A placa 4 só é necessária para quem não usar o kit de peças de alumínio.

Perfil de processo usado no Creality Print: 0,20 mm Standard da K1 Max com 3 paredes, topo 5 / fundo 3,
20 % de preenchimento giroide, suporte em árvore automático e brim automático.

## Status

- [x] Peças compradas (ver [`COMPRAS.md`](COMPRAS.md))
- [x] Arquivos de impressão preparados para a K1 Max
- [x] Manual em português
- [ ] Impressão do teste de encaixe
- [ ] Impressão das placas de PLA
- [ ] Impressão do bico em TPU
- [ ] Montagem
- [ ] Software (Radxa ZERO 3W)

## Créditos e licença

> Esta é uma **réplica feita por terceiros**, não o projeto oficial. Não tem ligação com a
> Pollen Robotics nem é endossada por ela. O Microduck é um produto comercial da Pollen Robotics.

- **Modelos 3D originais:** Pollen Robotics, publicados em
  [`pollen-robotics/microduck_rl`](https://github.com/pollen-robotics/microduck_rl) sob CC BY-NC-SA.
- **Réplica para Feetech HD-1910, desenhos e manual original:** 机械行者Robo (fanhao375),
  em [`fanhao375/microduck-replica-cad`](https://github.com/fanhao375/microduck-replica-cad),
  sob CC BY-NC-SA 4.0. Vídeos de montagem: playlist "MicroDuck 从零安装教程" no Bilibili.
- **Este repositório** (placas reorganizadas para a K1 Max, projetos do Creality Print, tradução do
  manual e documentação) é um trabalho derivado e segue a mesma licença:
  **[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br)**
  — atribuição, uso não comercial e compartilhamento pela mesma licença. Ver [`LICENSE`](LICENSE).

# Microduck no Brasil 🦆🇧🇷

Guia para montar o **Microduck**, o pato bípede da Pollen Robotics, gastando pouco e comprando tudo daqui do Brasil.

O Microduck oficial custa US$ 399 e, por enquanto, só é vendido na América do Norte e na Europa. Este repositório segue
a **réplica aberta com servos Feetech HD-1910** e reúne o que um brasileiro precisa para montar:

- o que comprar, onde e quanto custou de verdade (com frete e imposto);
- os arquivos de impressão já ajustados para impressoras comuns por aqui;
- o manual de montagem traduzido para o português;
- onde dá para economizar.

> Esta é uma **réplica feita por terceiros**, não o projeto oficial. Não tem ligação com a Pollen Robotics
> nem é endossada por ela. Microduck é um produto comercial da Pollen Robotics.

## Quanto custa

Valores pagos em dezembro de 2026, no AliExpress, **já com frete e imposto**. Os preços mudam; veja os links e os
detalhes em [`COMPRAS.md`](COMPRAS.md).

| Parte | Custo aproximado |
|---|---|
| 15 servos Feetech HD-1910 (~R$ 120 cada) | R$ 1.790 |
| Radxa ZERO 3W + HAT + conector + IMU + hub | R$ 950 |
| Bateria, microSD, dissipador | R$ 205 |
| Parafusos, trava-rosca, filamento (PLA + TPU) | R$ 165 |
| **Total para o pato andar** | **≈ R$ 3.100** |
| Opcionais: câmera, alto-falante, sensor ToF, peças de alumínio, controle | + R$ 535 |

Os servos são mais da metade do custo. É neles que vale pesquisar preço com calma.

## Onde economizar

- **Peças de alumínio (≈ R$ 256):** são opcionais. A [`placa4`](impressao/placas_3mf/) imprime as mesmas peças em PLA,
  em poucos minutos.
- **Controle (≈ R$ 96):** um controle genérico estilo "Switch Pro" Bluetooth funciona e é o mais barato. Se você já tem
  Xbox ou DualSense, também servem. Dá ainda para controlar pelo PC, pela rede (veja o guia de pareamento do
  [software oficial](https://github.com/pollen-robotics/microduck/blob/main/docs/robot/pair-a-gamepad.md)).
- **Câmera, alto-falante e sensor ToF (≈ R$ 185 com cabos):** o pato anda sem eles. Dá para comprar depois.
- **AliExpress Choice:** itens Choice têm frete grátis quando o pedido passa de R$ 99. Junte itens pequenos
  (parafusos, cabos, filamento) no mesmo pedido.
- **Filamento:** o pato inteiro gasta cerca de 315 g de PLA e 25 g de TPU. Um rolo de 250 g de TPU sobra.

## Passo a passo

1. **Comprar as peças** — [`COMPRAS.md`](COMPRAS.md). Os servos e as placas levam de 2 a 3 semanas para chegar.
2. **Imprimir** — [`impressao/LEIA-ME.md`](impressao/LEIA-ME.md). Comece pela peça de teste do quadril para conferir o
   encaixe do servo, depois pernas, tronco e cabeça (≈ 16h30 de impressão).
3. **Montar** — **[manual ilustrado passo a passo](https://redrede.github.io/microduck/montagem/)** (renders 3D de cada passo, vista explodida, lista de peças e fotos reais). Versão em PDF: [`docs/Manual de montagem Microduck PT.pdf`](docs/). Os vídeos do autor da réplica (playlist
   "MicroDuck 从零安装教程", canal 机械行者Robo no Bilibili) mostram cada parafuso.
4. **Software** — em preparação.

## Arquivos

| Pasta / arquivo | O que tem |
|---|---|
| [`impressao/creality_print_k1max/`](impressao/creality_print_k1max/) | Projetos prontos do Creality Print 7 para **Creality K1 Max** (com CFS-C, Hyper PLA), já fatiados. |
| [`impressao/placas_3mf/`](impressao/placas_3mf/) | As 5 placas para mesa de 300 × 300 mm, sem configuração (qualquer fatiador). |
| [`impressao/stl/`](impressao/stl/) | Cada peça separada, com a quantidade no nome (`canela_x2.stl`). Use para impressoras com mesa menor. |
| [`impressao/opcional_patins/`](impressao/opcional_patins/) | Peças só da versão com patins. |
| [`impressao/cores_RED_REDE/`](impressao/cores_RED_REDE/) | Exemplo de personalização: placas separadas por cor e logo embutido no tronco. |
| [`docs/`](docs/) | Manual de montagem em português (com figuras) e o original em chinês. |
| [`COMPRAS.md`](COMPRAS.md) | Lista de materiais, links e preços pagos. |
| [`scripts/`](scripts/) | Scripts Python usados para montar as placas e o PDF. |

![Prévia das placas](impressao/previa_placas.png)

## Personalize o seu

Com o CFS (ou qualquer sistema multicor) dá para imprimir o pato com as suas cores e até com um logo.
O exemplo da [RED REDE](impressao/cores_RED_REDE/) usa uma "camiseta" vermelha com o nome escrito em branco
dos dois lados do tronco. As letras ficam embutidas na face que encosta na mesa, então saem lisas e
o CFS só troca de cor nas 3 primeiras camadas. Cada placa tem uma cor só, para não desperdiçar filamento.

![Microduck RED REDE](docs/imagens/microduck_RED_REDE.png)

Os scripts em [`scripts/visual/`](scripts/visual/) geram o mockup no modelo 3D, embutem outro texto ou logo
e montam as placas por cor.

## Andamento

- [x] Lista de materiais com preços reais
- [x] Arquivos de impressão para Creality K1 Max
- [x] Manual de montagem em português
- [x] Manual ilustrado no site (GitHub Pages)
- [x] Scripts para gravar ID e centralizar os servos ([`scripts/servos/`](scripts/servos/))
- [ ] Teste de encaixe impresso e conferido
- [ ] Primeira montagem completa
- [ ] Guia de software (Radxa ZERO 3W) em português
- [ ] Perfis para outras impressoras (Bambu Lab, Ender, Kobra…)

## Como ajudar

Montou o seu? Achou mais barato? Imprimiu em outra impressora? Contribuições são muito bem-vindas:

- **Preços e lojas:** abra uma *issue* ou um *pull request* em [`COMPRAS.md`](COMPRAS.md) com o link, o preço pago
  (com frete e imposto) e a data.
- **Perfis de impressão:** mande o projeto da sua impressora numa pasta nova em `impressao/` (por exemplo,
  `impressao/bambu_a1/`), com tempo e gasto de filamento.
- **Correções no manual e dúvidas de montagem:** abra uma *issue*.

## Créditos e licença

- **Modelos 3D originais:** Pollen Robotics, em
  [`pollen-robotics/microduck_rl`](https://github.com/pollen-robotics/microduck_rl), sob CC BY-NC-SA.
- **Réplica para Feetech HD-1910, desenhos e manual original:** 机械行者Robo (fanhao375), em
  [`fanhao375/microduck-replica-cad`](https://github.com/fanhao375/microduck-replica-cad), sob CC BY-NC-SA 4.0.
- **Este repositório** é um trabalho derivado e segue a mesma licença:
  **[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br)** — dê o crédito, não use para
  fins comerciais e compartilhe pela mesma licença. Ver [`LICENSE`](LICENSE).

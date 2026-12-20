# Versão RED REDE — placas por cor

Exemplo de personalização: o pato com uma "camiseta" vermelha com **RED REDE** escrito em branco
dos dois lados do tronco, bico vermelho e olhos e almofadas do bico em TPU amarelo.

![Microduck RED REDE](../../docs/imagens/microduck_RED_REDE.png)

Cada placa tem **uma cor só**, para o CFS não trocar de filamento a cada camada. A única
exceção é a placa vermelha: as letras RED REDE ficam embutidas (0,6 mm, 3 camadas) na face externa
dos cascos do tronco, que imprimem deitados com essa face na mesa. O CFS troca para o branco só
nessas primeiras camadas e as letras saem lisas, encostadas na mesa PEI.

| Arquivo | Filamento (slot do CFS) | Peças |
|---|---|---|
| `cor1_vermelho_camiseta_e_detalhes.3mf` | vermelho (4) + branco (2) nas letras | 2 cascos do tronco com RED REDE, casco inferior da cabeça, mandíbula (bico), 2 pés |
| `cor2_branco_cabeca_e_coxas.3mf` | branco (2) | topo da cabeça, face, 2 coxas |
| `cor3_cinza_pernas_e_pescoco.3mf` | cinza (1) | 2 canelas, 2 tornozelos, 2 quadris, pescoço |
| `cor4_preto_solas_e_internas.3mf` | preto (3) | 2 solas, suporte dos motores, suporte da bateria, trava da placa banana, 2 yaw2roll, yaw_roll_motion |
| `cor5_TPU_amarelo_bico_mandibula_e_olhos.3mf` | TPU 95A amarelo, direto na extrusora | bico macio, mandíbula macia, olhos |

Os números dos filamentos nos arquivos seguem os slots 1 a 4 do CFS (1 cinza, 2 branco, 3 preto,
4 vermelho). Se os seus rolos estiverem em outros slots, troque o filamento de cada peça no Creality Print.

Fatiado no Creality Print 7 (perfil 0,20 mm, 3 paredes, 20 % giroide, suporte em árvore):

| Placa | Tempo | Filamento |
|---|---|---|
| vermelha (com as letras) | 7h31 | 134 g (letras: < 1 g de branco, 3 trocas de cor) |
| branca | 3h02 | 70 g |
| cinza | 2h28 | 42 g |
| preta | 3h35 | 64 g |

Ao abrir a placa vermelha, confira na lista de objetos que cada casco do tronco tem a parte
"letras RED REDE" no filamento branco.

Para usar outro texto ou logo, veja `scripts/visual/` (`logo_vector.py` vetoriza a imagem do logo,
`inlay.py` embute as letras nos cascos e `color_plates.py` monta as placas por cor).

As placas 4 (peças finas, se não usar alumínio) e os patins não estão aqui; use as de `../placas_3mf/`.

![Placas por cor](previa_placas_cor.png)

## Lições da primeira montagem (dez/2026)

| Problema | Solução | Arquivo |
|---|---|---|
| Canelas deitadas saem cheias de marca de suporte dos dois lados | Imprimir **em pé**, na borda comprida, **sem suporte** e com brim de 5 mm | `reimp_canelas_em_pe_sem_suporte.3mf` |
| Letras RED REDE falhadas, com vermelho aparecendo dentro do branco | Letras com 1,0 mm (5 camadas), 1 contorno + miolo sólido, +5% de fluxo nas letras e **purga vermelho→branco em 700 mm³** (o padrão era 102) | `cor1b_vermelho_so_laterais_RED_REDE_v2.3mf` |
| Sem as peças de alumínio | As 7 peças em PLA preto, 100% de preenchimento e 4 paredes | `cor4b_preto_substitutos_aluminio_100pct.3mf` |
| Sola quebrou ao montar | Suporte só a partir da mesa, distância maior do suporte e brim; limpar a fenda antes de encaixar | — |
| TPU falhando na K1 Max | Carregar pelo suporte externo (não pelo CFS); 15 mm/s na primeira camada, acelerações 3000 (500 na 1ª camada), 2 mm³/s, 240 °C, mesa a 50 °C, retração 0 | `cor5_TPU_amarelo_bico_mandibula_e_olhos.3mf` |

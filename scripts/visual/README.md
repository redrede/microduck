# Scripts de visual e personalização

| Script | O que faz |
|---|---|
| `render.py` | Renderiza o modelo 3D oficial do Microduck ([`pollen-robotics/microduck_rl`](https://github.com/pollen-robotics/microduck_rl), MuJoCo) num esquema de cores, com um logo aplicado como adesivo. Usado nos mockups de `docs/imagens/`. |
| `logo_vector.py` | Vetoriza as letras brancas de uma imagem PNG do logo (polígonos shapely). |
| `inlay.py` | Embute as letras na face externa dos cascos do tronco (0,6 mm), alinhando os cascos da réplica ao modelo 3D para que o texto fique legível de fora. |
| `color_plates.py` | Agrupa as peças por cor, monta as placas e grava 3MF com o filamento definido por peça. |

Dependências: `pip install mujoco trimesh manifold3d rectpack shapely scikit-image pillow matplotlib`.
Os caminhos estão fixos no código; ajuste antes de rodar.

# Scripts

Scripts Python usados para preparar os arquivos deste repositório. Eles foram escritos para rodar
uma vez, numa máquina Linux, então alguns caminhos estão fixos no código (`/home/claude/work/...`).
Para rodar de novo, ajuste os caminhos no começo de cada script.

Dependências: `pip install trimesh rectpack numpy shapely rtree matplotlib pymupdf`

| Script | O que faz |
|---|---|
| `extract.py` | Lê o 3MF do projeto original (Bambu Studio) e extrai cada peça, com a transformação de cada componente e o nome do arquivo de origem. Salva `out/meshes.pkl`. |
| `plates.py` | Agrupa as peças por material e as distribui na mesa de 300 × 300 mm da K1 Max (rectpack, margem e espaçamento de 8 mm). Gera um 3MF por placa e um STL por peça (`nome_xQTD.stl`). Também deita a mandíbula de TPU na posição estável. |
| `preview.py` | Desenha `previa_placas.png`, com a vista de cima de cada placa. |
| `orient.py`, `poses.py` | Comparam as orientações de impressão: área da primeira camada, área em balanço e posições estáveis de cada peça. |
| `build_manual_pdf.py` | Monta o PDF do manual em português. Lê o texto da exportação do documento e recoloca as 20 figuras. Gera um HTML para o Chrome imprimir em A4. |

# doc-motion-studio

Template de cartela / abertura de documentário e lower-third em **HTML + SVG + `p5.brush`** com timeline determinística (`window.__SEEK(frame, fps, total)`) e exportação frame-a-frame transparente (`PNG -> ProRes 4444 .mov` com canal alfa `yuva444p10le` e `MP4`).

## Uso rápido

```bash
# Abertura transparente (ProRes 4444 com alfa para overlay em editor)
python tools/render_doc.py --mode opening --alpha --format prores --fps 30 --duration 3.0 --config scenes/abertura.json --out ./render_opening

# Lower-third transparente
python tools/render_doc.py --mode lower-third --alpha --format both --fps 30 --duration 2.5 --out ./render_lt

# Abertura cheia em papel creme (MP4 direto)
python tools/render_doc.py --mode opening --format mp4 --fps 30 --duration 3.0 --config scenes/abertura.json --out ./render_mp4
```

## Testes

```bash
python -m unittest discover -s tests -v
```

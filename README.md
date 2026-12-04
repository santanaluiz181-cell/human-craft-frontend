<p align="center">
  <img src="docs/assets/pencil-mascot.svg" alt="Mascote Lápis da skill human-craft-frontend" width="180" />
</p>

<h1 align="center">human-craft-frontend</h1>

<p align="center">
  Skill + fluxo guiado para agentes de código que substitui templates genéricos de IA por uma pasta real de referências organizada por estação, um <code>regras.md</code> podado por você e exportação de cartelas em vídeo com canal alfa (<code>doc-motion/</code> embutido).
</p>

---

## Por que existe (e o Modo Guia)

A IA repete sempre o mesmo site (hero centralizado, grid bento de 3 cards e gradiente roxo) porque ninguém entrega referências visuais reais nem regras curadas em disco antes de pedir o código.

Na **v2.1**, a `human-craft-frontend` também atua como **Concierge de Referências (Modo Guia)**: em vez de te mandar se virar sozinho, ela te conduz estação por estação com links diretos clicáveis (*"entra aqui e vê se gosta de alguma fonte..."*, *"escolhe a paleta..."*, *"manda um print de menu..."*) e organiza automaticamente tudo o que você jogar no chat dentro de `referencias/` + `regras.md`:

```text
meu-novo-site/
├── referencias/
│   ├── home/          # paginas inteiras e hero (awwwards, minimal.gallery, scrolltide)
│   ├── fontes/        # tipografia (fontshare, google fonts, uncut.wtf, fontpair)
│   ├── paleta/        # cores e texturas (realtimecolors, are.na, cosmos.so, savee)
│   ├── menu/          # cabecalhos e navbars (navbar.gallery)
│   ├── rodape/        # rodapes (footer.design)
│   ├── 404/           # paginas de erro criativas (404s.design)
│   └── componentes/   # botoes, cards e animacoes (21st.dev, shadcn, aceternity, anime.js)
└── regras.md          # extraido pelo agente dos prints e PODADO por voce antes do codigo
```

## As 7 Estações Clicáveis de Garimpo Guiado

| Estação | Pasta | Onde clicar e escolher |
|---|---|---|
| **1. Cara Geral / Home** | `referencias/home/` | [`awwwards.com`](https://www.awwwards.com) · [`minimal.gallery`](https://minimal.gallery) · [`scrolltide.co`](https://scrolltide.co) · [`godly.website`](https://godly.website) |
| **2. Fontes** | `referencias/fontes/` | [`fontshare.com`](https://www.fontshare.com) · [`fonts.google.com`](https://fonts.google.com) · [`uncut.wtf`](https://uncut.wtf) · [`fontpair.co`](https://www.fontpair.co) |
| **3. Paleta & Textura** | `referencias/paleta/` | [`realtimecolors.com`](https://www.realtimecolors.com) · [`are.na`](https://www.are.na) · [`cosmos.so`](https://www.cosmos.so) · [`savee.it`](https://savee.it) |
| **4. Menu** | `referencias/menu/` | [`navbar.gallery`](https://www.navbar.gallery) |
| **5. Rodapé** | `referencias/rodape/` | [`footer.design`](https://www.footer.design) |
| **6. Página 404** | `referencias/404/` | [`404s.design`](https://404s.design) |
| **7. Componentes & Motion** | `referencias/componentes/` | [`21st.dev`](https://21st.dev) (`Copy prompt`) · [`ui.shadcn.com`](https://ui.shadcn.com) · [`ui.aceternity.com`](https://ui.aceternity.com) · [`animejs.com`](https://animejs.com) |

*(Outras referências de UX e movimento: [`mobbin.com`](https://mobbin.com), [`refero.design`](https://refero.design), [`screenlane.com`](https://screenlane.com), [`tympanus.net/codrops`](https://tympanus.net/codrops), [`lottiefiles.com`](https://lottiefiles.com).)*

---

## O Fluxo em 5 Gates

1. **Gate 1 (Sentimento e Preparo da Pasta):** antes do primeiro `div`, o agente pergunta sentimento em 3 adjetivos, superfície/material, paleta máxima (2 neutros + 1 destaque) e personalidade tipográfica, enquanto abre `referencias/` via `python tools/init_site_flow.py ./meu-novo-site`.
2. **Gate 2 (Modo Guia + Poda do `regras.md`):** o agente te guia estação por estação com links clicáveis, salva automaticamente o que você manda no chat em `referencias/` e gera o `regras.md`. **Etapa humana obrigatória:** você lê o `regras.md`, apaga o que não for do seu gosto e salva.
3. **Gate 3 (Rascunho na Mão + Pedido Curto):** você manda foto de um esboço no papel ou aprova o mapa ASCII montado em cima do `regras.md`. Depois do "OK", a criação roda com um pedido curto.
4. **Gate 4 (Arte Orgânica, Primitivas & Exportação em Vídeo):**
   - **Trilha Orgânica & Vetorial:** aquarela procedural via `watercolor-obj` / `watercolor-obj-p5` (`p5.brush`) e animação vetorial ao vivo via `@lottiefiles/creator-mcp`.
   - **Trilha de Primitivas & Motion JS:** `21st.dev`, `shadcn/ui`, `Aceternity UI` e `Anime.js`, sempre reskinados para obedecer às cores, fontes e raios do `regras.md`.
   - **Trilha Documentário (`doc-motion/` embutido):** exporta cartelas de abertura e lower-thirds em HTML + SVG + `p5.brush` frame a frame com fundo transparente (`ProRes 4444 .mov` ou `.mp4`).
5. **Gate 5 (Auditoria por Pedaço + Anti-Slop):** checagem de contraste WCAG AA, foco no teclado, desktop `1440px` e mobile `375px` sem overflow, validação de `menu`, `rodape` e `404`, e corte imediato de gradientes genéricos, estatísticas inventadas e botões mortos.

## Os 2 Prompts Prontos

**1. Extrair as regras (depois leia e apague o que não curtiu):**
```text
Olha essas telas em referencias/ e escreve regras.md com cores, fontes, espaçamentos e raios.
```

**2. Criar o site (depois do `regras.md` podado e Gate 3 aprovado):**
```text
Lê regras.md, usa a pasta referencias/ e cria a página.
```

---

## Modo Vídeo / Documentário (`doc-motion/` embutido)

O `doc-motion/` já vem dentro deste repositório para transformar estéticas desenhadas em HTML + SVG + `p5.brush` em cartelas de abertura e lower-thirds com fundo transparente real (`yuva444p10le`/`yuva444p12le`):

```bash
# Abertura transparente em ProRes 4444 (.mov com canal alfa para editor)
python doc-motion/tools/render_doc.py --mode opening --alpha --format prores --fps 30 --duration 3.0 --config doc-motion/scenes/abertura.json --out ./render_out
```

Veja os detalhes em [`doc-motion/README.md`](doc-motion/README.md).

---

## Instalação e Extras

Instale a skill principal no seu ambiente:

```bash
npx skills add santanaluiz181-cell/human-craft-frontend
```

Inicialize as 7 estações `referencias/` + `regras.md` para qualquer projeto novo:

```bash
python tools/init_site_flow.py ./meu-novo-site
```

Para habilitar aquarela procedural (`p5.brush`) sem gastar tokens de IA:

```bash
npx skills@latest add morikyl/skills --skill watercolor-obj watercolor-obj-p5
```

Para habilitar criação e edição de Lottie JSON ao vivo, adicione no seu `mcp_config.json`:

```json
{
  "mcpServers": {
    "lottiefiles-creator": {
      "command": "npx",
      "args": ["-y", "@lottiefiles/creator-mcp@latest"]
    }
  }
}
```

## Estrutura do repositório e Ecossistema

- [`SKILL.md`](SKILL.md): definição dos 5 Gates + Modo Guia de referências + `doc-motion/`.
- [`DESIGN.md`](DESIGN.md): tokens e decisões de design do caderno de pesquisa.
- [`tools/init_site_flow.py`](tools/init_site_flow.py): gerador CLI das 7 estações em `referencias/` e do template `regras.md`.
- [`doc-motion/`](doc-motion/README.md): estúdio embutido de cartelas e lower-thirds HTML + SVG + `p5.brush` para ProRes 4444 / MP4.
- [`tests/test_site_flow.py`](tests/test_site_flow.py) e [`doc-motion/tests/test_render_doc.py`](doc-motion/tests/test_render_doc.py): suítes automatizadas.
- [`docs/`](docs/index.html): showcase interativo publicado no GitHub Pages.
- **Ecossistema no GitHub:** [`aesthetic-thief`](https://github.com/santanaluiz181-cell/aesthetic-thief) (extrator Playwright/CDP + Layer Mixer por camadas).

## Licença

MIT. Veja [`LICENSE`](LICENSE).

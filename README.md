<p align="center">
  <img src="docs/assets/pencil-mascot.svg" alt="Mascote Lápis da skill human-craft-frontend" width="180" />
</p>

<h1 align="center">human-craft-frontend</h1>

<p align="center">
  Skill + fluxo repetível para agentes de código que trava a geração prematura de UI e substitui templates genéricos de IA por uma pasta real de referências, um <code>regras.md</code> podado por você e 5 portões obrigatórios antes de entregar.
</p>

---

## Por que existe (o problema que resolve)

A IA repete sempre o mesmo site (hero centralizado, grid bento de 3 cards e gradiente roxo) porque ninguém entrega referências visuais reais nem regras curadas em disco antes de pedir o código.

A `human-craft-frontend` (v2.0) junta **direção autoral (5 Gates)** com um **ritual prático de pasta para todo site novo**:

```text
meu-novo-site/
├── referencias/
│   ├── home/          # 8 a 12 telas macro (awwwards.com, minimal.gallery, scrolltide.co)
│   ├── menu/          # barras de navegacao (navbar.gallery)
│   ├── rodape/        # rodapes reais (footer.design)
│   ├── 404/           # paginas de erro criativas (404s.design)
│   └── componentes/   # prompts de 21st.dev, ui.shadcn.com, ui.aceternity.com, animejs.com
└── regras.md          # extraido pelo agente dos prints e PODADO por voce antes do codigo
```

## O Fluxo em 5 Gates (para todo site novo)

1. **Gate 1 (Sentimento e Preparo da Pasta):** antes do primeiro `div`, o agente pergunta sentimento em 3 adjetivos, superfície/material, paleta máxima (2 neutros + 1 destaque) e personalidade tipográfica, enquanto você cria a pasta `referencias/` via `python tools/init_site_flow.py ./meu-novo-site`.
2. **Gate 2 (Caça por Pedaços + Poda do `regras.md`):** você junta de 8 a 12 prints divididos por anatomia (`home/`, `menu/`, `rodape/`, `404/`), o agente analisa e escreve o `regras.md` (cores hex, fontes, espaçamentos, raios e curvas). **Etapa humana obrigatória:** você lê o `regras.md`, apaga o que não for do seu gosto e salva.
3. **Gate 3 (Rascunho na Mão + Pedido Curto):** você manda foto de um esboço no papel ou aprova o mapa ASCII montado em cima do `regras.md`. Depois do "OK", a criação roda com um pedido curto porque toda a verdade já está na pasta.
4. **Gate 4 (Arte Orgânica + Componentes Adaptados):**
   - **Trilha Orgânica & Vetorial:** aquarela procedural via `watercolor-obj` / `watercolor-obj-p5` (`p5.brush`) e animação vetorial ao vivo via `@lottiefiles/creator-mcp`.
   - **Trilha de Primitivas & Motion JS:** `21st.dev` (com botão `Copy prompt`), `ui.shadcn.com`, `ui.aceternity.com` e `animejs.com`, sempre reskinados para obedecer às cores, fontes e raios do seu `regras.md`.
5. **Gate 5 (Auditoria por Pedaço + Anti-Slop):** checagem de contraste WCAG AA, foco no teclado, desktop `1440px` e mobile `375px` sem overflow, validação de `menu`, `rodape` e `404`, e corte imediato de gradientes genéricos, estatísticas inventadas e botões mortos.

---

## Onde garimpar referências

- **Páginas inteiras (`home/`):** [`awwwards.com`](https://www.awwwards.com), [`minimal.gallery`](https://minimal.gallery), [`scrolltide.co`](https://scrolltide.co) (já traz `Copy the prompt`), [`godly.website`](https://godly.website), [`siteinspire.com`](https://www.siteinspire.com), [`curated.design`](https://www.curated.design).
- **Os Pedaços (`menu/`, `rodape/`, `404/`):** [`navbar.gallery`](https://www.navbar.gallery), [`footer.design`](https://www.footer.design), [`404s.design`](https://404s.design).
- **Moodboards & Fluxos:** [`are.na`](https://www.are.na), [`cosmos.so`](https://www.cosmos.so), [`savee.it`](https://savee.it), [`mobbin.com`](https://mobbin.com), [`refero.design`](https://refero.design), [`screenlane.com`](https://screenlane.com).
- **Componentes prontos & Movimento (`componentes/`):** [`21st.dev`](https://21st.dev), [`ui.shadcn.com`](https://ui.shadcn.com), [`ui.aceternity.com`](https://ui.aceternity.com), [`animejs.com`](https://animejs.com), [`tympanus.net/codrops`](https://tympanus.net/codrops), [`lottiefiles.com`](https://lottiefiles.com).

## Os 2 Prompts Prontos

Depois de salvar seus prints em `referencias/`, use em ordem:

**1. Extrair as regras (depois leia e apague o que não curtiu):**
```text
Olha essas telas em referencias/ e escreve regras.md com cores, fontes, espaçamentos e raios.
```

**2. Criar o site (depois do `regras.md` podado e Gate 3 aprovado):**
```text
Lê regras.md, usa a pasta referencias/ e cria a página.
```

---

## Instalação e Uso

Instale a skill principal no seu ambiente:

```bash
npx skills add santanaluiz181-cell/human-craft-frontend
```

Inicialize a estrutura `referencias/` + `regras.md` para qualquer projeto novo:

```bash
python tools/init_site_flow.py ./meu-novo-site
```

### Extras de arte orgânica e animação vetorial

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

## Estrutura do repositório e Testes

- [`SKILL.md`](SKILL.md): definição dos 5 Gates + ritual de `referencias/` e `regras.md`.
- [`DESIGN.md`](DESIGN.md): tokens e decisões de design do caderno de pesquisa.
- [`tools/init_site_flow.py`](tools/init_site_flow.py): gerador CLI da pasta `referencias/` e do template `regras.md`.
- [`tests/test_site_flow.py`](tests/test_site_flow.py): suíte automatizada (`python -m unittest discover -s tests -v`).
- [`docs/`](docs/index.html): showcase interativo publicado no GitHub Pages.

## Licença

MIT. Veja [`LICENSE`](LICENSE).

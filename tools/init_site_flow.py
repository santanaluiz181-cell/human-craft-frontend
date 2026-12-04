"""Scaffold a guided 7-station referencias/ folder and regras.md for every new website."""

import argparse
import json
import os

SUBFOLDER_NOTES = {
    "home": (
        "Coloque aqui prints de paginas completas e secoes hero.\n"
        "Links clicaveis para garimpar:\n"
        "- https://www.awwwards.com\n"
        "- https://minimal.gallery\n"
        "- https://scrolltide.co (tem botao Copy the prompt)\n"
        "- https://godly.website\n"
    ),
    "fontes": (
        "Salve aqui nomes, pares ou prints das fontes escolhidas para titulo, corpo e codigo.\n"
        "Links clicaveis para escolher fontes:\n"
        "- https://www.fontshare.com\n"
        "- https://fonts.google.com\n"
        "- https://uncut.wtf\n"
        "- https://www.fontpair.co\n"
    ),
    "paleta": (
        "Salve aqui prints ou codigos hex da paleta (max 2 neutros + 1 destaque) e textura de fundo.\n"
        "Links clicaveis para testar cores e texturas:\n"
        "- https://www.realtimecolors.com\n"
        "- https://www.are.na\n"
        "- https://www.cosmos.so\n"
        "- https://savee.it\n"
    ),
    "menu": (
        "Coloque aqui prints de barras de navegacao e cabecalhos.\n"
        "Link clicavel:\n"
        "- https://www.navbar.gallery\n"
    ),
    "rodape": (
        "Coloque aqui prints de rodapes com boa hierarquia e tipografia.\n"
        "Link clicavel:\n"
        "- https://www.footer.design\n"
    ),
    "404": (
        "Coloque aqui prints de paginas de erro 404, estados vazios e fallback criativos.\n"
        "Link clicavel:\n"
        "- https://404s.design\n"
    ),
    "componentes": (
        "Salve aqui prompts ou trechos adaptados de botoes, cards e animacoes.\n"
        "Links clicaveis:\n"
        "- https://21st.dev (botao Copy prompt)\n"
        "- https://ui.shadcn.com\n"
        "- https://ui.aceternity.com\n"
        "- https://animejs.com\n"
    ),
}

REGRAS_TEMPLATE = """# regras.md (Direcao do Novo Site)

> Preenchido no Gate 1 e extraido das telas de `referencias/` no Gate 2 (Modo Guia).
> **REGRA DE OURO:** LEIA E APAGUE o que nao for do seu gosto antes do Gate 3. O que sobrar aqui vira lei na construcao.

---

## Gate 1: Sentimento e Material
- **Sentimento em 3 adjetivos:** [ex: editorial / direto / tatil]
- **Superficie e material:** [ex: papel creme, fosco onyx, grid brutalista]
- **Paleta (max 2 neutros + 1 destaque):**
  - Neutro 1 (fundo): `#______`
  - Neutro 2 (tinta / texto): `#______`
  - Destaque intencional: `#______`
- **Personalidade tipografica:**
  - Titulos (Display): `[ex: Instrument Serif / Newsreader]`
  - Corpo (Leitura): `[ex: IBM Plex Sans]`
  - Codigo / Notas: `[ex: IBM Plex Mono / Caveat]`

---

## Gate 2: Regras Extraidas da Pasta `referencias/`
- **Fontes (`referencias/fontes/`):** [fontshare.com / fonts.google.com / uncut.wtf / fontpair.co]
- **Paleta (`referencias/paleta/`):** [realtimecolors.com / are.na / cosmos.so]
- **Ritmo de espacamento:** [largura maxima, respiro entre secoes, margens]
- **Raios de borda (Border Radius):** [ex: 0px seco ou mistura controlada]
- **Curvas de animacao (Easing):** [ex: cubic-bezier(0.22, 1, 0.36, 1), sem bounce generico]
- **Home (`referencias/home/`):** [tensao visual, proporcao do hero (awwwards.com / minimal.gallery / scrolltide.co)]
- **Menu (`referencias/menu/`):** [estrutura da navbar (navbar.gallery), links reais, comportamento mobile]
- **Rodape (`referencias/rodape/`):** [colunas reais (footer.design), colofao, sem links mortos]
- **Pagina 404 (`referencias/404/`):** [tom e interacao da pagina de erro (404s.design)]
- **Componentes (`referencias/componentes/`):** [21st.dev / shadcn / Aceternity / Anime.js reskinados para estas cores]

---

## Prompts Prontos do Fluxo

1. **Para gerar estas regras a partir dos prints:**
```text
Olha essas telas em referencias/ e escreve regras.md com cores, fontes, espacamentos e raios.
```

2. **Depois que voce podar e salvar este arquivo (Gate 3 aprovado):**
```text
Le regras.md, usa a pasta referencias/ e cria a pagina.
```
"""


def init_site_flow(target_dir: str, force: bool = False) -> dict:
    """Create 7 guided referencias/ subfolders and regras.md in target_dir."""
    if not target_dir or not target_dir.strip():
        raise ValueError("target_dir cannot be empty")

    root = os.path.abspath(target_dir.strip())
    ref_root = os.path.join(root, "referencias")
    regras_path = os.path.join(root, "regras.md")

    if os.path.exists(regras_path) and not force:
        raise FileExistsError(
            f"regras.md already exists at {regras_path}. Pass force=True (--force) to overwrite."
        )

    os.makedirs(ref_root, exist_ok=True)
    folders = []
    for name, note in SUBFOLDER_NOTES.items():
        sub_dir = os.path.join(ref_root, name)
        os.makedirs(sub_dir, exist_ok=True)
        note_path = os.path.join(sub_dir, "README.txt")
        if not os.path.exists(note_path) or force:
            with open(note_path, "w", encoding="utf-8") as f:
                f.write(note)
        folders.append(sub_dir)

    with open(regras_path, "w", encoding="utf-8") as f:
        f.write(REGRAS_TEMPLATE)

    return {
        "target_dir": root,
        "folders": folders,
        "regras_path": regras_path,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Initialize the guided 7-station referencias/ folder and regras.md for a new website."
    )
    parser.add_argument("target_dir", help="Root directory of the new site project.")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing regras.md and folder README.txt files.",
    )
    args = parser.parse_args()
    result = init_site_flow(args.target_dir, force=args.force)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

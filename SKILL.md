---
name: human-craft-frontend
description: Forces human-first frontend craft with personality before coding. Enforces 5 mandatory gates (feeling + folder prep, guided reference concierge with clickable links & auto-filing into human-pruned regras.md, hand layout sketch + short build trigger, bespoke assets via p5.brush/LottieFiles MCP/reskinned 21st.dev/shadcn/Aceternity/Anime.js plus embedded doc-motion video export, intentional iteration & anti-slop audit). Use for any UI, new website, documentary art, landing page, or dashboard.
---

# Human-First Frontend Craft (v2.1)

NEVER write HTML, CSS, React, or Tailwind before completing Gates 1 to 3 with the user. AI repeats the same generic site when nobody feeds it organized visual references and human-pruned rules on disk. Defaulting straight to SaaS hero + 3-card bento grid + generic purple/blue gradients is forbidden.

## Mandatory 5-Gate + Guided Concierge Workflow

### Gate 1: Feeling, Opinion & Folder Prep (STOP AND ASK)
Before touching code, ask the user 4 sharp questions (max 5 lines):
1. Emotional feel in 3 adjectives (e.g., warm/rustic/honest, cold/surgical/editorial, raw/zine/street).
2. Surface & material (paper grain, matte onyx, newsprint, glass, brutalist grid).
3. Palette constraint: max 2 neutrals + 1 intentional accent color.
4. Typography personality (serif editorial, grotesk, mono technical).

Also initialize the repeatable `referencias/` workspace (`python tools/init_site_flow.py <target_dir>`) creating `referencias/{home,fontes,paleta,menu,rodape,404,componentes}` plus `regras.md`.

### Gate 2: Guided Reference Concierge + Auto-Filing + `regras.md` Pruning (STOP AND WAIT)
Instead of dumping a flat list of links and disappearing, guide the user station-by-station with direct clickable links ("Modo Guia"):
1. **Home / Cara Geral (`referencias/home/`):** "Entra em https://www.awwwards.com, https://minimal.gallery, https://scrolltide.co (tem `Copy the prompt`) ou https://godly.website e me joga 2 ou 3 prints do que te fez parar."
2. **Fontes (`referencias/fontes/`):** "Entra em https://www.fontshare.com, https://fonts.google.com, https://uncut.wtf ou https://www.fontpair.co e ve se curte alguma fonte pros titulos e pro texto."
3. **Paleta & Textura (`referencias/paleta/`):** "Entra em https://www.realtimecolors.com, https://www.are.na, https://www.cosmos.so ou https://savee.it e me manda 1 print da vibe de cor/superficie."
4. **Os Pedacos (`menu/`, `rodape/`, `404/`):** https://www.navbar.gallery (menu), https://www.footer.design (rodape), https://404s.design (erro 404).
5. **Componentes & Motion (`componentes/`):** https://21st.dev (`Copy prompt`), https://ui.shadcn.com, https://ui.aceternity.com, https://animejs.com, https://tympanus.net/codrops, https://lottiefiles.com.

- **Auto-Filing Rule:** Whenever the user drops screenshots, URLs, font names, hex codes, or copied prompts directly in chat, save/organize them into the matching `referencias/` subfolder and update `regras.md` automatically.
- **Mandatory Human Pruning Stop:** Once screenshots/notes land, draft `regras.md` (palette hex, font pairing, spacing rhythm, border radii, easing curves, piece notes). STOP and instruct the user: read `regras.md`, delete anything off-taste, and save before Gate 3.

### Gate 3: Hand Sketch / Structural Map + Short Build Trigger (STOP AND CONFIRM)
Ask for a rough hand sketch photo or propose a bespoke ASCII layout map tailored to Gate 1 + curated `regras.md`. Wait for user confirmation (`"OK"` / adjustments) before generating project files.

- **Short-Prompt Build Rule:** Once approved, build from a short order (`"Le regras.md, usa a pasta referencias/ e cria a pagina."`) so the implementation reads ground truth from disk instead of drifting on bloated prompts.

### Gate 4: Bespoke Assets, Adapted Primitives & Video Export
Combine bespoke art, adapted primitives, and documentary motion export:
1. **Track A (Organic & Vector Craft):**
   - Organic / Editorial / Paper art: invoke `watercolor-obj` or `watercolor-obj-p5` (`morikyl/skills`, built on `p5.brush`).
   - Interactive vector motion / animated UI icons / loaders: prefer `@lottiefiles/creator-mcp` (`npx -y @lottiefiles/creator-mcp@latest`) to generate/edit live Lottie JSON.
2. **Track B (Component Primitives & JS Motion):**
   - Ready-to-adapt UI primitives (`componentes/`): `21st.dev` (`Copy prompt`), `ui.shadcn.com`, `ui.aceternity.com`, plus `animejs.com` (`Anime.js`).
   - **Reskin Lock:** NEVER ship raw stock library styling; reskin every component so palette, typography, radii, and contrast strictly obey `regras.md`.
3. **Track C (Documentary & Video Art Export via embedded `doc-motion/`):**
   - For documentary openings, title cards, or lower-thirds built in HTML+SVG+`p5.brush`, render deterministically frame-by-frame to transparent ProRes 4444 `.mov` (`yuva444p10le`/`yuva444p12le`) or `.mp4` via `python doc-motion/tools/render_doc.py`.
4. Antigravity house builds: use Onyx (`#0B0D10`) + Google Sans only when explicitly requested.

### Gate 5: Intentional Iteration, Piece Check & Anti-Slop Audit
First draft is NEVER final. Run 2 explicit refinement checks after initial render:
1. **Font, motion & piece check:** verify WCAG AA contrast, non-linear easing, keyboard focus, desktop (`1440px`) + mobile (`375px`) zero overflow, and real craft across `menu`, `rodape`, and `404` / empty / error states.
2. **Anti-AI-slop audit:** kill generic gradients, uniform `rounded-xl` card grids, placeholder buzzwords, fake stats, emoji clutter, and unstyled library leftovers. Keep diffs minimal (YAGNI).

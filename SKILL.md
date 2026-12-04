---
name: human-craft-frontend
description: Forces human-first frontend craft with personality before coding. Enforces 5 mandatory gates (feeling + folder prep, real moodboard & piece hunting into human-pruned regras.md, hand layout sketch + short build trigger, bespoke assets via p5.brush/LottieFiles MCP and reskinned 21st.dev/shadcn/Aceternity/Anime.js primitives, intentional iteration & anti-slop audit). Use for any UI, new website, landing page, dashboard, or interactive web build.
---

# Human-First Frontend Craft (v2.0)

NEVER write HTML, CSS, React, or Tailwind before completing Gates 1 to 3 with the user. AI repeats the same generic site when nobody feeds it organized visual references and human-pruned rules on disk. Defaulting straight to SaaS hero + 3-card bento grid + generic purple/blue gradients is forbidden.

## Mandatory 5-Gate + New-Site Folder Workflow

### Gate 1: Feeling, Opinion & Folder Prep (STOP AND ASK)
Before touching code, ask the user 4 sharp questions (max 5 lines):
1. Emotional feel in 3 adjectives (e.g., warm/rustic/honest, cold/surgical/editorial, raw/zine/street).
2. Surface & material (paper grain, matte onyx, newsprint, glass, brutalist grid).
3. Palette constraint: max 2 neutrals + 1 intentional accent color.
4. Typography personality (serif editorial, grotesk, mono technical).

Also tell the user to initialize the repeatable `referencias/` workspace for the new site (`python tools/init_site_flow.py <target_dir>`) or create `referencias/{home,menu,rodape,404,componentes}` plus `regras.md` at project root.

### Gate 2: Reference Hunting by Piece + `regras.md` Human Pruning (STOP AND WAIT)
Tell the user to hunt ~8 to 12 concrete screenshots BEFORE prompting code and save them inside `referencias/` by anatomy piece:
1. Macro / Editorial / Award-Level (`home/`): `awwwards.com`, `minimal.gallery`, `scrolltide.co` (includes `Copy the prompt`), `godly.website`, `siteinspire.com`, `curated.design`
2. Page Pieces (`menu/`, `rodape/`, `404/`): `navbar.gallery` (menus), `footer.design` (footers), `404s.design` (error pages)
3. Clean Product UX & Moodboards: `mobbin.com`, `refero.design`, `screenlane.com`, `cosmos.so`, `are.na`, `savee.it`
4. Micro-interactions & Motion: `codepen.io`, `tympanus.net/codrops`, `lottiefiles.com`

Once screenshots, URLs, or reference notes land in `referencias/`:
- Inspect the screens and write `regras.md` (plus a `DESIGN_SPEC` summary) extracting exact palette hex, font pairing, spacing rhythm, border radii, easing curves, and piece-level notes (`home`, `menu`, `rodape`, `404`).
- **Mandatory Human Pruning Stop:** Explicitly instruct the user to read `regras.md`, delete or cross out anything that does not match their taste, and save before Gate 3. Never skip human pruning.

### Gate 3: Hand Sketch / Structural Map + Short Build Trigger (STOP AND CONFIRM)
Ask for a rough hand sketch photo or propose a bespoke ASCII layout map tailored to Gate 1 + curated `regras.md`. Wait for user confirmation (`"OK"` / adjustments) before generating project files.

- **Short-Prompt Build Rule:** Once approved, build from a short order (`"Lê regras.md, usa a pasta referencias/ e cria a página."`) so the implementation reads ground truth directly from disk instead of drifting on bloated prompts.

### Gate 4: Bespoke Assets, Adapted Components & Motion
Combine bespoke art with adapted primitives (never raw stock defaults):
1. **Track A (Organic & Vector Craft):**
   - Organic / Editorial / Paper art: invoke `watercolor-obj` or `watercolor-obj-p5` (`morikyl/skills`, built on `p5.brush`) when organic textures/paint fit the mood.
   - Interactive vector motion / animated UI icons / loaders / loops: prefer `@lottiefiles/creator-mcp` (`npx -y @lottiefiles/creator-mcp@latest`) to generate/edit live Lottie JSON rather than hand-coding fragile CSS keyframes or opening After Effects.
2. **Track B (Component Primitives & JS Motion):**
   - Ready-to-adapt UI primitives (`componentes/`): `21st.dev` (has `Copy prompt` to adapt straight into project theme), `ui.shadcn.com` (`shadcn/ui`), `ui.aceternity.com` (`Aceternity UI`).
   - Scripted JS motion: `animejs.com` (`Anime.js`).
   - **Reskin Lock:** NEVER ship raw stock library defaults. Restyle every copied component so its palette, typography, radii, borders, and contrast strictly obey `regras.md`.
3. Antigravity house builds: use Onyx (`#0B0D10`) + Google Sans only when user explicitly asks for Antigravity native aesthetic.

### Gate 5: Intentional Iteration, Piece Check & Anti-Slop Audit
First draft is NEVER final. Always run 2 explicit refinement checks after initial render:
1. **Font, motion & piece check:** verify WCAG AA contrast, non-linear easing, keyboard focus, desktop (`1440px`) + mobile (`375px`) zero overflow, and real craft across `menu`, `rodape`, and `404` / empty / error states.
2. **Anti-AI-slop audit:** kill generic gradients, uniform `rounded-xl` card grids, placeholder buzzwords, fake stats, emoji clutter, and unstyled library leftovers. Keep diffs minimal (YAGNI).

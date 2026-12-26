# Style Decision Matrix

Generated from `scripts/style_router.py --markdown` (keep both in sync: edit the script, then regenerate this table). Primary = the default choice; alternatives are listed with the tones they suit.

| Content type | What it covers | Primary | Alternatives (tone fit) |
| --- | --- | --- | --- |
| abstract-math | Equations, proofs, transformations, algorithms | `3blue1brown-style` | `manim-animation-engine` (serious calm); `whiteboard-sketch-style` (friendly playful) |
| process | How something works step by step (mechanism, pipeline) | `branch-education-cutaway-style` | `kurzgesagt-style` (playful friendly); `whiteboard-sketch-style` (friendly calm); `bytebytego-system-design-style` (serious technical) |
| software-system | Architectures, networks, data flow, cloud, agents | `bytebytego-system-design-style` | `neural-network-explainer-style` (technical); `whiteboard-sketch-style` (friendly) |
| ai-model | Neural networks, attention, embeddings, training | `neural-network-explainer-style` | `3blue1brown-style` (calm serious); `bytebytego-system-design-style` (technical) |
| biology-medicine | Cells, organs, drugs, disease mechanisms | `medical-3d-animation-style` | `kurzgesagt-style` (playful friendly); `whiteboard-sketch-style` (friendly calm) |
| scale | Sizes, distances, big numbers, money at scale | `scale-comparison-3d-style` | `kurzgesagt-style` (playful); `visual-capitalist-data-style` (serious) |
| space | Planets, stars, black holes, missions | `astrum-space-cinematic-style` | `scale-comparison-3d-style` (awe); `kurzgesagt-style` (playful) |
| data-trend | Numbers over time, rankings, comparisons, finance | `visual-capitalist-data-style` | `vox-style` (serious); `kinetic-typography-style` (punchy) |
| geography | Places, routes, borders, chokepoints, geopolitics | `johnny-harris-style` | `kings-and-generals-war-map-style` (serious); `vox-style` (serious) |
| history-war | Campaigns, territory changes over time | `kings-and-generals-war-map-style` | `oversimplified-style` (playful funny); `history-3d-reconstruction-style` (awe serious) |
| history-place | Ancient or historic places and daily life | `history-3d-reconstruction-style` | `ted-ed-paper-cutout-style` (calm friendly); `mythology-storybook-style` (warm) |
| investigation | Mysteries, crimes, scandals, evidence | `lemmino-noir-style` | `fern-style` (serious); `vox-style` (serious) |
| event-reconstruction | What happened where and when (spatial timeline) | `fern-style` | `history-3d-reconstruction-style` (awe); `ai-video-model-prompting` (cinematic) |
| editorial-argument | Policy, society, culture, an argued thesis | `vox-style` | `stickman-minimal-style` (funny calm); `visual-capitalist-data-style` (serious) |
| psychology-life | Habits, emotions, relationships, everyday choices | `stickman-minimal-style` | `silent-slice-of-life-style` (warm calm); `whiteboard-sketch-style` (friendly); `ted-ed-paper-cutout-style` (warm calm) |
| story-fable | Myths, fables, moral stories | `mythology-storybook-style` | `ted-ed-paper-cutout-style` (warm calm); `pixel-art-theater-style` (playful); `ai-video-model-styles` (cinematic playful) |
| comedy-meme | Jokes, memes, absurd scenarios | `stickman-meme-shorts-style` | `stickman-desktop-action-style` (funny); `oversimplified-style` (funny) |
| suspense-survival | Survival rules, urban legends, eerie stories | `stickman-survival-thriller-style` | `retro-crt-tv-style` (dark calm); `lemmino-noir-style` (dark) |
| curious-facts | Short trivia, animal behaviour, odd facts | `retro-crt-tv-style` | `kurzgesagt-style` (playful); `kinetic-typography-style` (punchy) |
| host-commentary | A recurring presenter's opinion or commentary | `stickman-talking-host-style` | `kinetic-typography-style` (punchy) |
| product-launch | Your product, app or repo announcement | `apple-keynote-product-style` | `kinetic-typography-style` (punchy) |
| machine-hardware | Engines, chips, devices, infrastructure | `branch-education-cutaway-style` | `bytebytego-system-design-style` (technical) |
| quote-hook | A single statement, list, quiz or countdown for Shorts | `kinetic-typography-style` | `stickman-meme-shorts-style` (funny) |
| terminal-demo | Software tutorial with real screen recording | `deterministic-canvas-engine` | `bytebytego-system-design-style` (technical); `kinetic-typography-style` (punchy) |

## Engines behind the styles

| Engine skill | Use when |
| --- | --- |
| `deterministic-canvas-engine` | Code-drawn 2D/3D scenes (Canvas2D, Three.js), compositing recordings, any style with a `templates/scene.html` |
| `manim-animation-engine` | Equation-heavy maths and algorithm animation |
| `ai-video-model-prompting` | Shots that need photoreal or painterly motion that code cannot reach; always labelled when depicting real events |
| `video-assembly-render` | Joining scenes, narration, music, captions; dual aspect |

## Second axis: medium constraints

| Constraint | Prefer | Avoid |
| --- | --- | --- |
| 9:16 Short, < 60 s | `kinetic-typography-style`, `stickman-meme-shorts-style`, flat 2D | Dense maps, small labels, slow 3D orbits |
| Zero image-generation budget | Any code-rendered style | `ai-video-model-styles` |
| Fast turnaround (< 24 h) | `whiteboard-sketch-style`, `vox-style`, `visual-capitalist-data-style` | Custom 3D builds |
| Kids / general audience | `kurzgesagt-style`, `ted-ed-paper-cutout-style`, `pixel-art-theater-style` | `lemmino-noir-style`, `stickman-survival-thriller-style` |
| Expert audience | `3blue1brown-style`, `bytebytego-system-design-style`, `branch-education-cutaway-style` | Over-simplified metaphors without the real diagram |

## Niche playbooks (use instead of this matrix when the subject fits)

| Subject | Playbook |
| --- | --- |
| Mathematics | `math-channel-playbook` |
| History, culture, mystery documentaries | `cinematic-documentary-playbook` |
| Current events | `global-news-playbook` |
| Space and astronomy | `space-astronomy-playbook` |
| Computer vision and visual AI | `computer-vision-education-playbook` |
| Claude Code tutorials | `claude-code-mastery-playbook` |

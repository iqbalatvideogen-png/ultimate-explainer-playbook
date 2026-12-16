# Ultimate Explainer Playbook

> General system to explain any subject by combining research, story, diagrams, simulation and cinematic visuals.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Niche playbooks). Version 1.2.0.

General method to explain any subject on video when no niche playbook fits: concept mapping, choosing and testing analogies, the ladder of abstraction, misconception hunting, a decision matrix that picks among all sibling style skills by content type and tone (with a runnable router script), and rules for mixed-style videos that keep one consistent visual identity. Also gives channel archetypes, series ideas and a method to find timely topics for general-knowledge explainer channels. Use when the user says "explain anything", "explainer video about X", "how should I visualise this", "which style should I use", "mix styles", "make this topic easy to understand", "general science/knowledge channel", or names a subject outside maths, space, news, documentary, computer vision or Claude Code. Composes sibling skills; it does not draw.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/ultimate-explainer-playbook.git ~/.claude/skills/ultimate-explainer-playbook
```

Project-only install: clone into `<your-project>/.claude/skills/ultimate-explainer-playbook` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `ultimate-explainer-playbook` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the ultimate-explainer-playbook skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  refrigerator-explainer.md
references/
  decision-matrix.md
scripts/
  style_router.py
templates/
  concept-map.md
  series-plan.md
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Original skill. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).

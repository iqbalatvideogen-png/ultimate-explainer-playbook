---
name: ultimate-explainer-playbook
description: "General method to explain any subject on video when no niche playbook fits: concept mapping, choosing and testing analogies, the ladder of abstraction, misconception hunting, a decision matrix that picks among all sibling style skills by content type and tone (with a runnable router script), and rules for mixed-style videos that keep one consistent visual identity. Also gives channel archetypes, series ideas and a method to find timely topics for general-knowledge explainer channels. Use when the user says \"explain anything\", \"explainer video about X\", \"how should I visualise this\", \"which style should I use\", \"mix styles\", \"make this topic easy to understand\", \"general science/knowledge channel\", or names a subject outside maths, space, news, documentary, computer vision or Claude Code. Composes sibling skills; it does not draw."
---

# Ultimate Explainer Playbook

A subject-agnostic method for turning any topic into a clear, visual, honest explainer. It maps the concept, finds the right analogies, moves the viewer up and down the ladder of abstraction, picks the right sibling style for each beat, and keeps a mixed-style video looking like one film.

## When to use

- The subject has no dedicated playbook (economics, chemistry, law, psychology, engineering, language, sport, cooking science...).
- Choosing styles for a topic, or combining several styles in one video.
- Running a general-knowledge channel that covers many subjects.

## When not to use

- Mathematics: `math-channel-playbook`. Space: `space-astronomy-playbook`. Current events: `global-news-playbook`. History/culture/mystery documentaries: `cinematic-documentary-playbook`. Computer vision: `computer-vision-education-playbook`. Claude Code: `claude-code-mastery-playbook`.
- You already know the style: go to that style skill.
- Whole-lifecycle orchestration of a project: `video-explainer` (it may call this playbook).

## Inputs

Ask once, batched:

1. Subject and the one question the viewer should be able to answer afterwards.
2. Audience (age, prior knowledge) and format (Short, 5-10 min, 15-25 min).
3. Tone preference (serious, calm, friendly, playful, funny, awe, dark, premium, technical).
4. Existing channel identity (palette, fonts, anchor style) if any.
5. Voice (own or ElevenLabs with direction) and aspect(s).

## Workflow

1. **Question.** Write the single viewer question and the "after" sentence ("After watching, you can explain why ___"). Gate: topic approved.
2. **Research.** `deep-topic-research` builds the ledger; `source-verification` checks it. Add the expert-level explanation in plain words before simplifying. Gate: research direction approved.
3. **Concept map.** Fill `templates/concept-map.md` (method below): nodes, links, prerequisites, misconceptions. Choose the spine: the minimum path from what viewers know to the answer.
4. **Analogies and ladder.** Choose 1 primary analogy and at most 2 local ones; plan ladder moves per beat. Test analogies (below). Gate: outline approved (with `story-architecture`).
5. **Script.** `retention-scriptwriting`. Gate: script approved.
6. **Voice sample.** `voiceover-direction`. Gate: voice sample approved.
7. **Route styles.** Tag each beat with a content type and run `scripts/style_router.py --beats beats.json --anchor <anchor>`; apply the mixed-style rules. Gate: style + 10-20 s sample approved.
8. **Shots and build.** `storyboard-shot-planning`, `camera-direction-cinematics`, routed style skills, engines. Gate: first full scene approved.
9. **Finish.** `sound-design-mix`, `video-assembly-render`, `video-quality-review`, `youtube-publishing-kit`.

## Method

### 1. Concept mapping

1. List 10-30 concepts the expert explanation uses. Write each on its own line.
2. Mark each as KNOWN (audience already has it), NEEDED (must teach), or DETAIL (cut unless asked).
3. Draw links: "A causes B", "A is a kind of B", "A is measured by B", "A needs B first".
4. Find the spine: the shortest chain of NEEDED concepts from KNOWN to the answer. Target 3-6 spine nodes for 8-12 min, 1-2 for a Short.
5. List misconceptions: what a smart beginner believes that is wrong. Each one becomes a beat ("You might think... but...").
6. Every spine node gets one visual opportunity: something that moves, changes size, splits, flows or collides.

### 2. Choosing analogies

An analogy maps a familiar source onto the target. Test each with four questions:

| Test | Pass condition |
| --- | --- |
| Familiar | The audience has direct experience of the source (not another abstraction) |
| Structural | The causal structure matches, not just the surface look |
| Bounded | You can say exactly where it breaks, and you will say it on screen |
| Visual | It can be drawn and animated in the chosen style |

Rules: one primary analogy carried through the video; switch analogy only at an act break; always show the "where it breaks" moment, then return to the real thing. Never let the analogy be the last image; end on the real system.

### 3. Ladder of abstraction

Rungs: (1) concrete instance (one specific case), (2) pattern across instances, (3) model or diagram, (4) formal rule or equation, (5) general principle. Plan beats to climb and descend:

- Start on rung 1 (a specific case) within 10 s.
- Climb one rung at a time; never jump from 1 to 4.
- After reaching a high rung, descend to a new concrete case to prove the rule works.
- In the shot list, write the rung number per beat; the line should zig-zag, not stay flat.

### 4. Choosing among styles

Use `references/decision-matrix.md` (generated from `scripts/style_router.py`). Summary:

| Content type | Default primary |
| --- | --- |
| Abstract maths, algorithms | `3blue1brown-style` |
| Mechanism / process | `branch-education-cutaway-style` (serious) or `kurzgesagt-style` (playful) |
| Software systems | `bytebytego-system-design-style` |
| AI models | `neural-network-explainer-style` |
| Biology and medicine | `medical-3d-animation-style` |
| Size, distance, big numbers | `scale-comparison-3d-style` |
| Data and trends | `visual-capitalist-data-style` |
| Geography and geopolitics | `johnny-harris-style` |
| Historical campaigns | `kings-and-generals-war-map-style` |
| Historic places | `history-3d-reconstruction-style` |
| Investigations | `lemmino-noir-style` |
| Argued editorial thesis | `vox-style` |
| Psychology and everyday life | `stickman-minimal-style` or `whiteboard-sketch-style` |
| Stories, myths, fables | `mythology-storybook-style` or `ted-ed-paper-cutout-style` |
| Comedy and memes | `stickman-meme-shorts-style` |
| Suspense | `stickman-survival-thriller-style` |
| Host commentary | `stickman-talking-host-style` |
| Shorts hooks, quizzes, lists | `kinetic-typography-style` |

### Openers, acts and pacing (any subject)

Every film follows docs/ART-DIRECTION.md: the idea is on screen within 3.5 s (never a title card or greeting first), 4-6 acts each with its own camera position and light, a one-sentence visual brief per beat ("The viewer sees [object] do [action] in [place], revealing [idea]"), one main phrase or number per beat, a focus change every 3.5-5 s (Shorts 1-2 s), and burned-in captions in their own band (16:9 y 860-988; 9:16 y 1500-1700).

| Idea type | Best opener | Example (hypothetical) |
| --- | --- | --- |
| Process, mechanism | Paradox or cold open | A fridge that makes heat to make cold: the warm coils at the back beside the frost inside |
| Comparison, change | Divergence | Two identical towns whose populations split after one road was built |
| Misconception | Myth redaction | "Glass is a slow liquid", struck through; the verified fact stamped above |
| Size, quantity | Scale shock | A grain of sand beside a sand dune, then beside every beach |
| Geography, systems | Chokepoint zoom | The whole internet map, then a dive to one cable landing station |

- Use the concept map (Method §1) to pick the 4-6 acts; each act gets one anchor visual structure from the ART-DIRECTION table "Turn abstract ideas into structures".

### 5. Mixed-style videos with one identity

1. **Anchor + guests.** One anchor style carries at least 60 % of runtime; at most 2 guest styles, each used for a content type the anchor cannot carry well.
2. **Identity kit** (write into `brief.md`): background base, 1 accent, 1 highlight, type pair (title + caption), stroke weight, corner radius, grain amount, transition family. Every style skill's palette is re-mapped to this kit. The kit names two light moods (for example daylight paper and night base) so acts can change light at the turn; do not run the whole film in one dark-with-neon mood.
   - Example kit: base `#111318`, paper `#F3EFE6`, accent `#FF6B4A`, highlight `#FFD166`, cool `#4CC9F0`; titles in a geometric sans at 72-96 px, captions 30-34 px; stroke 3 px; radius 10 px; grain 2 %.
3. **Bridges.** Enter a guest style through a motivated transition: zoom into an object that becomes the next world (match cut on shape or colour), a page turn, or a screen-within-screen. Never hard-cut between styles mid-sentence.
4. **Consistent captions.** Same caption style, position and timing rules across all styles.
5. **Recurring element.** One object or character appears in every style (re-drawn in each) to tie the film together.
6. **Sound continuity.** One music bed family; SFX palette matched across styles (`sound-design-mix`).

### 6. Channel positioning (general-knowledge channels)

| Archetype | Promise | Anchor style suggestion |
| --- | --- | --- |
| The Why Channel | "Everyday questions, answered properly" | `kurzgesagt-style` |
| The Deep Dive | "One complex system, 20 minutes, fully understood" | `branch-education-cutaway-style` or `bytebytego-system-design-style` |
| The Sketchbook | "Hand-drawn clarity for big ideas" | `whiteboard-sketch-style` |

Audience levels: G0 children/teens, G1 general adults, G2 enthusiasts, G3 professionals. Pillars: how things work, why the world is like this, the hidden systems of daily life, science of the body and mind, big numbers.

### 7. Series ideas (evergreen)

1. How a city gets its water from source to tap.
2. Why bread rises (yeast, gluten, gas).
3. How a credit card payment travels in two seconds.
4. How noise-cancelling headphones cancel sound.
5. Why planes fly (and the common wrong explanation).
6. How vaccines train the immune system.
7. How GPS knows where you are (and needs relativity).
8. Why the sky is blue and sunsets are red.
9. How an electric grid balances supply every second.
10. How recycling sorting plants separate materials.
11. Why some habits stick and others fail.
12. How a bill becomes law (pick one country).
13. How shipping containers changed trade.
14. How a refrigerator moves heat "uphill".

### 8. Finding timely topics

1. Search demand and seasonality with `topic-discovery` (rising questions, upcoming events, school calendars).
2. Hook evergreen explainers to news without becoming news ("Why did the power go out in X? How grids fail" with `global-news-playbook` rules for the news part).
3. Product launches, sports events, holidays: explain the science or system behind them.
4. Score: demand, saturation, originality of the visual idea, feasibility in the chosen style.

### 9. Accuracy rules

1. Expert-first: write the precise explanation before simplifying; every simplification listed in the ledger with what it leaves out.
2. Analogies are labelled as analogies; their limits shown.
3. Numbers sourced and dated; illustrations labelled when they could be mistaken for real footage.
4. When experts disagree, say so and show the main positions.

## Quality checklist

- [ ] Idea on screen within 3.5 s with one of the openers above; 4-6 acts with their own camera and light; every beat has a visual brief and passes the two-second no-text test; captions clear of focal objects.
- [ ] Viewer question and "after" sentence written and answered explicitly.
- [ ] Concept map exists; spine has 3-6 nodes (long) or 1-2 (Short).
- [ ] Each misconception is named and corrected on screen.
- [ ] Primary analogy passes all four tests; break point shown.
- [ ] Ladder of abstraction zig-zags; first concrete case within 10 s.
- [ ] Anchor style >= 60 % of runtime; <= 2 guest styles; identity kit applied to all.
- [ ] Style changes happen through bridges, never mid-sentence.
- [ ] Captions consistent across styles; text inside safe areas.
- [ ] Every claim has a ledger entry.

## Common mistakes

- Teaching every concept on the map instead of the spine.
- Three analogies in five minutes; viewers track the analogies, not the idea.
- Staying on rung 3 (diagrams) the whole time: no concrete case, no rule.
- Picking a different style per beat because each is "best"; the video feels like a sampler.
- Ending on a summary list instead of a final, concrete image.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| Topic too big | Cut to the spine; spin the rest into a series. |
| Analogy fails a test | Replace it or demote it to a 5 s aside with a stated limit. |
| Router suggests many styles | Re-run with `--anchor`; re-map minor beats to the anchor. |
| Mixed styles clash | Re-colour all to the identity kit; unify stroke and grain; add bridges. |
| Viewers still confused (comments) | Find the missing prerequisite node on the concept map; make a follow-up. |

## Works with

- Upstream: `video-explainer`, `channel-niche-strategy`, `topic-discovery`, `deep-topic-research`, `source-verification`, `story-architecture`.
- Writing and voice: `retention-scriptwriting`, `voiceover-direction`.
- Visual craft: `storyboard-shot-planning`, `camera-direction-cinematics`, `character-design-consistency`, `kinetic-typography-style`.
- All style skills listed in `references/decision-matrix.md`; engines `deterministic-canvas-engine`, `manim-animation-engine`, `ai-video-model-prompting`.
- Niche playbooks: `math-channel-playbook`, `cinematic-documentary-playbook`, `global-news-playbook`, `space-astronomy-playbook`, `computer-vision-education-playbook`, `claude-code-mastery-playbook`.
- Finish: `sound-design-mix`, `video-assembly-render`, `video-quality-review`, `youtube-publishing-kit`.
- Files: `scripts/style_router.py`, `references/decision-matrix.md`, `templates/concept-map.md`, `templates/series-plan.md`, `examples/refrigerator-explainer.md`.

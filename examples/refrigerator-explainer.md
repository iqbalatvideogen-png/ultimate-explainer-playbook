# Worked example: "How a fridge moves heat uphill" (Why Channel, G1)

## User request

> My channel explains everyday tech. Make an 8-minute video on how a refrigerator works. Playful but correct. My anchor style is the flat Kurzgesagt-like look.

## Concept map (abridged)

- KNOWN: hot/cold, evaporation cools skin (sweat), pumps, pressure in a bike tyre.
- NEEDED (spine): N1 heat flows hot -> cold on its own; N2 evaporating liquid absorbs heat; N3 boiling point depends on pressure; N4 a loop: evaporate inside at low pressure, condense outside at high pressure; N5 the compressor pays the energy cost.
- DETAIL (cut): refrigerant chemistry names, coefficient of performance maths (one number only).
- Misconceptions: "the fridge makes cold" (it moves heat); "opening the fridge cools the kitchen" (net heating).

## Analogy test

| Analogy | Familiar | Structural | Break point shown | Visual |
| --- | --- | --- | --- | --- |
| Heat as water, fridge as a pump lifting water uphill | yes | yes (flow + work) | heat is energy, not a fluid; nothing "leaks" the same way | yes |
| Sweat cooling skin -> evaporator | yes | yes | sweat is not in a sealed loop | yes |

Primary: water-pump analogy. Local: sweat.

## Beats, ladder rungs and routing

`storyboard/beats.json`:
```json
[{"id":"B01","type":"curious-facts","tone":"playful"},
 {"id":"B02","type":"process","tone":"playful"},
 {"id":"B03","type":"process","tone":"playful"},
 {"id":"B04","type":"machine-hardware","tone":"technical"},
 {"id":"B05","type":"data-trend"},
 {"id":"B06","type":"process","tone":"playful"}]
```

Router run: `python3 scripts/style_router.py --beats storyboard/beats.json --anchor kurzgesagt-style`.

| Beat | Time | Rung | Content | Style decision |
| --- | --- | --- | --- | --- |
| [B01] | 0:00-0:40 | 1 | Hand on a cold fridge back vs warm coils: "your fridge is a heater" | anchor (flat) |
| [B02] | 0:40-2:00 | 2-3 | Water-pump analogy; where it breaks | anchor |
| [B03] | 2:00-4:00 | 1-3 | Sweat -> evaporator; pressure changes boiling point (bike pump) | anchor |
| [B04] | 4:00-6:00 | 3 | Real compressor, condenser, expansion valve cutaway | guest: `branch-education-cutaway-style`, re-coloured to the identity kit; entered by zooming into the flat fridge's back panel |
| [B05] | 6:00-7:00 | 4 | One number: energy moved vs energy used (sourced, typical range) | guest: `visual-capitalist-data-style` chart in kit colours |
| [B06] | 7:00-8:00 | 1 | Back to the kitchen: open-door myth tested; end on the real fridge | anchor |

Anchor share: about 70 %. Two guests. Recurring element: a small ice-cube character in flat style that appears as a decal on the 3D cutaway.

## Gates

Topic -> research direction -> outline (with concept map) -> script -> voice sample -> 15 s sample of B04 bridge (flat to 3D) -> first full scene -> production.

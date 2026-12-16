# Concept Map: <topic>

Viewer question: 
After sentence: "After watching, you can explain why ___."
Audience level (G0-G3) and what they already know: 

## 1. Concepts
| ID | Concept | Status (KNOWN / NEEDED / DETAIL) | Expert definition (one line) | Plain-words version |
| --- | --- | --- | --- | --- |
| K1 | | KNOWN | | |
| N1 | | NEEDED | | |
| D1 | | DETAIL | | |

## 2. Links
| From | Relation (causes / is a kind of / measured by / needs first / opposes) | To |
| --- | --- | --- |

## 3. Spine (shortest path KNOWN -> answer)
K? -> N? -> N? -> N? -> answer

## 4. Misconceptions
| Belief | Why it feels right | Correction | Beat |
| --- | --- | --- | --- |

## 5. Analogies
| Analogy | Maps (source -> target) | Familiar? | Structural? | Break point (shown on screen) | Visual? | Use |
| --- | --- | --- | --- | --- | --- | --- |

## 6. Beats with ladder rung and content type
| Beat | Spine node | Rung (1 concrete - 5 principle) | Content type (for style_router.py) | Visual opportunity |
| --- | --- | --- | --- | --- |
| B01 | | 1 | | |

Export the last table to `storyboard/beats.json` as `[{"id":"B01","type":"process","tone":"playful"}]` and run:
`python3 scripts/style_router.py --beats storyboard/beats.json --anchor <anchor-style>`

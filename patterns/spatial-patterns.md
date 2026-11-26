# Spatial Pattern Library / Layout Grammar

Select and recombine patterns from content relationships—never force every pattern into one project or lock them into a fixed sequence. Patterns represent structural relationships, not component skins.

| Pattern | Spatial Logic | Best Suited For | Narrow-Screen Translation |
|---|---|---|---|
| **Atlas** | Irregular or topological node map linked to real sections, paired with an explicit list index | Long features, product suites, portfolios, exhibitions | Numbered vertical link list; simplify or hide decorative map |
| **Rift** | Two text regions separated by a narrow, angled, or contrasting seam expressing transition | Before/after states, process shifts, contrasting perspectives | Prose -> compact horizontal band/SVG -> prose in natural DOM order |
| **Resonance** | Two independent centers with distinct contours approaching or intersecting beside clear annotations | Partnerships, complementary or competing ideas, cross-domain links | Short summary first, then shared relation diagram; stack long notes |
| **Faultline** | Contrasting color/surface fields meeting along an angled or stepped boundary near key claims | Narrative turning points, value contrasts, paradigm shifts | Stack fields cleanly top-to-bottom without clipping any text |
| **Field Notes** | Small coordinate IDs and structured metadata anchoring an asymmetric layout and clean reading rail | Research reports, essays, case studies, curatorial notes | ID -> heading -> prose -> figure in clean semantic order |
| **Constellation** | Topic nodes arranged around a central concept with meaningful connecting edges plus a text index | Capability systems, taxonomies, values, research tracks | Hierarchical list with diagram kept as visual summary, not sole nav |
| **Transect** | Continuous linear path or stepped station markers threading sequential stages into one narrative | Industrial processes, timelines, user journeys, rollouts | Vertical ordered list; never shrink horizontal tracks until illegible |
| **Quiet Field** | Complex preceding geometry clears away into a single narrow column, hairlines, and generous breathing room | Conclusions, methodology limits, legal/safety notices | Keep single column; trim excessive empty vertical spacing |
| **Horizon** | Unclosed path extending toward a boundary or open coordinate paired with a real next step | Open conclusions, future roadmaps, contact or next chapter | Simplify path and keep primary action visible |

## Translating Patterns Across Domains

- **Industrial / Engineering Solution:** Raw material -> processing -> performance -> application using a Transect for process flow, Faultline to compare manufacturing tradeoffs, a crisp single-column spec block, and a predictable inquiry CTA. Keep client brand colors; never pass decorative curves off as lab test data.
- **Personal Portfolio:** Atlas index pointing to real projects, Rift framing constraints vs. breakthroughs, large legible project imagery, and direct contact links at Horizon. Light or mixed grounds work as well as dark grounds.
- **Software Product Page:** Clear hero value statement and primary action first; Resonance fields explaining user pain vs. mechanism; real product screenshots and metrics replacing generic abstract art. Keep in-app forms and workflows conventional.
- **Digital Magazine / Monograph:** Persistent chapter metadata alternating between long-form reading columns and atmospheric scene fields; pull-quotes anchored along column seams; optional map index without fragmenting long reading into slide decks.

## From Pattern to Implementation

1. Author clean semantic HTML in true reading order first, then shape desktop composition with CSS Grid/Flex so mobile naturally collapses into logical flow.
2. Apply CSS `clip-path` or diagonal shapes strictly to background/decorative layers—keep all essential text inside unclipped grid tracks.
3. Size SVGs via `viewBox` with `vector-effect="non-scaling-stroke"` when stroke consistency matters; never hardcode pixel positions for long paragraphs.
4. Keep primary navigation and CTAs consistent across sections rather than inventing new interaction idioms in every band.

V2: The same semantic patterns apply to Slides, Editorial PDFs, and Motion—re-compose natively for each medium's proportions and viewing time rather than copying web grids. When state changes over time, also read [Temporal Pattern Library](temporal-patterns.md).

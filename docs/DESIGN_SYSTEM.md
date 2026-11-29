# Design system

The publication takes its visual cues from an annotated atlas. Keep the masthead compact, give the graphic the largest area in the lead story, and place the reading action beside the evidence. Use square edges, fine rules, and a wide editorial grid. On a phone, place the full lead illustration before its explanation.

| Element | Treatment |
| --- | --- |
| Masthead | Original radial light mark in brass beside a serif wordmark |
| Headlines | Locally served Source Serif 4, regular weight with closely spaced display text |
| Navigation and data | Locally served IBM Plex Sans, with restrained uppercase for short metadata |
| Ink | Forest `#203D35` for headings, buttons, and the weekly strip |
| Paper | Warm ivory `#F7F4EB` and a lighter page ground `#FAF9F4` |
| Accent | Brass `#B69A60` for lines, darker ochre `#856B34` for small labels |
| Supporting palette | Charcoal `#252925`, sage `#93A89A`, white, and muted plate tints |

The source of truth is `website/src/styles/site.css`. `Wordmark.astro`, `SectionTitle.astro`, `Figure.astro`, and `PublicationCard.astro` keep navigation and editorial structure consistent. Original collection illustrations are thematic artwork. A geographical or historical claim needs a separately sourced graphic.

## Graphics and teaching

Design a vector master with readable labels, a clear reading order, and a source reference. Provide an image description in the publication and a text or table equivalent for quantitative relationships. Use size, shape, position, or labels alongside color. On narrow screens, keep the complete graphic available through the full-size link.

The example exports a 1920 × 1080 classroom slide, a 3200 × 1800 PNG, and a US Letter landscape PDF. Check the slide from the back of a classroom and print the PDF at actual size before release. Browser printing emphasizes the article, figure, reading guide, and questions. The downloadable PDF is the graphic handout.

Inspect keyboard focus, readable contrast, and mobile overflow at 320 CSS pixels. Keep metadata secondary to passage references and download controls. The local font notices ship with the public files.

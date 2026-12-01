# Design system and graphics

Two graphic design pieces. Each runs as static pages in the browser, with no server.

Live site: https://chunandika90.github.io/design-system-and-graphics/

| Piece | Demo | What it shows |
|---|---|---|
| [UI redesign and design system](01-ui-redesign-design-system/README.md) | [Start page](https://chunandika90.github.io/design-system-and-graphics/01-ui-redesign-design-system/) · [Live design system](https://chunandika90.github.io/design-system-and-graphics/01-ui-redesign-design-system/design-system/) · [Prototype](https://chunandika90.github.io/design-system-and-graphics/01-ui-redesign-design-system/prototype/studio-redesign.html) | Redesign of four screens of a media production web app (Create, Characters, Dialogues, Library), dark theme, desktop and phone. Tokens as CSS variables, working components, 9 screens, a one-page token sheet |
| [LinkedIn carousel template system](02-linkedin-carousel-system/README.md) | [Slide viewer](https://chunandika90.github.io/design-system-and-graphics/02-linkedin-carousel-system/) · [Carousel PDF](02-linkedin-carousel-system/examples/takeover-carousel.pdf) | One stylesheet, five layouts and two scripts that render HTML slides to 1200 × 1500 PNGs and a PDF. 10 slides from four posts |

## Run locally

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000/. The prototype loads React from unpkg and fonts from Google Fonts, so it needs internet. The other pages work offline (fonts fall back to system fonts).

## Notes

- Brand names, people, client accounts and logos in the redesign are replaced with sample data.
- Test status and screenshots: [links.md](links.md) and the `test-evidence/` folder in each piece.

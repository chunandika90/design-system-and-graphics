# LinkedIn carousel template system

A visual system for my LinkedIn posts: one stylesheet, five slide layouts and two scripts that turn HTML slides into PNG images and a carousel PDF. Every slide in `examples/` was made with it.

## Files

| Path | What it is |
|---|---|
| `index.html` | Slide viewer: pick a post, step through the slides with the arrows or ← → keys |
| `test-evidence/viewer.png` | Screenshot from the user test on 1 Dec 2026 |
| `examples/*.png` | 10 slides (1200 × 1500) from four posts. The agent-team post has a 4-slide version and a single-image version |
| `examples/takeover-carousel.pdf` | The three "takeover" slides merged into the PDF LinkedIn uses for carousels |
| `template/base.css` | The whole visual system in 63 lines |
| `template/layouts/*.html` | Five layouts: cover, cards, timeline, compare, rules + statement |
| `template/render.sh` | Renders every `slide-*.html` in a folder to PNG with headless Chrome |
| `template/to_pdf.py` | Merges `slide-N.png` into one `carousel.pdf`, one page per slide |

## Brief

Posts about my work as an IT and product manager needed images that:

- read on a phone in the feed, where the image is small and people scroll fast;
- look like one series, so a new post is recognisable before anyone reads the name;
- carry real numbers and sources without looking like a spreadsheet;
- take minutes to make, because text changes until the last minute.

## Design direction

Dark background, large type, no illustrations or stock photos. Orange marks the one phrase or number the reader should remember on each slide.

- Canvas 1200 × 1500 (4:5 portrait). Takes more screen height on a phone than a square or landscape image.
- Fixed frame: 68 / 72 / 52 px padding. A kicker line on top (topic in orange caps), the headline, the body, and a footer row with the role or source on the left and the slide number on the right.
- One accent word per headline: `h1 span` turns orange. It is used once per slide, on the claim or the number.
- Slides with numbers cite the source in the footer (for example the pay data and exchange rate on the cost slide).

## Palette

| Role | Value |
|---|---|
| Background | `#0d0f14` |
| Card / pill surface | `#151925`, border `#2a3142` |
| Text | `#e9ecf2` headline, `#cdd3de` list, `#b8c0cc` body, `#9aa3b2` sub, `#6c7586` footer |
| Accent | `#ff7a3d`, lighter `#ff9d6b` for small labels on dark |

## Typography

System sans (`-apple-system`, Helvetica Neue, Arial), so slides render the same with no font files. Weight 800 for headlines with −0.02em tracking. Scale on the 1200 px canvas: cover headline 96, slide headline 72, section title 52, card title 34, body 22 to 24, kicker 22 caps with +0.08em tracking, footer 14. Nothing that must be read is under 19 px, so text stays readable when the feed scales the image down.

## Layouts and components

| Layout | Used for | Classes |
|---|---|---|
| Cover | Slide 1: headline, one-paragraph setup, 3 to 4 number pills | `.big`, `.pills` |
| Cards | Six numbered points in two columns | `.ben`, `.card` |
| Timeline | Career or project history, the current item filled | `.tl`, `.item`, `.item.now` |
| Compare | Two columns (news vs practice, before vs after), the winning side outlined in orange, closing line | `.cmp`, `.col`, `.col.hi`, `.quote` |
| Rules + statement | Four rule boxes and one large closing sentence | `.rules`, `.rule`, `.mid .quote` |

Extra pieces: `.stats` (row of three numbers), `.pct` (one huge number with a label).

## Decisions and why

| Decision | Why |
|---|---|
| HTML and CSS instead of a design tool | Text and numbers change until posting. Editing a line and re-rendering takes seconds, and the same file is easy to keep in version control |
| One shared stylesheet | The first carousel (`agent-team-carousel-*`) was styled inline. Pulling the styles into `base.css` keeps every later post in the same series without copying CSS |
| Dark background, single orange accent | Contrasts with the light-mode feed. One accent forces a choice of the one thing to remember |
| No images or icons | No image licences to track |
| Number pills on the cover | The proof sits on the first slide, before anyone decides whether to swipe |
| Rendering with headless Chrome at a fixed window size | Repeatable output on a Mac with Chrome installed. No build step |

## How to use

```bash
mkdir -p post && cp template/layouts/cover.html post/slide-1.html
# set the stylesheet link in post/slide-1.html to ../template/base.css, then edit the text
template/render.sh post
python3 template/to_pdf.py post
```

Open each PNG after rendering and check that no text is cut off or touches the footer.

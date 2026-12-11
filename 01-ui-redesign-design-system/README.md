# UI redesign and design system: media production website

Redesign of the four most used screens of a media production website (an internal web app where a content team and its clients make AI images and short AI videos, keep them in a shared library and post them to social accounts). Dark theme, desktop and phone.

Brand names, people and client data were replaced with neutral sample data for this portfolio. The app is shown here as "Media Studio".

Colour note: the original handoff used an orange accent. For this portfolio version the accent was changed to neon green with blue as the second glow colour (decision of 1 Dec 2026). Layout, components, sizes and copy are the same as the handoff.

## Files

| File | What it is |
|---|---|
| `index.html` | Start page for this piece, links to everything below |
| `design-system/index.html` | Live design system: every token as a CSS variable, and working components (copy-on-click swatches, busy and two-click buttons, segmented controls, filter chips, a Create form whose dock recalculates the price, the refusal block, a render that goes late and recovers, sheet, post dialog with a check step, toast, Escape to close). No build step, no server |
| `tokens-sheet.png` | One-page design system sheet: colours, type, radius, components, states |
| `tokens-sheet.html` | Source of the sheet (open in a browser) |
| `screens/01…09-*.png` | Screens rendered from the clickable prototype, 1440 px desktop and 390 px phone |
| `prototype/studio-redesign.html` | The clickable prototype. Open the file in a browser (needs internet for fonts and React from unpkg). Sample data and simulated server calls only |
| `test-evidence/*.png` | Screenshots from the user test on 1 Dec 2026 (desktop 1440 px and phone 390 px) |

## Brief

The audit of the live screens found 15 problems. The main ones:

- The Generate button and the result were far apart. On a phone the page jumped to the top after Generate, so users saw no progress.
- Prices talked about AI model names and listed a price per second for every resolution instead of one total.
- One video render locked the whole page for up to 60 minutes, and a video still rendering after 60 minutes was labelled "Failed".
- Two languages mixed in the preset catalog and category chips, and image quality had different names on different screens.
- The library had 9 dropdown filters plus two rows of chips, while most users only need type, search and "not posted yet".
- Posting ticked every connected account by default and posted at once.

Users are the content team and its clients. Many are not technical and have never written an AI prompt. Desktop and phone matter equally.

Direction chosen: fix what exists, keep every current function, and keep the server as it is.

## Design direction

Near-black interface with a neon green accent for the next action and blue as the second colour. Other colour on screen comes from the photos and video frames.

- Price always visible. A dock at the bottom of the form shows a one-line summary ("1 video, 10 s at 720p, 9:16 · with Nadia · says ...") and one total price next to the Generate button. On a phone it is fixed to the bottom of the screen.
- Form in the order people fill it. Numbered sections: 1 Who and what is in it, 2 What is said, 3 Describe the scene, 4 Format. Each slot is one row with a dashed thumbnail, a one-line helper and its source buttons.
- Result next to the form. Desktop has two columns with the result column sticky. Generate never locks the page, and each press adds a run card.
- Plain words for every state. The video stage list says "Waiting in line" through "Finishing up". A slow render gets an amber "Still rendering at the provider" panel with Check again, never "Failed". A refused prompt shows the reason under the text box, marks the word and offers one button to remove it.
- Fewer controls. Segmented controls replace dropdowns for size, quality, resolution and length. The library keeps type, search and "Not posted yet" up front and folds the rest into More filters.

## Palette

| Role | Value |
|---|---|
| Background | `#07080C` with two soft glows (green top left, blue top right) |
| Panel / modal | `#101116` / `#0E0F14` |
| Glass card | white 3.5% to 1.2% gradient, 1 px border at 6.5% white |
| Text / secondary / label | `#E8F1F2` / `#A3AEB5` / `#8593A0` |
| Accent / accent text | `#1EF29A` / `#5CFFB8` |
| Primary button | gradient `#5CFFB8` to `#1FD1C9`, text `#03140C`, green glow |
| Good / warning / bad | `#38BDF8` / `#E9A23B` / `#FF5A5A`. Good is blue so it does not read as the accent |
| Quality badges | Draft `#94A3B8`, Standard `#8FB0FF`, High `#5CFFB8` |

## Typography

- Sora 600 for headings: 26 px page title, 20 px sheet title, 15 px section title.
- Inter for everything people read and click: body 13.5/1.5, inputs 14, buttons 13.
- JetBrains Mono 500 for machine-like facts: eyebrows (10.5 px, uppercase, tracked), tags, prices, transaction IDs.

## Components

Primary button (green-to-teal gradient, dark text), ghost button, accent ghost, segmented control, chip, tag, numbered section header, slot row, dock, right-side sheet (480 px), modal (480 to 540 px), lightbox, toast, stage list, late panel, refusal block. Radius scale 6 / 9 / 12 / 14 / 20 / 22. Touch targets are at least 44 px. Nothing scrolls sideways at 390 px.

## Decisions and why

| Decision | Why |
|---|---|
| Dark text on the green button | White on `#1EF29A` is 1.48:1. `#03140C` on the gradient is 9.9:1 to 12.8:1 |
| Label grey `#8593A0` (6.4:1 on the background) | Small labels need at least 4.5:1 |
| One total price, no per-second table, no model names below the top admin role | Users decide on the total for what they picked. Model names mean nothing to people who have never written a prompt |
| "Still rendering", never "Failed", for a late video | The video had not failed and nothing extra was charged. "Failed" told people something false |
| Refusal shown under the text box, word marked, one-click remove | A toast disappears before people read it. Marking the word tells them exactly what to change |
| Two-click delete ("Click again to delete" for 3 s) instead of a browser confirm box | Same protection without a modal, and one pattern on every screen |
| Posting starts with no account ticked and has a check step | Posting is public and cannot be undone |
| One language for UI labels (English), one name per quality level everywhere | Mixed labels made the same thing look like two different things |
| Character card shows a visible "Use in Create" button | The main reason to open a character is to use it. It should not hide behind a menu |

## Scope and fidelity

High fidelity for the dark theme: colours, type, spacing, radii and states are final. The light theme, some secondary sheets and per-screen loading and error states were left to be restyled with the same components. The prototype is a design reference. It is not the production code.

## Image and data notes

Photos in the screens and prototype are sample preview media from the app's preset catalog. Character names (Nadia, Sara, Maya), dialogue lines, accounts (`@samplebrand`) and the logo are made-up placeholders.

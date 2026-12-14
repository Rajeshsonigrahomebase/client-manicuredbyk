# Assets needed for "The Art of the Manicure"

The scroll animation is built and working. It currently shows labelled photo slots. Add the files below to
`assets/images/` and the section uses them automatically (ask Claude to rebuild the pages, or swap the
`.ph` placeholders for `<img>` tags by hand).

## Status
Eight real photos (consent confirmed by the owner) are now used in the hero, treatments, gallery and services. Still needed: the aligned bare/painted pair and brush above, a portrait of Khushboo, a studio photo, and a removal photo.

## Honesty rules
- Real photos of Khushboo's work are best. Use client hands only with written consent.
- If you use AI-generated imagery, treat it as brand/mood imagery only. Do not put it in the Gallery or describe
  it as her work. Add a small caption such as "Illustration of the process".

## Required files
| File | Spec |
|---|---|
| `art-natural.webp` | 4:5, 1200x1500, under 150 KB. Bare, natural nails, macro close-up. |
| `art-painted.webp` | Identical framing, hand position and lighting to the file above. Same nails, finished in a sheer nude or milky gel polish with a glossy finish. The shade swatches tint this layer, so keep the colour light and neutral. |
| `art-brush.png` | Transparent PNG, about 400x900, under 60 KB. A polish brush held at a shallow angle, tip pointing right. Realistic photo cut-out, soft contact shadow. |

Shoot or generate the first two from a tripod or a fixed seed so nails line up exactly. Any movement between
them will show as a jump when the paint wipes across.

## Optional extras (later)
- `art-gloss.png`: a transparent highlight streak shaped to the nail for a more realistic reflection.
- A polish bottle on a plain background (PNG with transparency) for a gentle scroll-driven rotation.
- `macro-detail.webp`: an extreme close-up of a finished nail for a slow zoom section.
- **Best-quality alternative:** a 6 to 8 second video of one real nail being painted, filmed from a fixed tripod
  and exported as MP4 with a keyframe on every frame (about 1 to 2 MB). Scrubbing it with scroll would look
  most realistic of all. Say so if you want this built.

## Generation prompts (if photography is not available)
Use the same prompt text, changing only the final sentence, and the same seed or reference image.

**Base (natural):**
> Macro photograph of a woman's hand, fingers gently curved, natural short oval nails, bare and clean, healthy
> cuticles. Soft diffused studio lighting from the upper left, warm neutral greige background (#DDD4C3), shallow
> depth of field, luxury beauty campaign style, realistic skin texture, no jewellery, no text, 4:5 portrait.

**Painted:** same prompt, ending with:
> The nails are finished in a sheer milky nude gel polish with a high-gloss mirror finish and a soft window
> reflection. Identical hand position, framing and lighting.

**Brush:**
> Isolated nail polish brush with a slim black handle and a flat, loaded bristle tip, photographed from the side
> on a plain background, studio lighting, realistic, sharp focus, no hand, no bottle, 2:1 landscape.
> (Remove the background to a transparent PNG afterwards.)

## Quality check before publishing
- The two stills must align when flicked between.
- Skin tones must look natural, and there must be no distorted fingers or extra nails.
- Review all images on a phone.
- Compress with free tools (for example Squoosh in the browser).

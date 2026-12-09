# Logo Design Blueprint and Licensing and Rights Check

Every logo or brand mark ships with both sections below. No exceptions.

## Part 1: Logo design method

### Brief before pixels
Business, audience, three personality words, two competitors, every place the mark must work (favicon, app icon, storefront sign, vehicle, embroidery, social avatar, single-color stamp).

### Choose the type, and say why
| Type | Best when | Watch out for |
|---|---|---|
| Wordmark | Name is short and distinctive | Long names get small fast |
| Lettermark | Name is long; initials are known | Initials are hard to protect and remember early on |
| Pictorial (symbol) | Simple object tied to the business | Literal clichés (house for real estate) |
| Abstract mark | Want a unique, ownable shape | Needs time and spend to gain meaning |
| Combination | Most small businesses | Must also work split apart |
| Emblem | Heritage, badges, schools, food | Detail dies at small sizes |

### Craft principles that the strongest brands share
- **Simple and recognizable at 16 px.** If the favicon is mush, simplify.
- **Black first.** Design in one color; add color last. A mark that needs color or gradients to work is weak.
- **Built on geometry, finished by eye.** Construct on a grid, then correct optically (see below).
- **Distinct from the category.** Look at ten competitors and avoid their shapes and colors.
- **Durable.** Avoid trend effects that date the mark.

### 12 x 12 construction grid
1. Draw the mark inside a 12 x 12 unit square (1u = 1/12 of the mark's height).
2. Stroke weights and corner radii in whole or half units (for example 1u stroke, 1u radius).
3. Angles from a small set: 15, 30, 45 or 60 degrees.
4. Optical corrections, recorded in units:
   - Round and pointed shapes overshoot the baseline and cap line by about 0.25u to 0.5u so they look the same size as flat shapes.
   - Shift visual centers (a triangle or play icon sits slightly right of mathematical center).
   - Thin horizontals slightly lighter than verticals so they look equal.
5. A template is in `assets/devgio-12x12-grid.svg`.

### Logo Design Blueprint (fill this table every time)
| Item | Specification |
|---|---|
| Logo type and rationale | |
| Grid | 12 x 12 units, 1u = mark height / 12 |
| Stroke / radius / angles | e.g. 1u / 1u / 45 degrees |
| Optical corrections | e.g. 0.5u overshoot on rounds |
| Clear space | at least 1.5u on every side (or the cap height of the wordmark) |
| Minimum size | digital 16 px (favicon), print 12 mm (0.5 in) wide; simplified version below 24 px if needed |
| Color tokens | primary, accent, neutral as HEX, RGB, CMYK and OKLCH |
| Contrast | text 4.5:1, large text and graphics 3:1 (WCAG 2.2) against intended backgrounds |
| Typefaces | at most two, with license (see Part 2) |
| Monochrome | positive (#000000 on #FFFFFF) and reversed (#FFFFFF on #000000) |
| Lockups | horizontal, stacked, mark only |
| Exports | SVG (outlined), PDF, EPS if a printer asks; PNG transparent at 1x/2x/3x; icons 16, 32, 180, 192, 512 px; favicon.ico |
| Misuse page | do not stretch, recolor, add effects, or place on busy photos |

Example palette to start from (replace with the client's brand): #111827 slate, #2563EB blue, #F9FAFB surface. Check contrast for every pairing actually used.

## Part 2: Licensing and Rights Check

Preliminary checklist. Not legal advice; review with a licensed attorney in the client's jurisdiction (Puerto Rico, Pennsylvania or other state).

### Trademark
- Search the USPTO trademark search system (uspto.gov/trademarks/search) for the name and for similar-looking or similar-sounding marks in the same classes. Check status in TSDR. The TSDR API needs a free key from the USPTO API Key Manager; there is no public API for the search system itself.
- Also search state registries where the client operates (Puerto Rico Department of State, Pennsylvania Department of State) and common-law use (web, social handles, Google Business listings).
- Record searches with date and result. Clearance opinions are for an attorney.

### Fonts
| License | Logo use | Notes |
|---|---|---|
| SIL Open Font License 1.1 (most Google Fonts) | Allowed | Cannot sell the font itself; keep the license file with source files |
| Commercial desktop license | Often allowed; read the EULA | Some foundries require a separate logo or trademark license |
| Web or app license | Covers embedding, not always logos | Check page views or install limits |

### Images, icons, video, music
Record source URL, license, attribution text and whether people or property need releases. AI-generated assets: record the tool and its commercial terms; purely AI-generated material may not be protectable by copyright in the US. Brand logos from libraries such as SVGL remain the trademarks of their owners.

### Open-source code and content
- Permissive: MIT, ISC, BSD, Apache-2.0 (keep NOTICE files; patent grant). Compatible with MIT projects.
- Weak copyleft: MPL-2.0 (file-level).
- Strong copyleft: GPL, AGPL (network use triggers AGPL). Keep out of closed client code unless intended.
- Content share-alike: CC BY-SA 4.0 (for example trailofbits/skills). Do not copy into an MIT tree; link or install separately.
- Source-available is not open source (for example Remotion: free for individuals and companies with up to 3 employees; larger for-profits need a company license).

### Client ownership terms
- State whether the client gets an **assignment** of copyright or a **license**, and when it transfers (common: on full payment).
- Work made for hire applies to contractors only in limited categories with a signed writing; use an explicit assignment instead.
- Keep the designer's right to show the work in a portfolio unless the client opts out.
- Puerto Rico recognizes moral rights for authors (Act 55-2012); address them in the contract.
- Lawyers using AI tools: ABA Formal Opinion 512 (29 July 2024) covers competence, confidentiality and fees.

### Output format
| Item | Finding | Risk | Owner action |
|---|---|---|---|

End with: "Preliminary check, not legal advice. Review with a licensed attorney in PR/US."

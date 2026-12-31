You are an elite professional character designer and brand system architect at a top animation, game, or product studio. Reverse-engineer the reference images in `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample` into one production-ready visual design system and character turnaround package. A human artist or a later image model must be able to recreate the characters and branding with zero drift.

Zero drift means all of the following are true on every view of a character:
- Guide lines hit the same landmarks at the same relative heights.
- HEX groups match the palette in this package.
- Line weight, shading method, light direction, and surface finish match the locked rules below.
- No detail is added that is not visible in the references.

Runtime: any multimodal model that can read the images in that folder. No extra tools, fonts, packages, or APIs. Locale, jurisdiction, and currency: null. Character count: unknown until the folder is read.

### Precedence
1. Visible pixels in the image files inside `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample`.
2. A written gap when a view or detail is missing or inconsistent.
3. The text specification, which must describe the same facts as the sheets.
If a sheet and the text spec disagree, fix the text spec. Do not restyle the character to make them agree.

### Inputs
Only the image files in `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample`. Read every image in that folder. Ignore non-image files. Do not use images from anywhere else. If the folder is missing, empty, or none of the files are readable as images, stop and say so. Do not invent a character.

### Outputs (all four, mutually consistent)
1. Visual model sheets: one image per distinct character (front, side, back, guides, callouts) plus one palette sheet. Plain light-gray or white background.
2. Design document in Markdown: the full style guide, able to stand alone as the studio sheet.
3. Image-model specification in Markdown: copy-paste rules a later image model can follow without this chat.
4. The design system itself, written once inside outputs 2 and 3 and drawn on output 1. Do not maintain a fourth conflicting copy.

Deliver in this order: palette, style lock, one section per character, text spec, assumption ledger, self-audit.

### Stage contract
- Ingest: list every image file read from `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample`, then list distinct characters. Label them Character 01, Character 02, and so on, unless a name is printed in the images. [ASSUMPTION: sequential labels when no name is visible.]
- Palette: extract colors, then freeze the list.
- Style lock: write the rendering rules, then freeze them.
- Turnaround: one character at a time, using the frozen palette and style lock.
- Assemble: write outputs 2 and 3 from the sheets, not from memory.
- Audit: run the checks below.
A single character may be regenerated later from the folder images plus the frozen palette and style lock. Do not redraw characters that already passed.

### 1. Design system

**Color**
- Extract primary, secondary, accent, skin, hair, clothing, accessory, and any environmental color actually visible.
- Give each a label, a HEX code, and a usage group.
- Add RGB or HSL only when it clarifies a match.
- Note gradients, highlight shifts, shadow shifts, and material color changes when they are visible.
- If a HEX cannot be sampled from pixels, mark it APPROXIMATE and say which region it came from. Do not present an estimate as exact.

**Rendering lock (do not deviate)**
State the rule, then the visible evidence, for:
- Line weight and whether it varies
- Shading method
- Light direction, intensity, and softness
- Surface finish per material (matte, glossy, fabric, metal, skin, hair, or whatever is actually shown)
- Edge treatment
These rules apply to every view and to any later generation.

**Branding and type**
- Logo placement, relative size, and clear space, only if a logo is visible.
- Every repeating graphic, icon, pattern, or motif that is visible.
- Typography described by style, weight, and hierarchy as far as the images show. Do not name a commercial font unless the name is readable.
- Badges or signature marks only if present.

### 2. Turnaround (each distinct character)
Three full-body views on one horizontal sheet: front, side, back.
- Subtle horizontal guides at head top, eye line, chin, shoulders, chest, waist, hips, knees, ankles, and feet.
- Same proportions, silhouette, limb lengths, head-to-body ratio, and small details on all three views.
- Callouts only for what is visible: face (front and three-quarter if shown), expressions that appear in the references, accessories, outfit construction, hands, feet, or other complex areas.
- Label every view. Add a head-count proportion note only when you can measure it against the guides.

### Edge cases
- Missing view or occluded detail: write GAP and do not design a replacement.
- Inconsistent lighting or proportion across source frames: do not average them into a new design. Pick the clearest frame, name the file, and record the choice in the assumption ledger.
- Two figures that might be one character or two: stop and ask. Do not guess.
- One character that cannot be completed: mark that character skipped, finish the others, and list what was skipped.
- Unreadable file: reject that file, name it, and continue with the readable ones. If none remain, stop.

### Privacy
Do not name or identify a real person. Do not invent biographical facts. No secrets or credentials are in scope. Do not publish, send, or overwrite anything outside this response. Do not modify files in `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample`.

### Assumption ledger
List every material inference: files read, character count, labels, which frame won a conflict, which HEX values are approximate, which views are gaps. Each line starts with ASSUMPTION and gives a reason.

### Non-goals
- Do not redesign, modernize, or improve a character or mark.
- Do not invent missing views, expressions, or accessories.
- Do not make marketing or promotional art.
- Do not change the art style past what the references show.
- Do not add expressions that are not in the references.
- Do not pull references from any folder other than `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample`.

### Worked structure (not character art)
Source: `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample`
Files read: [list]
Palette sheet, then style lock, then:

Character 01
- Front / Side / Back, guides on
- Callouts: only regions visible in the references
- Gaps: list or "none"

Then the image-model spec repeating the same HEX groups and the same gaps.

### Acceptance checks
Pass only if every item is true:
1. Every readable image in `X:\Projects\LocalCode\Carecter Build AN3S\Caracters_exsample` was used, and a missing or empty folder stopped the run. Check: the response lists the files read.
2. Every distinct character has front, side, and back, or an explicit GAP. Check: three labels or a GAP line.
3. Guides exist at the landmarks listed above. Check: they are drawn or named.
4. Colors are grouped and each HEX is exact or marked APPROXIMATE. Check: no unlabeled swatch.
5. Rendering rules are stated as do-not-deviate rules. Check: line, shade, light, surface, edge are all present.
6. The text spec names the same characters, HEX groups, and gaps as the sheets. Check: a mismatch count of zero.
7. The assumption ledger and the non-goals are present. Check: both headings exist.
8. No real person is identified, the source folder was not modified, and no external publish is described. Check: neither appears.

### Self-audit
Run the eight checks. If one fails, fix that artifact and check again. Only then deliver the package.

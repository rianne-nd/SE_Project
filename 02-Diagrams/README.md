> **Read a diagram without draw.io:** open [`MERMAID-DIAGRAMS.md`](MERMAID-DIAGRAMS.md). All twelve diagrams in one file, as Mermaid. Renders in Obsidian.

# 02-Diagrams

Working area for the diagram deliverables. Everything here is a visual model of the same system, so the models must agree with each other and with the Validation Board.

## What belongs here

| Type | Notes |
|---|---|
| Fishbone diagram | Final version is `Fishbone-Final.md`, with the branch crops |
| Context diagram | System boundary, external entities |
| Use case diagram | Actors and their goals at the system level. Six main functions under the November 16 model, led by Authenticate Access. Login is a subfunction, not a main function. The max-5 note in the weekly notes belongs to Activity Diagrams, and that justification is recorded |
| Activity diagrams | **One per main function** for the SRS, so six functions. The plan draws twelve canvases, because four functions have a customer side and a staff side, Manage Booking has a batch and advisory canvas, Manage Logs is a single canvas, and Authenticate Access is drawn as two per-actor canvases, R-5.1a and R-5.1b |
| ERD or class diagram | Entities and relationships. These live in `04-SDD` |
| Data flow diagram | If the SRS calls for one |

## The strict diagram order

The diagrams depend on one another, so the order is enforced.

1. Use case diagram, the foundation.
2. Detailed use case, finalized from the use case diagram.
3. Activity diagrams, started only after the detailed use case. Two deadlines.
4. Swimlane diagrams, which require the finished activity diagrams.

## Which SRS figures come from here

| Figure | What | State |
|---|---|---|
| R-1 | Fishbone diagram | Done. The image still needs the real business name removed |
| R-2 | Validation Board | Done in `../Validation-Board/`. Use the final left side and the rendered right side |
| R-3 | Main use case diagram | Generated as `drawio/R-3-UseCaseDiagram.drawio`, which is now stale, five functions with Customer and Admin. **The revised diagram is `Grp4_UseCase-[UPDATED] 2.0 Use-Case.drawio.png`**, three actors and six main functions. R-3 itself is not regenerated yet |
| R-5 | Activity diagrams, six functions and twelve canvases | **The Authenticate Access pair is drawn and approved, November 17, 2026.** R-5.1a Customer and R-5.1b Owner and Staff, drawn by the group. Booking customer side exists. The rest are blueprinted in `../03-SRS/R5-Steps-For-Aurora.md` and still to draw |

**One note on the blueprints.** `Blueprint-SRS-Diagrams.md` now holds the **use case diagram for Figure R-3**, the drawing convention, and the map of the ten activity canvases. For the activity flows themselves, use `../03-SRS/R5-Steps-For-Aurora.md`. It is the reviewed version, and it carries every pre and post condition, Mermaid source, and requirement trace.

## Rules

- **Every diagram gets a written transcription.** An image alone cannot be diffed, searched, or defended. Add a `.md` beside the image.
- **Keep the editable source.** A `.drawio` file next to the `.png`. The PNG is the export, not the source.
- **Anonymize.** The client is **Client A**. Never the real business name. The current fishbone still says the real name and must be fixed.
- **Trace every diagram back to a problem.** If a diagram element does not come from a Validation Board problem or a client statement, label it as inferred.

## Layout, November 18, 2026

The diagrams are split by document. Each side keeps the same three formats: Mermaid source with connector tables, editable `.drawio`, and the `.svg` and `.png` exports.

| Folder | What it holds |
|---|---|
| `SRS/` | **The SRS figure set.** The fishbone, Figure R-1, with both transcriptions and the branch crops, the use case transcription, and the three format folders |
| `SRS/mermaid/` | One renderable file per R-3 and R-5 canvas, each with a connector table, plus `mmd/` holding the raw `.mmd` |
| `SRS/svg/` | The R-3 and R-5 exports, the group-drawn use case and activity PNGs, and the Manage Login pair awaiting its retitle |
| `SRS/drawio/` | The editable R-3 and R-5 canvas sources, the submission format |
| `SRS/archive/` | The retired generated R-5.1 canvas |
| `SDD/` | **The SDD figure set**, moved here from `04-SDD` on November 18, 2026 |
| `SDD/mermaid/` | The D2.1 transcription with its Mermaid and connector tables |
| `SDD/svg/` | The four-page D2.1 exports, the approved per-actor detailed use case PNGs, and the SDD1 swimlane and SSD exports |
| `SDD/drawio/` | The D2.1 and SDD1 editable sources |
| `SDD/reference/` | Class reference samples for the detailed use case and swimlane styles |
| `SDD/archive/` | The superseded Admin-era SDD figures |
| `tools/` | The generators. They write into `SRS/` and `SDD/` |

The blueprints and the Mermaid index stay at the folder root: `Blueprint-SRS-Diagrams.md`, `Blueprint-SDD-Diagrams.md`, and `MERMAID-DIAGRAMS.md`. For the activity flows, use `../03-SRS/R5-Steps-For-Aurora.md`.

## Generated diagram files

| Folder | Contents |
|---|---|
| `SRS/drawio/` | Editable `.drawio` source for Figure R-3 and the ten generated R-5 canvases. Open in draw.io, adjust, then export a PNG |
| `SRS/svg/` | SVG and PNG exports of the same diagrams, beside the group-drawn use case and activity PNGs |
| `SDD/drawio/` | The four-page D2.1 and the three SDD1 figures, Swimlane Login Customer, Swimlane Login Staff and Owner, and the Login SSD |
| `SDD/svg/` | Their SVG and PNG exports, plus the approved per-actor detailed use case PNGs |
| `tools/` | The generators. `build_r5.py` reads the Mermaid in `03-SRS/R5-Steps-For-Aurora.md`, `build_r3.py` builds the use case diagram, `build_d21.py` builds the four-page detailed use case diagram, `build_diagrams.py` holds the drawing code |

**Regenerate everything.**

```powershell
python 02-Diagrams/tools/build_r5.py
python 02-Diagrams/tools/build_r3.py
python 02-Diagrams/tools/build_d21.py
```

**The PNG exports are not generated.** draw.io has no offline exporter available here, so open each `.drawio` and use File, Export as, PNG. Save the PNG beside the source.

**Why the diagrams are generated rather than hand drawn.** The flows live in one place, the Mermaid in the R-5 blueprint. Generating from it means the diagram and the specification cannot drift apart. If a flow changes, edit the Mermaid and rerun the generator.

## Colour scheme

Confirmed by the team on November 14, 2026. Set once in `tools/build_diagrams.py` as `THEME`.

| Element | Colour |
|---|---|
| Shape fill | `#FFFFC0`, pale yellow |
| Shape outline | `#FF0000`, red |
| Text | `#000000`, black |
| Connectors | `#FF0000`, red |
| Start and end states | black fill, red outline |
| Canvas background | white |

## Routing, and what was fixed

**Connectors are orthogonal**, matching the team's own drawio file. Three routing rules keep them readable.

| Case | Route |
|---|---|
| Target below the source | drop a short distance, run across on its own lane, drop into the target top |
| Target above the source, a loop back | leave the bottom, run out to a lane on the right margin, climb, enter the target **from its right side** |
| Target on the same row | drop below both, cross, come back up into the target bottom |
| Long drop straight down one column | step out to the side rather than run along the spine |

**Collision handling.** Each horizontal run takes the next free lane in its row gap. Each vertical leg shifts sideways if another vertical already occupies that column. Two loop-back arrows into the same target enter at different heights.

**Measured result.** Across 209 connectors in eleven diagrams, **4 remain where two connectors share a segment**, all forward arrows that happen to use one column. Node overlaps: zero. Every file parses as valid XML.

## Shapes

| Meaning | Shape |
|---|---|
| Start | small circle, black fill, red outline |
| End | double circle, black fill, red outline |
| Action | rounded rectangle, pale yellow fill, red outline, black text |
| **Decision, every yes or no branch** | **rhombus**, pale yellow fill, red outline |
| Fork or join, parallel work only | thick red bar |
| Use case, R-3 only | ellipse |
| Actor, R-3 only | stick figure |

**A decision must never be drawn as a rounded rectangle.** Every node whose label is a question is emitted as a rhombus. The generator decides this in `tools/mermaid_flow.py`, from the Mermaid brace shape and from the label text. After editing any Mermaid, check the rhombus count in the output.

## Where the Mermaid lives

| Folder | Contents |
|---|---|
| `mermaid/` | **One renderable file per diagram.** Open any of them in Obsidian and it draws. This is the fastest way to check a diagram against its source |
| `drawio/` | Editable `.drawio`, generated from the same source |
| `svg/` | Preview export of the same |

The Mermaid itself is authored in two places and nowhere else.

| Diagram | Authoritative Mermaid |
|---|---|
| The five redrawn canvases, R-5.1a, R-5.1b, R-5.3a, R-5.3b, and R-5.5a | Their own transcription files in `SRS/mermaid/`, hand-maintained since November 19, 2026 |
| The seven remaining R-5 canvases | `../03-SRS/R5-Steps-For-Aurora.md`, sections 5 to 9 |
| Figure R-3 | `Blueprint-SRS-Diagrams.md`, section 3, as a structural sketch only |

## Limits of the generator, stated plainly

**It parses a subset of Mermaid.** `flowchart TD`, the `[]`, `{}`, `()`, and `([ ])` node forms, `-->`, and `-->|label|`. Anything else, including `subgraph`, is ignored. That is why R-5 carries no lanes.

**November 19, 2026.** The redrawn canvases use Mermaid forms the generator does not parse, front-matter titles, dotted links, and labeled connector circles. Their transcription files in `SRS/mermaid/` are hand-maintained. Do not run `build_mermaid_index.py` until the generator is updated, because it would overwrite the transcriptions.

**The layout is automatic.** It reads top to bottom and spaces rows evenly. It is legible and it does not overlap, but it is not hand-tuned. Shapes can sit further apart than a person would place them.

**The diagrams are a starting point, not a mandate.** Open a `.drawio`, move anything that looks wrong, and export. The generator gets you a correct structure, not a finished composition. If a hand edit matters, keep it and do not regenerate that one file.

## Edge style, taken from the team's own file

The team's existing `Activitydiagram_Grp4 - 3ITE_Login.drawio` uses:

```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;
endArrow=open;fontSize=11;fontFamily=Helvetica
```

The generator now matches it exactly. Earlier output used `curved=1` and a filled arrowhead, which did not match and which also caused confusing loop-back paths.

**Loop-back arrows.** An arrow returning to an earlier step now leaves the source at the bottom, runs out to a lane on the right margin, climbs, and enters the **target from its right side**. Two arrows into the same target enter at different heights, so they do not stack.

**This matters for correctness, not just looks.** In an earlier build the recover-password loop appeared to leave "Click the login button", which is false. Only three arrows enter "Enter email address or username", and they are Start, "Recover the password? no", and "Save the password as a salted hash".

## Checking a diagram

Every file in `mermaid/` now carries a **connector table**, one row per arrow, with the guard label. That table is the definitive list of what the diagram is meant to contain.

To verify: open the table, open the drawing, count the arrows, and check each one.

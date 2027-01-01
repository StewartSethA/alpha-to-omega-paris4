---
license: cc-by-nc-4.0
pretty_name: "From Alpha to Omega: Letter Boxes for PHerc. Paris 4"
language:
- grc
tags:
- vesuvius-challenge
- herculaneum
- papyrus
- greek
- letter-localisation
- ocr
- computed-tomography
- 3d
task_categories:
- object-detection
- image-classification
size_categories:
- 1K<n<10K
configs:
- config_name: part1_paris4
  data_files: data/part1_paris4.parquet
- config_name: part2_other_papyri
  data_files: data/part2_other_papyri.parquet
---

# From Alpha to Omega: Letter Boxes for PHerc. Paris 4

Hand-drawn boxes around single Greek letters on public segments of **PHerc. Paris 4 (Scroll 1)**. Each box carries the letter where it could be read, quality and vetting flags, a box tightened to the ink, and, for most Scroll 1 boxes, a 3-D box in the Scroll 1 CT. Confident non-ink boxes (gaps between lines and gutters between columns) form a separate class. A second, separate part holds the same kind of boxes on three Paris fragments and PHerc. 172 (Scroll 5).

| Part | Specimen | Segments | Boxes | Letters read | Read, clean | Unread letters | Interline / gutter | With 3-D box |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 (`part1_paris4`) | PHerc. Paris 4 (Scroll 1) | 51 | 2,006 | 1,378 | 1,332 | 495 | 104 / 29 | 1,805 |
| 2 (`part2_other_papyri`) | Fragments 1-3 (PHerc. Paris 2 Fr 47, Fr 143; PHerc. Paris 1 Fr 34), PHerc. 172 (Scroll 5) | 8 | 201 | 112 | 112 | 88 | 0 / 1 | 0 |

Clean read letters in Part 1: Ι 197, Ο 189, Λ 141, Τ 104, Α 95, Ν 95, Π 91, Ρ 67, Ε 64, Υ 48, Κ 42, Η 38, Ω 33, Σ 31, Θ 27, Γ 24, Δ 12, Μ 10, Χ 8, Φ 6, Ψ 5, Β 3, Ζ 2, Ξ 0. Nine letters reach 50 clean examples. The collection's goal is all 24.

## Who made it, and what that means

The boxes and readings are by one annotator working with a labelling tool over renders and ink-prediction maps of each segment, between 17 October and 15 December 2026. **The annotator is not a professional papyrologist.** The readings are the annotator's own. They are not taken from a published edition and are not aligned to one line by line. Reading certainty was not recorded at drawing time. `reading_certainty` therefore says `unknown (not recorded)` for read letters and `unread-ambiguous` for letters marked present but not read. Use the readings as labels for training and evaluating letter-finding and letter-reading models, not as an edition of the text.

## Loading

```python
from datasets import load_dataset
p1 = load_dataset("parquet", data_files="data/part1_paris4.parquet", split="train")   # or load_dataset("<this dataset id>", "part1_paris4", split="train")
clean = p1.filter(lambda r: r["kind"] == "letter" and r["clean"] and not r["vetting_flags"])
print(len(clean), clean[0]["reading"], clean[0]["box_x"], clean[0]["box_y"], clean[0]["box_w"], clean[0]["box_h"], clean[0]["box_angle_deg"])
```

Without `datasets`: `pandas.read_parquet("data/part1_paris4.parquet")`.

COCO-style boxes (one COCO image per segment):
```python
import json
coco = json.load(open("part1_paris4/boxes.coco.json"))
cats = {c["id"]: c["name"] for c in coco["categories"]}
a = coco["annotations"][0]
print(cats[a["category_id"]], a["bbox"], a["rbox"])      # [x, y, w, h] axis-aligned; [cx, cy, w, h, angle_deg] as tightened
```

With HercuLabels' tools: `herculabel.query.letters` on `part1_paris4/letters.herculabels.parquet`.

**Coordinate frame.** Every 2-D box is in the public segment's canvas pixels: the full-resolution pixel grid of the segment's tifxyz mesh (its x/y/z grid divided by the mesh's `scale`), which is also the grid of the segment's published renders and human ink labels. x runs along columns, y along rows, origin top-left. The pixel pitch is `um_per_px` (7.91 µm for 46 Scroll 1 segments and the Scroll 5 segments, 9.5 µm for 5 Scroll 1 segments, 3.24 µm for the fragments; per segment in `segments.tsv` and on every record). The 3-D boxes are in the scan's voxel frame (x, y, z).

## Files

- `data/part1_paris4.parquet`, `data/part2_other_papyri.parquet`: one row per box (schema below).
- `part*/boxes.jsonl` and `boxes.csv`: the same records in nested form (jsonl keeps `box_orig`, `box_tight`, `box3d` and `vetting` as objects), plus `segments.tsv` with segment, specimen, pixel pitch, fold and counts.
- `part*/letters.herculabels.parquet`: the letter boxes in the HercuLabels letter schema. It passes `herculabel.letters.check` with 0 problems and loads with `herculabel.query.letters` (1,873 rows in Part 1, 200 in Part 2). Field choices:
  - `box_origin` = `published` (box and reading published together by their annotator);
  - `certainty` = `uncertain` with `certainty_raw` saying the certainty was not recorded;
  - `box_yx` = the axis-aligned bound of the tightened, possibly rotated box.
- `part*/nonink.herculabels.parquet`: interline and gutter boxes in the same schema plus a `category` column. They form a separate class, not letters.
- `part*/boxes.coco.json`: the same boxes in COCO form: one image per segment (`file_name` = segment id, `um_per_px` added), 24 letter categories plus `unread letter`, `interline gap`, `gutter`; `bbox` is the axis-aligned bound of the tightened box and `rbox` the rotated box; `clean` and `vetting_flags` are carried over.
- `stats.json`: every count quoted here.

No scan data is included. Boxes refer to the public segments by id, in each segment's canvas pixels.

## Schema (`data/*.parquet`)

| Column | Meaning |
|---|---|
| `id` | box number within its part |
| `segment`, `specimen`, `scroll_id` | public segment id; specimen name; short scroll id |
| `kind` | `letter` (read), `unread letter`, `interline gap`, `gutter` |
| `reading` | the letter read (Greek capital), null if unread or non-ink |
| `reading_certainty` | `unknown (not recorded)` for read letters, `unread-ambiguous` for unread, null for non-ink |
| `clean` | false for duplicates and boxes under 1.2 mm (see quality rules) |
| `quality_flags` | size, aspect, duplicate, overlap and line-fit flags from the label check (shown, not used to drop) |
| `vetting_flags` | `low_ink`, `ink_outside`, `review_reading`, `no_map`, `off_map` (see vetting) |
| `ink_fraction` | share of the box covered by the human ink label (null without a label) |
| `reader_top3` | the three letters a letter-reading network trained on human ink labels gives for the box |
| `tighten_status` | `tightened`, `already tight: unchanged`, `not tightened: no ink support`, `not a letter box: unchanged` |
| `boundary_basis` | `ink-supported (human ink label)`, `inferred (no or sparse human ink label under the box)`, `structural` |
| `extent_note` | for interline / gutter boxes: extent estimated, may be inexact due to flattening or segmentation |
| `box_x`, `box_y`, `box_w`, `box_h`, `box_angle_deg` | the tightened box: top-left of the unrotated box, size, and rotation about its centre (degrees), segment canvas pixels |
| `box_orig_*` | the box as drawn |
| `um_per_px`, `height_mm`, `width_mm` | pixel pitch and the tightened box's size |
| `fold` | segment-level fold for cross-validation (segments that share papyrus are never split) |
| `created_utc` | when the box was drawn |
| `box3d_*` | Scroll 1 only: oriented 3-D box in the CT (volume 20230205180739, 7.91 µm voxels): centre (x, y, z), in-plane axes u and v, sheet normal n, half extents in voxels |

## How the boxes were made, checked and tightened

- **Kept:** hand-drawn boxes by a named annotator, never withdrawn. Boxes adopted from automatic proposals, withdrawn boxes, and boxes whose author cannot be named were left out. So were word, line and column boxes.
- **Size rule:** long side 1.5 to 9 mm, short side at least 0.6 mm, aspect at most 2.5 (4 for Ι, Ρ, Φ, Ψ, Υ; 3 for unread letters). Of two letter boxes whose centres lie closer than 0.3 of the smaller side, only the earliest drawn is kept.
- **Quality flags** (rules fixed before looking at the results; `quality_flags`):
  - `too_small` (< 1.2 mm), `too_large` (> 6 mm), `aspect` (outside 0.5-4), `class_aspect_outlier`;
  - `duplicate`, `overlap` (IoU > 0.3);
  - `off_baseline`, `angle_vs_line`, `height_vs_line`, measured against a text line fitted through neighbouring boxes.
- **Tightening** (letter boxes only; interline and gutter boxes never change). In the box's own upright frame, using the human ink label inside the drawn box:
  - vertical bounds go to the ink's extent plus 0.1 mm, never below max(1.5 mm, 0.6 × the line's median box height);
  - an empty side margin wider than 0.3 mm is trimmed to 0.1 mm beyond the ink;
  - no ink pixel inside the drawn box is cut;
  - boxes with under 5 % ink, or without an ink label, are left as drawn.
- **Tightening results:** in Part 1, 1,498 letter boxes were tightened, 170 were already tight and 205 had no ink support. Median box height went from 4.21 to 3.70 mm (n = 1,668). In Part 2: 48 tightened, 3 already tight, 149 without support (the fragments have no ink label). Scroll 5 median height went from 3.83 to 3.38 mm (n = 51). The drawn box is kept in `box_orig_*`.
- **3-D boxes:** each Scroll 1 box is lifted into the CT through the segment's published per-pixel map, and checked against the published surface layers.

## Vetting (`vetting_flags`; flags mark boxes for review and never remove one)

| Check | Part 1 | Part 2 |
|---|---:|---:|
| `low_ink`: under 5 % of the box on the human ink label | 221 | 2 |
| `ink_outside`: more ink in an equal-area ring around the box than inside it | 165 | 2 |
| `review_reading`: the reading is not in a letter reader's top 3 | 236 of 1,290 checked | 2 of 41 |
| `no_map`: no human ink label for the segment, no check possible | 111 | 148 |

About the reading check:
- The reader was trained on the Part 1 training segments' boxes, so on those it reads in-sample. There it disagrees on 149 of 1,019 boxes (15 %).
- On the five held-out test segments it disagrees on 87 of 271 (32 %). Its own top-3 accuracy on held-out letters is 0.68, so many of those flags are the reader's errors, not the annotator's.

## Known weaknesses

- One annotator; readings not checked against an edition; reading certainty not recorded.
- Scroll 1 boxes were drawn loosely (about 20-40 % larger than the letters) before tightening. Boxes without ink support stay loose.
- 583 letters are marked present but unread, and 15 letters have fewer than 50 clean examples (Ξ none).
- Non-ink boxes exist only where the annotator drew them. An unboxed area is unknown, not non-ink.
- About 8 % of the checkable Scroll 1 letter boxes do not sit on labelled ink.
- Interline and gutter extents are estimates on flattened surfaces and may be inexact where the flattening or segmentation is.

## Relation to HercuLabels

HercuLabels has no Scroll 1, fragment or Scroll 5 letters, so every box here is on a specimen it does not cover. The `*.herculabels.parquet` files use its letter schema so both sets load with the same tools.

## Requirements of the Progress Prize

| requirement | where it is met |
|---|---|
| Address a specific challenge using Vesuvius Challenge scroll data | Letter-level ground truth for reading Herculaneum scrolls: 2,207 hand-drawn letter and non-ink boxes on 59 public Vesuvius Challenge segments, 1,490 of them read; Scroll 1 boxes also placed in the CT in 3-D. |
| Clear implementation path and a demonstration of its use | A letter finder and reader trained on these boxes improves with more of them: on 376 held-out boxes on five whole test segments (270 read letters), top-1 reading accuracy 0.29 with 25 % of the training boxes and 0.43 with all of them (top-3 0.47 to 0.62). |
| Significant advantages over existing solutions | It is the only public letter set on PHerc. Paris 4 (Scroll 1), the fragments and PHerc. 172 (Scroll 5): HercuLabels (release 2027.01.01.1, 3,055 letters) has no letters on any of these specimens. Each box carries a tightened outline, quality and vetting flags, and a cross-validation fold. |
| Comprehensive documentation | This card: provenance, schema, rules, vetting, known weaknesses. |
| Usage examples | "Loading": Hugging Face `datasets`, pandas, COCO JSON, and HercuLabels' own loader. |
| Accept standard community formats | Boxes are keyed to public segment ids in each segment's tifxyz / ink-label pixel grid (µm per pixel stated); 3-D boxes in the scan's voxel frame. |
| Consistent output formats | One record layout in four forms: parquet, jsonl / csv, COCO JSON, and the HercuLabels letter schema (passes `herculabel.letters.check` with 0 problems). |
| Designed for modular integration | Plain files with no code dependency; the HercuLabels-schema files load with the same tools as HercuLabels, so both sets can be used together. |

## Licence

Data: CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/). The boxes are read off the Vesuvius Challenge scans and segments, which are published under CC BY-NC 4.0 (https://scrollprize.org/data), and the Vesuvius Challenge asks for ML datasets to be released under CC BY-NC 4.0. Example code in this card: MIT.

## Citation

```bibtex
@misc{alpha_omega_letter_boxes_2027,
  title  = {From Alpha to Omega: Letter Boxes for PHerc. Paris 4},
  year   = {2027},
  note   = {Hand-drawn Greek letter boxes with readings, quality flags and 3-D positions on public Vesuvius Challenge segments},
  howpublished = {Hugging Face dataset}
}
```

Credit: the Vesuvius Challenge open data (scans, segments, per-pixel maps, human ink labels); EduceLab-Scrolls for Scroll 1 and Fragments 1-3 (Parsons, Parker, Chapman, Hayashida, Seales 2023); HercuLabels for the letter schema.

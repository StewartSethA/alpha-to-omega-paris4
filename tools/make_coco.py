"""COCO-style box files for the letter-box dataset: part*/boxes.coco.json from data/*.parquet.
One COCO image per segment (file_name = segment id; width/height null: boxes are in the segment's canvas pixels, the ink-label frame).
bbox = axis-aligned bound [x, y, w, h] of the tightened, possibly rotated box; the rotated box is kept in 'rbox' [cx, cy, w, h, angle_deg]."""
import json, math, sys, pandas as pd
L = sys.argv[1]
GREEK = "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ"
cats = [dict(id=i + 1, name=g, supercategory="letter") for i, g in enumerate(GREEK)]
extra = {"unread letter": 25, "interline gap": 26, "gutter": 27}
cats += [dict(id=v, name=k, supercategory="letter" if k == "unread letter" else "non-ink") for k, v in extra.items()]
cid = {c["name"]: c["id"] for c in cats}
for part in ("part1_paris4", "part2_other_papyri"):
    df = pd.read_parquet(f"{L}/data/{part}.parquet")
    segs = sorted(df.segment.unique()); sid = {s: i + 1 for i, s in enumerate(segs)}
    um = df.groupby("segment").um_per_px.first().to_dict()
    images = [dict(id=sid[s], file_name=str(s), width=None, height=None, um_per_px=float(um[s])) for s in segs]
    anns = []
    for r in df.itertuples():
        name = r.reading if r.kind == "letter" else r.kind
        if name not in cid: raise ValueError(f"unknown category {name!r} (box {r.id})")
        cx, cy = r.box_x + r.box_w / 2, r.box_y + r.box_h / 2; a = math.radians(r.box_angle_deg or 0.0)
        hw = abs(r.box_w / 2 * math.cos(a)) + abs(r.box_h / 2 * math.sin(a)); hh = abs(r.box_w / 2 * math.sin(a)) + abs(r.box_h / 2 * math.cos(a))
        anns.append(dict(id=int(r.id), image_id=sid[r.segment], category_id=cid[name], bbox=[cx - hw, cy - hh, 2 * hw, 2 * hh],
                         area=float(r.box_w * r.box_h), iscrowd=0, rbox=[cx, cy, float(r.box_w), float(r.box_h), float(r.box_angle_deg or 0.0)],
                         clean=bool(r.clean), vetting_flags=list(r.vetting_flags) if r.vetting_flags is not None else []))
    out = dict(info=dict(description=f"From Alpha to Omega: Letter Boxes for PHerc. Paris 4, {part}", coordinate_frame="segment canvas pixels (the public segment's flattened ink-label grid); um_per_px per image"),
               licenses=[dict(id=1, name="CC BY-NC 4.0", url="https://creativecommons.org/licenses/by-nc/4.0/")], images=images, annotations=anns, categories=cats)
    json.dump(out, open(f"{L}/{part}/boxes.coco.json", "w"), ensure_ascii=False)
    print(part, len(images), "images", len(anns), "annotations")

"""Checks a .drawio / mxGraphModel file against the pitch-diagram limits.

Usage: python check_diagram.py <file> [--max-boxes 10] [--max-arrows 8]
Prints OK or the list of problems; exit code 1 on problems.
"""
import argparse, sys
import xml.etree.ElementTree as ET


def check(path, max_boxes=10, max_arrows=8):
    cells = list(ET.parse(path).getroot().iter("mxCell"))
    ids = {c.get("id") for c in cells}
    style = lambda c: c.get("style") or ""
    # Boxes = real shapes; containers (swimlane/group) and free text (title, legend) don't count.
    boxes = [c for c in cells if c.get("vertex") == "1"
             and not any(k in style(c) for k in ("swimlane", "group;", "text;"))]
    arrows = [c for c in cells if c.get("edge") == "1"]
    texts = [c for c in cells if c.get("vertex") == "1" and "text;" in style(c)]
    problems = []
    if len(boxes) > max_boxes:
        problems.append(f"{len(boxes)} boxes > {max_boxes}: group or move detail to the backup picture")
    if len(arrows) > max_arrows:
        problems.append(f"{len(arrows)} arrows > {max_arrows}: point one arrow at a container instead of each child")
    for a in arrows:
        if a.get("source") not in ids or a.get("target") not in ids:
            problems.append(f"arrow {a.get('id')} has a missing source or target")
    if len(texts) < 2:
        problems.append("no title and legend: add a title text and a one-line colour legend")
    return problems


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("file")
    p.add_argument("--max-boxes", type=int, default=10)
    p.add_argument("--max-arrows", type=int, default=8)
    a = p.parse_args()
    problems = check(a.file, a.max_boxes, a.max_arrows)
    print("OK" if not problems else "\n".join(problems))
    sys.exit(1 if problems else 0)

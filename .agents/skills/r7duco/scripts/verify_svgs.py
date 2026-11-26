#!/usr/bin/env python3
"""Verify inline SVG geometry in r7duco HTML files (stdlib-only)."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

SVG_RE = re.compile(r"<svg\b[^>]*>.*?</svg>", re.DOTALL | re.IGNORECASE)
TRANSLATE_RE = re.compile(r"translate\(\s*([+-]?\d+(?:\.\d+)?)(?:[\s,]+([+-]?\d+(?:\.\d+)?))?\s*\)")
PATH_CMD_RE = re.compile(r"([MLHVQCTSAZmlhvqctsaz])([^MLHVQCTSAZmlhvqctsaz]*)")
NUM_RE = re.compile(r"[+-]?\d+(?:\.\d+)?")


@dataclass
class Box:
    x: float
    y: float
    w: float
    h: float
    label: str

    def overlaps(self, other: Box, pad: float = 1.0) -> bool:
        return (
            self.x + pad < other.x + other.w
            and self.x + self.w - pad > other.x
            and self.y + pad < other.y + other.h
            and self.y + self.h - pad > other.y
        )


def _num(val: str | None, default: float = 0.0) -> float:
    if not val:
        return default
    m = re.match(r"^\s*([+-]?\d+(?:\.\d+)?)", val)
    return float(m.group(1)) if m else default


def _tag(el: ET.Element) -> str:
    return el.tag.split("}")[-1].lower()


def _parse_translate(el: ET.Element) -> tuple[float, float]:
    tf = el.attrib.get("transform", "")
    m = TRANSLATE_RE.search(tf)
    if not m:
        return 0.0, 0.0
    return float(m.group(1)), float(m.group(2) or 0.0)


def _check_path_orthogonal(d: str, has_marker: bool) -> str | None:
    if not has_marker:
        return None
    cx, cy = 0.0, 0.0
    for cmd, raw_args in PATH_CMD_RE.findall(d):
        nums = [float(n) for n in NUM_RE.findall(raw_args)]
        if cmd == "M" and len(nums) >= 2:
            cx, cy = nums[0], nums[1]
        elif cmd == "H" and nums:
            cx = nums[-1]
        elif cmd == "V" and nums:
            cy = nums[-1]
        elif cmd == "L" and len(nums) >= 2:
            nx, ny = nums[-2], nums[-1]
            if abs(nx - cx) > 2 and abs(ny - cy) > 2:
                return f"Diagonal <path> L segment ({cx:.0f},{cy:.0f})->({nx:.0f},{ny:.0f}); use orthogonal elbow."
            cx, cy = nx, ny
        elif cmd == "Q" and len(nums) >= 4:
            cx, cy = nums[-2], nums[-1]
    return None


def check_svg(svg_text: str) -> list[str]:
    findings: list[str] = []
    cleaned = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#)\w+;", " ", svg_text)
    try:
        root = ET.fromstring(cleaned)
    except ET.ParseError as exc:
        return [f"XML parse error: {exc}"]

    if "min-width" in root.attrib.get("style", "").lower():
        findings.append("SVG uses inline min-width; use width: 100%; height: auto; to avoid horizontal overflow.")

    vb_raw = root.attrib.get("viewBox", "")
    parts = [float(p) for p in re.split(r"[\s,]+", vb_raw.strip()) if p]
    if len(parts) != 4:
        return ["Missing or invalid viewBox attribute (expected 4 numbers)."]
    vx, vy, vw, vh = parts

    nodes: list[Box] = []

    def walk(el: ET.Element, ox: float, oy: float, in_defs: bool = False) -> None:
        t = _tag(el)
        if t in ("defs", "title", "desc"):
            in_defs = True
        dx, dy = _parse_translate(el)
        cx, cy = ox + dx, oy + dy

        if not in_defs:
            if t == "rect":
                w = _num(el.attrib.get("width"))
                h = _num(el.attrib.get("height"))
                x = cx + _num(el.attrib.get("x"))
                y = cy + _num(el.attrib.get("y"))
                if x < vx - 1 or y < vy - 1 or x + w > vx + vw + 1 or y + h > vy + vh + 1:
                    findings.append(f"rect ({x:.0f},{y:.0f} {w:.0f}x{h:.0f}) clips outside viewBox ({vx:.0f},{vy:.0f},{vw:.0f},{vh:.0f}).")
                rx = _num(el.attrib.get("rx"))
                stroke = el.attrib.get("stroke", "none")
                if stroke != "none" and 48 <= w <= vw * 0.65 and 24 <= h <= vh * 0.45 and rx >= 4 and "dashed" not in el.attrib.get("stroke-dasharray", ""):
                    nodes.append(Box(x, y, w, h, f"rect({x:.0f},{y:.0f})"))
            elif t == "line":
                x1, y1 = cx + _num(el.attrib.get("x1")), cy + _num(el.attrib.get("y1"))
                x2, y2 = cx + _num(el.attrib.get("x2")), cy + _num(el.attrib.get("y2"))
                if abs(x1 - x2) > 2 and abs(y1 - y2) > 2:
                    if "marker-end" in el.attrib or "marker-start" in el.attrib:
                        findings.append(f"Diagonal connector line ({x1:.0f},{y1:.0f})->({x2:.0f},{y2:.0f}); use orthogonal elbow.")
            elif t == "path":
                err = _check_path_orthogonal(el.attrib.get("d", ""), "marker-end" in el.attrib or "marker-start" in el.attrib)
                if err:
                    findings.append(err)
            elif t == "text":
                tx = cx + _num(el.attrib.get("x"))
                ty = cy + _num(el.attrib.get("y"))
                txt = (el.text or "").strip()
                fs = _num(el.attrib.get("font-size"), 11.0)
                est_w = len(txt) * fs * 0.56
                anchor = el.attrib.get("text-anchor", "start")
                left_x = tx - est_w / 2 if anchor == "middle" else (tx - est_w if anchor == "end" else tx)
                right_x = left_x + est_w
                if left_x < vx - 2 or right_x > vx + vw + 2 or ty < vy - 2 or ty > vy + vh + 2:
                    findings.append(f"text '{txt[:24]}' at ({tx:.0f},{ty:.0f}) overflows viewBox.")

        for child in el:
            walk(child, cx, cy, in_defs)

    walk(root, 0.0, 0.0)

    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            if nodes[i].overlaps(nodes[j]):
                findings.append(f"Overlapping node boxes: {nodes[i].label} and {nodes[j].label}.")

    return findings


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: verify_svgs.py <html-file> [<html-file> ...]", file=sys.stderr)
        return 2

    total_findings = 0
    for arg in sys.argv[1:]:
        path = Path(arg)
        if not path.is_file():
            print(f"File not found: {path}", file=sys.stderr)
            return 2
        svgs = SVG_RE.findall(path.read_text(encoding="utf-8"))
        if not svgs:
            print(f"{path}: No <svg> blocks found.")
            continue
        for idx, svg in enumerate(svgs, 1):
            print(f"--- SVG #{idx} ---")
            issues = check_svg(svg)
            for issue in issues:
                print(f"  [FINDING] {issue}")
            total_findings += len(issues)
            print(f"Summary: 1 file(s) checked, {len(issues)} finding(s).")

    return 1 if total_findings else 0


if __name__ == "__main__":
    raise SystemExit(main())

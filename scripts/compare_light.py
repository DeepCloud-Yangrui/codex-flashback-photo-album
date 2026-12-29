"""Read-only comparisons of matched reference/sample stills. Requires Pillow."""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image, ImageOps


def midpoint(hist):
    """Median of an 8-bit histogram, averaging the middle pair for even counts."""
    count = sum(hist)
    first, last = (count - 1) // 2, count // 2
    cumulative, low = 0, None
    for code, freq in enumerate(hist):
        cumulative += freq
        if low is None and cumulative > first:
            low = code
        if cumulative > last:
            return (low + code) / 2
    raise ValueError("无有效像素")


def measure(path):
    with Image.open(path) as source:
        if getattr(source, "n_frames", 1) != 1:
            raise ValueError("仅接受单帧图像")
        if "A" in source.getbands() or "transparency" in source.info:
            if source.convert("RGBA").getchannel("A").getextrema()[0] < 255:
                raise ValueError("请用已经合成到最终背景的成片")
        gray = ImageOps.exif_transpose(source).convert("L")
    w, h = gray.size
    x, y = w // 5, h // 5
    middle = gray.crop((x, y, w-x, h-y)).histogram()
    full = gray.histogram()
    bright = sum(full[230:])
    inner = sum(middle[230:])
    return dict(file=path.name, width=w, height=h, median=midpoint(full),
                dark_pct=round(100 * sum(full[:50]) / (w*h), 1),
                bright_pct=round(100 * bright / (w*h), 1),
                center_bright_pct=round(100 * inner / sum(middle), 1))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="按翻页顺序比较同类照片的亮度和高亮分布。只读取图片，不打相似度分。")
    parser.add_argument("--pair", nargs=2, type=Path, action="append", required=True,
                        metavar=("参考图", "样图"), help="可重复，先填参考图再填样图")
    parser.add_argument("--json", action="store_true", help="按页输出 JSON")
    args = parser.parse_args()
    rows = []
    for i, pair in enumerate(args.pair, 1):
        row = {"pair": i}
        for side, path in zip(("reference", "sample"), pair):
            try:
                data = measure(path)
            except (ValueError, OSError, Image.DecompressionBombError) as exc:
                parser.error(f"{path} • {exc}")
            data["change"] = data["median"] - rows[-1][side]["median"] if rows else None
            row[side] = data
        rows.append(row)
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return
    print("各对按输入顺序排列。灰度 0–255，暗部 <50，高亮 ≥230。中央只取宽高各中间 60%。")
    print("配对\t类型\t中位数\t较上张\t暗部%\t高亮%\t中央高亮%\t文件")
    for row in rows:
        for side, label in (("reference", "参考"), ("sample", "样图")):
            item = row[side]
            delta = "—" if item["change"] is None else f'{item["change"]:+g}'
            print(row["pair"], label, f'{item["median"]:g}', delta,
                  item["dark_pct"], item["bright_pct"], item["center_bright_pct"],
                  item["file"], sep="\t")


if __name__ == "__main__":
    main()

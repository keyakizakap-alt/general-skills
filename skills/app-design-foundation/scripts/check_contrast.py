#!/usr/bin/env python3
"""DTCG トークンの色の組み合わせが WCAG 2.2 のコントラスト比を満たすか検査する。

使い方:
  python3 check_contrast.py <dir または *.tokens.json ...>
  python3 check_contrast.py <file> --pair text.primary bg.canvas 4.5   # 組を追加で指定

検査する組は、ファイルの $extensions["app-design-foundation"].contrastPairs（[前景, 背景, 最小比]）と --pair。
名前は semantic.color 以下のパス（例: text.primary）。
基準: 本文 4.5:1（1.4.3）、UI部品の境界・フォーカス表示 3:1（1.4.11）。
終了コード: 0 = すべて合格、1 = 不合格あり、2 = 使い方の誤り。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_tokens import EXT, flatten, load, resolve_value  # noqa: E402


def luminance(rgb):
    def ch(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def to_rgb(v):
    if isinstance(v, dict) and v.get("components"):
        return tuple(v["components"])
    if isinstance(v, dict) and v.get("hex"):
        v = v["hex"]
    if isinstance(v, str) and v.startswith("#") and len(v) >= 7:
        return tuple(int(v[i:i + 2], 16) / 255 for i in (1, 3, 5))
    raise ValueError(f"色として読めない値: {v!r}")


def check_file(path, extra_pairs):
    doc = load(path)
    tokens = flatten({k: v for k, v in doc.items() if not k.startswith("$")})
    pairs = doc.get("$extensions", {}).get(EXT, {}).get("contrastPairs", []) + extra_pairs
    fails = 0
    print(f"\n# {path}")
    if not pairs:
        print("  検査する組がない。直し方: $extensions の contrastPairs か --pair で指定する")
        return 1
    for fg, bg, minimum in pairs:
        try:
            c1 = to_rgb(resolve_value(tokens, ("semantic", "color") + tuple(fg.split("."))))
            c2 = to_rgb(resolve_value(tokens, ("semantic", "color") + tuple(bg.split("."))))
        except ValueError as e:
            print(f"  失敗  {fg} / {bg}: {e}")
            fails += 1
            continue
        r = ratio(c1, c2)
        ok = r + 1e-9 >= float(minimum)
        fails += 0 if ok else 1
        mark = "合格" if ok else "不合格"
        hint = "" if ok else f"  直し方: {fg} の明度を {bg} から遠ざける（必要 {minimum}:1）"
        print(f"  {mark}  {fg:<16} on {bg:<12} {r:5.2f}:1（基準 {minimum}:1）{hint}")
    return fails


def main(argv):
    targets, extra, i = [], [], 0
    while i < len(argv):
        if argv[i] == "--pair" and i + 3 < len(argv):
            extra.append([argv[i + 1], argv[i + 2], float(argv[i + 3])])
            i += 4
        else:
            targets.append(argv[i])
            i += 1
    files = []
    for t in targets:
        p = Path(t)
        files += sorted(p.glob("*.tokens.json")) if p.is_dir() else [p]
    if not files:
        print(__doc__)
        return 2
    total = sum(check_file(f, extra) for f in files)
    print(f"\n不合格: {total} 件" if total else "\nすべて合格")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

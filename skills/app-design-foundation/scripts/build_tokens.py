#!/usr/bin/env python3
"""W3C DTCG（Format Module 2025.10）形式のトークンを CSS カスタムプロパティに変換する。

使い方:
  python3 build_tokens.py <dir>                 # <name>.light.tokens.json / <name>.dark.tokens.json の組をすべて変換
  python3 build_tokens.py <light.json> [<dark.json>] [--selector ':root']
  オプション: -o <出力.css>（省略時は標準出力）

出力の規則:
  primitive.*  -> --p-*            （部品から直接使わない）
  semantic.*   -> --*              （color は light/dark で切り替わる）
  component.*  -> --<部品名>-*
  参照 {a.b.c} はすべて var(--...) のまま出すので、テーマを替えると部品まで追従する。
  ダークは [data-theme="dark"] と prefers-color-scheme: dark（data-theme="light" 指定時を除く）の両方に出す。

標準ライブラリだけで動く。依存パッケージは不要。
"""
import json
import re
import sys
from pathlib import Path

REF_RE = re.compile(r"^\{([^{}]+)\}$")
EXT = "app-design-foundation"


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def flatten(node, prefix=(), inherited_type=None):
    """{path_tuple: (type, value)} を返す。$type は親グループから継承する（DTCG の規則）。"""
    out = {}
    if not isinstance(node, dict):
        return out
    gtype = node.get("$type", inherited_type)
    if "$value" in node:
        out[prefix] = (gtype, node["$value"])
        return out
    for k, v in node.items():
        if k.startswith("$"):
            continue
        out.update(flatten(v, prefix + (k,), gtype))
    return out


def var_name(path):
    layer, rest = path[0], path[1:]
    if layer == "primitive":
        return "--p-" + "-".join(rest)
    if layer in ("semantic", "component"):
        return "--" + "-".join(rest)
    return "--" + "-".join(path)


def resolve_type(tokens, path, seen=()):
    t, v = tokens[path]
    if t:
        return t
    m = REF_RE.match(v) if isinstance(v, str) else None
    if m:
        target = tuple(m.group(1).split("."))
        if target in seen or target not in tokens:
            return None
        return resolve_type(tokens, target, seen + (path,))
    return None


def resolve_value(tokens, path, seen=()):
    """参照をたどって最終的な値を返す（コントラスト検査用）。循環・未定義は ValueError。"""
    if path not in tokens:
        raise ValueError(f"未定義の参照: {'.'.join(path)}")
    if path in seen:
        raise ValueError(f"循環参照: {' -> '.join('.'.join(p) for p in seen + (path,))}")
    _, v = tokens[path]
    m = REF_RE.match(v) if isinstance(v, str) else None
    if m:
        return resolve_value(tokens, tuple(m.group(1).split(".")), seen + (path,))
    return v


def css_value(ttype, v):
    if isinstance(v, str):
        m = REF_RE.match(v)
        if m:
            return f"var({var_name(tuple(m.group(1).split('.')))})"
        return v
    if ttype == "color":
        hexv = v.get("hex")
        if hexv:
            return hexv if v.get("alpha", 1) == 1 else hexv + format(round(v["alpha"] * 255), "02X")
        r, g, b = (round(x * 255) for x in v["components"])
        return f"rgb({r} {g} {b} / {v.get('alpha', 1)})"
    if ttype in ("dimension", "duration"):
        return f"{v['value']}{v['unit']}"
    if ttype == "cubicBezier":
        return "cubic-bezier(" + ", ".join(str(x) for x in v) + ")"
    if ttype == "fontFamily":
        fams = v if isinstance(v, list) else [v]
        generic = {"serif", "sans-serif", "monospace", "system-ui", "cursive"}
        return ", ".join(f if f in generic else f'"{f}"' for f in fams)
    if ttype == "number":
        return str(v)
    raise ValueError(f"未対応の型: {ttype} {v!r}")


def declarations(doc):
    tokens = flatten({k: v for k, v in doc.items() if not k.startswith("$")})
    decl = {}
    for path in tokens:
        t = resolve_type(tokens, path)
        decl[var_name(path)] = css_value(t, tokens[path][1])
    ext = doc.get("$extensions", {}).get(EXT, {})
    off = ext.get("shadowOffset")
    decl["--shadow-raised"] = f"{off[0]}px {off[1]}px 0 var(--color-border-strong)" if off else "none"
    decl["--shadow-pressed"] = "0 0 0 var(--color-border-strong)" if off else "none"
    return decl


def block(selector, decl, extra=""):
    body = "\n".join(f"  {k}: {v};" for k, v in decl.items())
    return f"{selector} {{\n{extra}{body}\n}}\n"


def build_pair(light_path, dark_path, selector):
    light = declarations(load(light_path))
    parts = [block(f":where({selector})", light, "  color-scheme: light;\n")]
    if dark_path:
        dark = declarations(load(dark_path))
        diff = {k: v for k, v in dark.items() if light.get(k) != v}
        parts.append(block(f':where({selector})[data-theme="dark"]', diff, "  color-scheme: dark;\n"))
        parts.append("@media (prefers-color-scheme: dark) {\n"
                     + block(f':where({selector}):not([data-theme="light"])', diff, "  color-scheme: dark;\n")
                     + "}\n")
    return "\n".join(parts)


def main(argv):
    out_path, selector, args = None, None, []
    it = iter(argv)
    for a in it:
        if a == "-o":
            out_path = next(it)
        elif a == "--selector":
            selector = next(it)
        else:
            args.append(a)
    if not args:
        print(__doc__)
        return 2
    chunks = ["/* build_tokens.py が生成。直接編集せず、*.tokens.json を直して再生成する */\n"]
    first = Path(args[0])
    try:
        if first.is_dir():
            for light in sorted(first.glob("*.light.tokens.json")):
                name = light.name.split(".")[0]
                dark = light.with_name(f"{name}.dark.tokens.json")
                chunks.append(build_pair(light, dark if dark.exists() else None,
                                         selector or f'[data-direction="{name}"]'))
        else:
            chunks.append(build_pair(first, args[1] if len(args) > 1 else None, selector or ":root"))
    except (ValueError, KeyError, json.JSONDecodeError) as e:
        print(f"失敗: {e}\n直し方: 参照先のトークン名と $type、$value の形（DTCG 2025.10）を確認する", file=sys.stderr)
        return 1
    css = "\n".join(chunks)
    if out_path:
        Path(out_path).write_text(css, encoding="utf-8")
        print(f"書き出し: {out_path}")
    else:
        sys.stdout.write(css)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

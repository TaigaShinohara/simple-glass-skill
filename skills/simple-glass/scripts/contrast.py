#!/usr/bin/env python3
"""Simple Glass のコントラストゲート（quality.md §4 の項目1）を機械で検証する。

使い方（標準ライブラリのみ）:
  # 1) 面ごとの最悪値を監査（紙色・光の色・文字色を渡す）
  python3 contrast.py audit --mode light --paper '#FFF8F0' --blobs '#F9C6D6,#CFE3F5' \
      --text '#26221F' --secondary '#554D44'
  python3 contrast.py audit --mode dark --paper '#1B1816' --blobs '#3A2430,#22303F' \
      --text '#F3EDE4' --secondary '#D8CFC2'
  # 2) 役割色ベタ上の文字（グラデの上端・下端の両方を測る）
  python3 contrast.py solid --color '#E8527F' --text '#FFFFFF'
  python3 contrast.py solid --color '#E8527F' --pick     # 白か濃色かを自動選択
終了コード: 0=全合格 / 1=不合格あり。
"""
import argparse, sys

# tokens.md の正本値（上端, 下端 の白の不透明度）
SURF = {
    "light": {"deco": (.44, .36), "reading": (.62, .54), "overlay": (.88, .84), "field": (.86, .82)},
    "dark":  {"deco": (.09, .05), "reading": (.19, .13), "overlay": (.34, .30), "field": (.22, .18)},
}
INK_LIGHT, INK_DARK = "#26221F", "#141210"
UNDER = {"reading": .30, "field": .30, "overlay": .50}  # ダークの面の墨の下敷き（黒の不透明度、tokens.md）
SCRIM = .35  # 重ね面の下に敷く黒の暗幕（tokens.md）

def rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def lin(c):
    c /= 255; return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
def lum(c): return .2126 * lin(c[0]) + .7152 * lin(c[1]) + .0722 * lin(c[2])
def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + .05) / (lb + .05)
def over(fg, a, bg): return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3))
def mix(a, b, t): return tuple(a[i] * (1 - t) + b[i] * t for i in range(3))

def audit(a):
    paper = rgb(a.paper); blobs = [rgb(x) for x in a.blobs.split(",") if x]
    bgs = [("紙色", paper)] + [(f"光{i+1}", b) for i, b in enumerate(blobs)]
    # 光の中心（ぼかし後の最も強い位置）を最悪ケースとして扱う
    ok = True
    print(f"[{a.mode}] 本文 {a.text} / 補助 {a.secondary}  基準: 本文・補助 4.5:1")
    for name, (top, bot) in SURF[a.mode].items():
        if name == "deco": continue  # 飾りガラスは文字を載せない
        for bn, bg in bgs:
            base = over((0, 0, 0), SCRIM, bg) if name == "overlay" else bg  # 重ね面は暗幕の上
            if a.mode == "dark": base = over((0, 0, 0), UNDER[name], base)
            face = over((255, 255, 255), min(top, bot), base)  # 薄い下端で測る
            for tn, t in (("本文", a.text), ("補助", a.secondary)):
                r = ratio(rgb(t), face); good = r >= 4.5; ok &= good
                print(f"  {name:8s} on {bn:4s} {tn}: {r:5.2f}  {'OK' if good else 'NG <-- 面を濃くするか光を暗く'}")
    return ok

def solid(a):
    c = rgb(a.color); top = over((255, 255, 255), .08, c); bot = over((0, 0, 0), .04, c)
    cands = {"white": (255, 255, 255), "ink": rgb(INK_LIGHT)}
    if a.pick:
        best = max(cands, key=lambda k: min(ratio(cands[k], top), ratio(cands[k], bot), ratio(cands[k], c)))
        print(f"推奨文字色: {best}"); a.text = "#FFFFFF" if best == "white" else INK_LIGHT
    t = rgb(a.text); ok = True
    for n, bg in (("上端(+白8%)", top), ("ベタ", c), ("下端(-黒4%)", bot)):
        r = ratio(t, bg); good = r >= 4.5; ok &= good
        print(f"  {n:12s}: {r:5.2f}  {'OK' if good else 'NG'}")
    if not ok: print("  -> 文字色を切り替えるか、ベタ色を濃く/淡くして再測定。小さい文字は4.5:1必須")
    return ok

p = argparse.ArgumentParser(); sub = p.add_subparsers(dest="cmd", required=True)
x = sub.add_parser("audit"); x.add_argument("--mode", choices=["light", "dark"], required=True)
x.add_argument("--paper", required=True); x.add_argument("--blobs", default="")
x.add_argument("--text", required=True); x.add_argument("--secondary", required=True)
y = sub.add_parser("solid"); y.add_argument("--color", required=True)
y.add_argument("--text", default="#FFFFFF"); y.add_argument("--pick", action="store_true")
a = p.parse_args()
sys.exit(0 if (audit(a) if a.cmd == "audit" else solid(a)) else 1)

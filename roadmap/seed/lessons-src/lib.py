# Tiny SVG helpers. Colours are the app's CSS tokens, so figures match the page. s=1,2,3 = reveal step.
G, GT, B, BT, Y, R, RT, INK, MUT, LN, LN2 = 'var(--g)', 'var(--g-ink)', 'var(--b)', 'var(--b-ink)', 'var(--gold)', 'var(--no-fill)', 'var(--no-ink)', 'var(--ink)', 'var(--ink-muted)', 'var(--border)', 'var(--border-strong)'
SG, SB, SY = 'var(--ok-bg)', 'var(--sel-bg)', '#fff4cc'
def esc(t): return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def st(s): return f' class="s{s}"' if s else ''
def box(x, y, w, h, fill='var(--bg)', stroke=LN2, r=8, s=0, sw=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" style="fill:{fill};stroke:{stroke};stroke-width:{sw}px"{st(s)}/>'
def txt(x, y, t, size=13, w=500, fill=INK, a='middle', s=0, mono=False):
    fam = ';font-family:ui-monospace,Menlo,Consolas,monospace' if mono else ''
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font-size:{size}px;font-weight:{w};fill:{fill}{fam}"{st(s)}>{esc(t)}</text>'
def cell(x, y, t, w=36, h=32, fill='var(--bg)', stroke=LN2, tc=INK, s=0, mono=True, size=13, w8=600):
    return box(x, y, w, h, fill, stroke, 6, s) + txt(x + w / 2, y + h / 2 + 4.5, t, size, w8, tc, s=s, mono=mono)
def line(x1, y1, x2, y2, c=LN2, sw=2, s=0, dash=''):
    d = f';stroke-dasharray:{dash}' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke:{c};stroke-width:{sw}px;stroke-linecap:round{d}"{st(s)}/>'
def arrow(x1, y1, x2, y2, c=INK, sw=2.5, s=0, head=None):
    import math
    head = head or max(7, sw * 2.8)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - .45), y2 - head * math.sin(a - .45)); p2 = (x2 - head * math.cos(a + .45), y2 - head * math.sin(a + .45))
    return f'<g{st(s)}>{line(x1, y1, x2, y2, c, sw)}<path d="M{x2:.1f} {y2:.1f}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}z" style="fill:{c}"/></g>'
def path(d, c=INK, sw=2.5, fill='none', s=0, dash=''):
    dd = f';stroke-dasharray:{dash}' if dash else ''
    return f'<path d="{d}" style="fill:{fill};stroke:{c};stroke-width:{sw}px;stroke-linecap:round;stroke-linejoin:round{dd}"{st(s)}/>'
def svg(h, *parts, w=340):
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">' + ''.join(parts) + '</svg>'
def row(x, y, vals, w=36, gap=4, **k):
    return ''.join(cell(x + i * (w + gap), y, v, w, **k) for i, v in enumerate(vals))

# -*- coding: utf-8 -*-
"""Generative artwork. Each item gets its own deterministic SVG, drawn from its slug.
Full-color skies, seas, meadows and night skies, so every card is its own small window."""
import hashlib, math, random

# sky top, sky middle, horizon | far land, near land | light | three petal colors
PAL = {
    "gold":   (("#F9A03F", "#FFC55C", "#FFF0B8"), ("#F2803A", "#8C2F4B"), "#FFFBE3", ("#FFF6DC", "#E8486A", "#7A3FA0")),
    "ember":  (("#6A2C7D", "#E8506A", "#FFB26B"), ("#D9446A", "#3E1B5C"), "#FFE9A8", ("#FFD15C", "#FF8FA3", "#FFF1DF")),
    "dusk":   (("#2F6FD8", "#7DBBF5", "#FDE3C8"), ("#6C9BE0", "#1F3C8C"), "#FFF6D6", ("#FFFFFF", "#FFC94D", "#FF8A8A")),
    "sage":   (("#58C2B4", "#A9E3B4", "#FFF3B5"), ("#6CC588", "#17644F"), "#FFFCE0", ("#FF7F6B", "#FFFFFF", "#FFC83D")),
    "violet": (("#35247E", "#8A5BD0", "#FFA9C6"), ("#8F5FD0", "#2A1A66"), "#FFE6B0", ("#FFB4D2", "#FFD770", "#C9F0FF")),
    "teal":   (("#0E6F8F", "#35B5B8", "#D6F7C8"), ("#2FA3B0", "#0B4567"), "#FFF4B8", ("#FFE066", "#FF8E72", "#FFFFFF")),
    "rose":   (("#F0609A", "#FF9DB0", "#FFE7B8"), ("#EE6A97", "#7B2467"), "#FFF9DD", ("#FFFFFF", "#FFD24A", "#8E4FC9")),
}

TAG_COLOR = {
    "urges": "ember", "porn": "ember", "habits": "gold", "discipline": "gold", "change": "gold",
    "mood": "dusk", "depression": "dusk", "energy": "dusk", "start here": "rose",
    "attention": "teal", "phone": "teal", "focus": "teal", "sleep": "dusk", "journaling": "teal",
    "mindfulness": "sage", "body": "sage", "calm": "sage", "connection": "sage",
    "self-compassion": "rose", "relationships": "rose", "procrastination": "sage",
    "meaning": "violet", "tradition": "violet", "values": "violet", "stoicism": "violet",
}

W, H = 480, 270


def color_for(tags, seed=""):
    for t in tags or []:
        c = TAG_COLOR.get(t.lower())
        if c:
            return c
    keys = sorted(PAL)
    return keys[int(hashlib.md5(seed.encode()).hexdigest(), 16) % len(keys)]


def _f(x):
    return ("%.1f" % x).rstrip("0").rstrip(".")


def _mix(a, b, t):
    ca = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(ca, cb))


def _sun(cx, cy, rad, light):
    return ['<circle cx="%s" cy="%s" r="%s" fill="%s" fill-opacity="%s"/>' % (_f(cx), _f(cy), _f(rad * k), light, o)
            for k, o in ((3.4, ".14"), (2.3, ".2"), (1.55, ".32"), (1, "1"))]


def _band(r, base, amp, f, ph, fill):
    """A filled, softly rolling band from `base` down to the bottom edge."""
    pts = []
    for x in range(0, W + 1, 16):
        y = base + amp * math.sin(f * x + ph) + amp * .45 * math.sin(f * 2.3 * x + ph * 1.7)
        pts.append("%s %s" % (_f(x), _f(y)))
    return '<path d="M%sV%dH0Z" fill="%s"/>' % ("L".join(pts), H, fill)


def _ridges(r, p):
    sky, (far, near), light, _ = p
    out = _sun(r.uniform(.2, .8) * W, H * r.uniform(.3, .46), r.uniform(20, 30), light)
    for k in range(5):
        out.append(_band(r, H * (.5 + .105 * k), 24 - k * 3, r.uniform(.009, .017), r.uniform(0, 6.28), _mix(far, near, k / 4)))
    return out


def _waves(r, p):
    sky, (far, near), light, _ = p
    cx, hz = r.uniform(.25, .75) * W, H * .46
    out = _sun(cx, hz, r.uniform(26, 38), light)
    f, ph = r.uniform(.016, .024), r.uniform(0, 6.28)
    out.append('<rect y="%s" width="%d" height="%s" fill="%s"/>' % (_f(hz), W, _f(H - hz), _mix(far, sky[2], .35)))
    for k in range(7):  # sun path on the water
        w = r.uniform(20, 46) + k * 9
        out.append('<rect x="%s" y="%s" width="%s" height="3" rx="1.5" fill="%s" fill-opacity="%s"/>' % (
            _f(cx - w / 2 + r.uniform(-8, 8)), _f(hz + 7 + k * 8), _f(w), light, _f(.9 - k * .09)))
    for k in range(5):
        out.append(_band(r, H * (.6 + .085 * k), 6 + k * 1.6, f, ph + k * 1.3, _mix(far, near, .15 + k * .2)))
    return out


def _ripples(r, p):
    sky, (far, near), light, _ = p
    cx, cy = r.uniform(.3, .7) * W, r.uniform(.4, .7) * H
    out, n = [], 11
    for i in range(n, 0, -1):
        t = i / n
        c = _mix(light, sky[1], t / .5) if t < .5 else _mix(sky[1], near, (t - .5) / .5)
        out.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (_f(cx), _f(cy), _f(i * 40), _f(i * 30), c))
    return out


def _orbit(r, p):
    sky, (far, near), light, petals = p
    cx, cy = W * r.uniform(.36, .64), H * r.uniform(.42, .58)
    out = ['<rect width="%d" height="%d" fill="%s" fill-opacity=".62"/>' % (W, H, _mix(near, "#120C33", .5))]
    for _ in range(46):
        out.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" fill-opacity="%s"/>' % (
            _f(r.uniform(0, W)), _f(r.uniform(0, H)), _f(r.uniform(.6, 1.7)), _f(r.uniform(.35, .95))))
    out += _sun(cx, cy, 17, light)
    rot = math.radians(r.uniform(-24, 24))
    for i in range(1, 6):
        rx, ry = 30 + i * 36, 13 + i * 16
        out.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="%s" stroke-opacity=".5" transform="rotate(%s %s %s)"/>' % (
            _f(cx), _f(cy), rx, ry, sky[2], _f(math.degrees(rot)), _f(cx), _f(cy)))
        a = r.uniform(0, 6.28)
        dx, dy = rx * math.cos(a), ry * math.sin(a)
        out.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (
            _f(cx + dx * math.cos(rot) - dy * math.sin(rot)), _f(cy + dx * math.sin(rot) + dy * math.cos(rot)),
            _f(r.uniform(5, 11)), (petals + (sky[0], sky[1]))[i - 1]))
    return out


def _bloom(r, p):
    sky, (far, near), light, petals = p
    out = _sun(r.uniform(.15, .85) * W, H * r.uniform(.2, .34), r.uniform(18, 26), light)
    out.append(_band(r, H * .62, 14, .012, r.uniform(0, 6.28), _mix(far, near, .25)))
    out.append(_band(r, H * .76, 10, .014, r.uniform(0, 6.28), _mix(far, near, .65)))
    n = r.randint(8, 10)
    fl = [((i + r.uniform(.2, .8)) / n * W, H * r.uniform(.4, .74), r.uniform(9, 19), petals[i % 3]) for i in range(n)]
    for x, y, s, c in sorted(fl, key=lambda q: q[1]):
        bend = r.uniform(-14, 14)
        out.append('<path d="M%s %sQ%s %s %s %d" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (
            _f(x), _f(y), _f(x + bend), _f(y + 60), _f(x + bend * .4), H, near))
        k = r.choice([5, 6, 8])
        off = r.uniform(0, 60)
        for j in range(k):
            out.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" transform="rotate(%s %s %s)"/>' % (
                _f(x), _f(y - s * .78), _f(s * 2.1 / k + 1), _f(s * .72), c, _f(off + 360 * j / k), _f(x), _f(y)))
        mid = petals[(petals.index(c) + 1) % 3]
        out.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (_f(x), _f(y), _f(s * .38), mid))
    return out


STYLES = {"ripples": _ripples, "waves": _waves, "ridges": _ridges, "orbit": _orbit, "bloom": _bloom}


def svg(seed, color="gold", style=None):
    r = random.Random(int(hashlib.sha1(seed.encode()).hexdigest()[:12], 16))
    p = PAL[color]
    if not style:
        style = sorted(STYLES)[r.randrange(len(STYLES))]
    a, b, c = p[0]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice">'
            '<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/>'
            '<stop offset=".34" stop-color="%s"/><stop offset=".62" stop-color="%s"/></linearGradient></defs>'
            '<rect width="%d" height="%d" fill="url(#g)"/>%s</svg>') % (W, H, a, b, c, W, H, "".join(STYLES[style](r, p)))

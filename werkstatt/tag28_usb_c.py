"""Tag 28 – Rate mal / Kurios: „Zwei USB-C-Kabel. Sehen gleich aus. Gleich schnell?“
(Format v3 + Mitmach-Einstieg: Ja/Nein in Sek. 0–5, 3-s-Countdown, dann Auflösung; Tempo 0,82, ohne Ton-Akzent.)
Fakten (Grundwissen USB-Spezifikationen, bewusst vereinfacht):
- USB-C beschreibt nur die Steckerform. Was ein Kabel kann, hängt vom unterstützten Standard ab.
- Viele (Lade-)Kabel unterstützen nur USB 2.0: 480 Mbit/s – Standard aus dem Jahr 2000.
- USB4 schafft 40 Gbit/s (USB4 v2 sogar 80) → 40 / 0,48 ≈ 83 → „über achtzig Mal schneller“.
- Laden: Kabel ohne E-Marker-Chip bis 60 W (20 V, 3 A); mit E-Marker 100 W, mit USB PD 3.1 (EPR) bis 240 W.
- Zertifizierte Kabel tragen Logos/Angaben wie „60W“/„240W“ und „40Gbps“ → „Oft steht da …“ (nicht immer)."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stil import *
import stil
import math

say.__defaults__ = (0.82,)
LABEL = "RATE MAL"
COUNT = 3.0

VOICE = timeline([
    "Zwei USB-C-Kabel.",
    "Sehen gleich aus.",
    "Sind sie auch gleich schnell?",
    ("Ja oder nein? Rate mit!", 0.2),
    ("Nein. Oft ein riesiger Unterschied.", COUNT),
    "USB-C ist nur die Form vom Stecker.",
    ("Viele Ladekabel kopieren Daten im Schneckentempo.", 0.3),
    "So schnell wie USB im Jahr zweitausend.",
    "Die besten sind über achtzig Mal schneller.",
    ("Auch beim Laden.", 0.3),
    "Manche schaffen sechzig Watt, andere zweihundertvierzig.",
    ("Der Trick: Schau auf die Packung.", 0.35),
    "Oft steht da, wie viel Watt und wie schnell.",
    ("Speicher dir das.", 0.3),
    ("Wie viele Kabel liegen in deiner Schublade?", 0.35),
    "Nur die Zahl!",
    "Ab in die Kommentare.",
])
WORDS = word_timings(VOICE)
END = VOICE[-1][0] + say(VOICE[-1][1])[1] + 0.8
CD0 = VOICE[3][0] + say(VOICE[3][1])[1] + 0.05
PAUSE = (CD0 - 0.06, VOICE[4][0] + 0.01)

T1 = VOICE[4][0] - 0.12
T2 = VOICE[6][0] - 0.15
T3 = VOICE[11][0] - 0.15


def _pick(q, i, kind="video"):
    return {h["id"]: h for h in stock_search(q, kind, n=12, lang="en")}[i]


CLIP_PLUG = Clip(stock_get(_pick("charging cable", 44082)), start=0.5)    # Handy wird eingesteckt (2020)
CLIP_PORTS = Clip(stock_get(_pick("usb cable", 33094)), start=0.5)        # USB-Anschlüsse am PC (2020)
CLIP_LAPTOP = Clip(stock_get(_pick("charging cable", 44083)), start=0.5)  # Laptop am Ladekabel (2020)
CLIP_PHONE = Clip(stock_get(_pick("phone charging", 736)), start=0.5)     # Hand mit Handy (2015)

E = {k: at(WORDS, k) for k in ["Sehen", "Ja", "nein?", "Rate", "Form", "Schneckentempo.", "zweitausend.",
                               "achtzig", "Laden.", "sechzig", "zweihundertvierzig.", "Packung.",
                               "Speicher", "Schublade?", "Zahl!", "Kommentare."]}
E["schnell?"] = at(WORDS, "schnell", 0)
E["Watt2"] = at(WORDS, "Watt", 1)


def pop(t, t0, d=0.18):
    x = max(0.0, min(1.0, (t - t0) / d))
    return x * (1 + 0.25 * math.sin(math.pi * x)) if x < 1 else 1.0


def big(d, y, s, size, col, k, dy=30):
    if k <= 0:
        return
    f = font(BLACK, max(8, int(size * (0.7 + 0.3 * min(k, 1.2)))))
    d.text((W // 2, y + int(dy * (1 - min(k, 1)))), s, font=f, fill=mix(BG, col, min(k, 1)), anchor="mm")


def cable(d, x, y0, y1, a, col=WH, wiggle=0.0, t=0.0):
    """Senkrechtes Kabel mit USB-C-Stecker oben (stilisiert, ohne Marke)."""
    c = mix(BG, col, a)
    pts = [(x + int(wiggle * math.sin(t * 3 + yy / 60)), yy) for yy in range(y0 + 120, y1, 12)]
    d.line(pts, fill=c, width=16, joint="curve")
    d.rounded_rectangle([x - 34, y0 + 40, x + 34, y0 + 125], radius=14, fill=c)          # Knickschutz/Gehäuse
    d.rounded_rectangle([x - 26, y0, x + 26, y0 + 46], radius=12, fill=mix(BG, (170, 178, 190), a))  # Stecker
    d.rounded_rectangle([x - 14, y0 + 12, x + 14, y0 + 22], radius=5, fill=mix(BG, BG, a))


def s1(t):  # Hook (ab Frame 0) + Raten + Countdown
    img = stock_bg(CLIP_PLUG, t, dim=0.66)
    img = punch(img, t)
    d = ImageDraw.Draw(img); header(d, LABEL)
    d.text((W // 2, 360), "2× USB-C", font=font(BLACK, 150), fill=CY, anchor="mm")
    cable(d, 400, 470, 840, 1.0, wiggle=8, t=t)
    cable(d, 680, 470, 840, 1.0, wiggle=8, t=t + 1.3)
    kg = pop(t, E["Sehen"] - 0.05)
    if kg > 0 and t < E["schnell?"] - 0.15:
        d.text((W // 2, 655), "=", font=font(BLACK, 120), fill=mix(BG, SUB_HL, min(1, kg)), anchor="mm")
    kq = pop(t, E["schnell?"] - 0.15)
    if kq > 0:
        d.text((W // 2, 655), "?", font=font(BLACK, 130), fill=mix(BG, SUB_HL, min(1, kq)), anchor="mm")
        big(d, 900, "Gleich schnell?", 80, WH, kq)
    for i, (key, txt, col, x) in enumerate([("Ja", "JA", GN, 170), ("nein?", "NEIN", RD, 590)]):
        k = pop(t, E[key] - 0.08)
        if k > 0:
            a = min(1, k)
            d.rounded_rectangle([x, 990, x + 320, 1110], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, col, a), width=5)
            d.text((x + 160, 1051), txt, font=font(BLACK, 62), fill=mix(BG, col, a), anchor="mm")
    if t >= CD0 - 0.05:
        n = 3 - int((t - CD0) / (COUNT / 3))
        if n >= 1:
            ph = ((t - CD0) % (COUNT / 3)) / (COUNT / 3)
            r = 62; cy = 1215
            d.ellipse([W // 2 - r, cy - r, W // 2 + r, cy + r], outline=mix(BG, SUB_HL, 0.35), width=9)
            d.arc([W // 2 - r, cy - r, W // 2 + r, cy + r], -90, -90 + 360 * (1 - ph), fill=SUB_HL, width=9)
            sz = int(86 * (1 + 0.25 * (1 - ease(ph / 0.25))))
            d.text((W // 2, cy), str(n), font=font(BLACK, sz), fill=SUB_HL, anchor="mm")
    elif t >= E["Rate"] - 0.05:
        k = pop(t, E["Rate"] - 0.05)
        d.text((W // 2, 1215), "RATE MIT!", font=font(BLACK, 76), fill=mix(BG, SUB_HL, min(1, k)), anchor="mm")
    return img


def s2(t0):  # Auflösung + Steckerform
    t = t0 + T1
    img = stock_bg(CLIP_PORTS, t0, dim=0.74); d = ImageDraw.Draw(img); header(d, LABEL)
    k = pop(t, VOICE[4][0] - 0.05)
    if k > 0:
        a = min(1, k); s = 1 + 0.35 * (1 - min(1, k))
        d.rounded_rectangle([W // 2 - int(220 * s), 380 - int(75 * s), W // 2 + int(220 * s), 380 + int(75 * s)],
                            radius=24, fill=mix(BG, RD, a))
        d.text((W // 2, 380), "NEIN", font=font(BLACK, int(100 * s)), fill=BG, anchor="mm")
        big(d, 540, "Oft ein riesiger", 74, WH, pop(t, VOICE[4][0] + 0.4))
        big(d, 630, "Unterschied", 74, WH, pop(t, VOICE[4][0] + 0.6))
    kf = pop(t, E["Form"] - 0.15)
    if kf > 0:
        a = min(1, kf)
        # großer USB-C-Steckerumriss
        cx, cy = W // 2, 900
        d.rounded_rectangle([cx - 230, cy - 80, cx + 230, cy + 80], radius=80, outline=mix(BG, CY, a), width=12)
        d.rounded_rectangle([cx - 140, cy - 18, cx + 140, cy + 18], radius=18, fill=mix(BG, CY, a * 0.7))
        d.text((cx, cy + 170), "USB-C = nur die Form", font=font(BLACK, 62), fill=mix(BG, CY, a), anchor="mm")
    return img


def speedbar(d, y, frac, col, a, lab, val):
    x0, x1 = 110, 970
    d.text((x0, y - 24), lab, font=font(SEMI, 44), fill=mix(BG, GR, a), anchor="ls")
    d.rounded_rectangle([x0, y, x1, y + 80], radius=40, fill=mix(BG, PANEL, a))
    if frac > 0:
        d.rounded_rectangle([x0, y, x0 + max(80, int((x1 - x0) * frac)), y + 80], radius=40, fill=mix(BG, col, a))
    d.text((x1, y - 24), val, font=font(BLACK, 56), fill=mix(BG, col, a), anchor="rs")


def s3(t0):  # Daten + Laden
    t = t0 + T2
    img = stock_bg(CLIP_LAPTOP, t0, dim=0.76); d = ImageDraw.Draw(img); header(d, LABEL)
    if t < E["Laden."] - 0.2:
        big(d, 400, "DATEN", 90, CY, ease(t0 / 0.3))
        ks = pop(t, E["Schneckentempo."] - 0.1)
        if ks > 0:
            speedbar(d, 560, 0.012 * min(1, ks), RD, min(1, ks), "Viele Ladekabel", "0,48 Gbit/s")
        kz = pop(t, E["zweitausend."] - 0.2)
        if kz > 0:
            d.text((W // 2, 720), "= USB-Tempo von 2000", font=font(BLACK, 54), fill=mix(BG, RD, min(1, kz)), anchor="mm")
        ka = pop(t, E["achtzig"] - 0.15)
        if ka > 0:
            grow = ease((t - E["achtzig"] + 0.15) / 0.8)
            speedbar(d, 880, grow, GN, min(1, ka), "Die besten", "40 Gbit/s")
            big(d, 1080, "über 80× schneller", 74, GN, ka)
    else:
        big(d, 400, "LADEN", 90, CY, pop(t, E["Laden."] - 0.2))
        k6 = pop(t, E["sechzig"] - 0.1)
        if k6 > 0:
            speedbar(d, 600, 0.25 * min(1, k6), SUB_HL, min(1, k6), "Manche", "60 W")
        k2 = pop(t, E["zweihundertvierzig."] - 0.2)
        if k2 > 0:
            grow = ease((t - E["zweihundertvierzig."] + 0.2) / 0.6)
            speedbar(d, 830, grow, GN, min(1, k2), "Andere", "240 W")
    return img


def s4(t0):  # Trick + Speichern + Interaktionsfrage
    t = t0 + T3
    img = stock_bg(CLIP_PHONE, t0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    if t < E["Speicher"] - 0.2:
        big(d, 400, "SCHAU AUF", 86, CY, ease(t0 / 0.3))
        big(d, 495, "DIE PACKUNG", 86, CY, pop(t, E["Packung."] - 0.25))
        kp = pop(t, E["Watt2"] - 0.25)
        if kp > 0:  # stilisiertes Etikett (fiktiv)
            a = min(1, kp); x0, y0 = 240, 640
            d.rounded_rectangle([x0, y0, x0 + 600, y0 + 420], radius=28, fill=mix(BG, (236, 238, 242), a))
            d.text((x0 + 300, y0 + 70), "USB-C Kabel", font=font(BLACK, 50), fill=mix(BG, (20, 24, 30), a), anchor="mm")
            d.rounded_rectangle([x0 + 60, y0 + 140, x0 + 540, y0 + 250], radius=20, outline=mix(BG, (20, 24, 30), a), width=5)
            d.text((x0 + 300, y0 + 196), "240 W", font=font(BLACK, 66), fill=mix(BG, (20, 24, 30), a), anchor="mm")
            k40 = pop(t, at(WORDS, "schnell", 1) - 0.25)
            if k40 > 0:
                aa = min(1, k40)
                d.rounded_rectangle([x0 + 60, y0 + 280, x0 + 540, y0 + 390], radius=20, outline=mix(BG, (20, 24, 30), aa), width=5)
                d.text((x0 + 300, y0 + 336), "40 Gbit/s", font=font(BLACK, 66), fill=mix(BG, (20, 24, 30), aa), anchor="mm")
    else:
        big(d, 400, "SPEICHER DIR DAS", 80, SUB_HL, pop(t, E["Speicher"] - 0.05))
        kq = pop(t, VOICE[14][0] - 0.05)
        big(d, 580, "Wie viele Kabel", 80, WH, kq)
        big(d, 675, "in deiner Schublade?", 80, WH, pop(t, E["Schublade?"] - 0.3))
        kz = pop(t, E["Zahl!"] - 0.1)
        if kz > 0:
            a = min(1, kz)
            d.rounded_rectangle([250, 790, 830, 920], radius=65, fill=mix(BG, PANEL, a), outline=mix(BG, SUB_HL, a), width=5)
            d.text((W // 2, 856), "Nur die Zahl!", font=font(BLACK, 62), fill=mix(BG, SUB_HL, a), anchor="mm")
        kc = pop(t, E["Kommentare."] - 0.6)
        if kc > 0:
            d.text((W // 2, 1020), "Ab in die Kommentare!", font=font(BLACK, 56), fill=mix(BG, WH, min(1, kc)), anchor="mm")
        kf = pop(t, END - 1.0)
        if kf > 0:
            d.text((W // 2, 1180), "Folgen = morgen schlauer", font=font(BLACK, 54), fill=mix(BG, CY, min(1, kf)), anchor="mm")
    return img


SCENES = [("s1", s1, T1), ("s2", s2, T2 - T1), ("s3", s3, T3 - T2), ("s4", s4, END - T3)]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for st, txt in VOICE:
            print(f"{st:5.2f}–{st + say(txt)[1]:5.2f}  {txt}")
        print("END", END, "CD0", CD0)
        print(stills(SCENES, "/home/claude/bitweise-out/tag28", voice=VOICE))
    else:
        print(build(SCENES, "tag28_usb_c", seed=28, voice=VOICE, pausen_ok=[PAUSE],
                    typing=[(CD0, 3, COUNT / 3)]))
        write_credits("Tag 28 – Rate mal: USB-C ist nicht gleich USB-C")

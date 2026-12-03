"""Tag 24 – Rate mal: Warum geht der Touchscreen mit Handschuhen nicht? (Format v3 + Mitmach-Einstieg:
A/B/C-Frage in Sek. 0–5, 3-s-Countdown, dann Auflösung; Tempo 0,82, ohne Ton-Akzent).
Fakten (Grundwissen, bewusst vereinfacht): Handy-Touchscreens sind kapazitiv – ein feines elektrisches Feld über dem
Glas; ein leitender Finger verändert es an der Berührungsstelle, das Handy misst diese Änderung. Wolle, Leder und
dicke Stoffe leiten kaum → keine messbare Änderung. Leitende, feuchte/salzige Dinge funktionieren auch (bekannt: Wurst
als „Eingabestift“, Südkorea 2010). Touch-Handschuhe haben leitende Fäden (z. B. versilbert) in den Fingerspitzen."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stil import *
import stil
import math

stil.AUSSPRACHE_WORT["Touch-Handschuhe"] = "Tatsch-Handschuhe"
say.__defaults__ = (0.82,)
LABEL = "RATE MAL"
COUNT = 3.0

VOICE = timeline([
    "Handschuhe an.",
    "Und das Handy reagiert nicht.",
    "Warum eigentlich?",
    ("Zu dick, zu kalt oder leitet nicht? Rate mit!", 0.2),
    ("Es ist C.", COUNT),
    "Der Handschuh leitet nicht.",
    "Dein Bildschirm baut ein feines elektrisches Feld auf.",
    "Dein Finger leitet und verändert dieses Feld.",
    "Genau das spürt das Handy.",
    "Wolle und Leder leiten kaum.",
    "Also merkt das Handy nichts.",
    ("Sogar mit einer Wurst klappt das.", 0.35),
    "Die ist feucht und salzig.",
    "Also leitet sie.",
    "Touch-Handschuhe haben leitende Fäden in den Fingerspitzen.",
    ("Team Handschuh oder Team kalte Finger?", 0.35),
    "Ab in die Kommentare.",
])
WORDS = word_timings(VOICE)
END = VOICE[-1][0] + say(VOICE[-1][1])[1] + 0.8
CD0 = VOICE[3][0] + say(VOICE[3][1])[1] + 0.05
PAUSE = (CD0 - 0.06, VOICE[4][0] + 0.01)

T1 = VOICE[4][0] - 0.12
T2 = VOICE[11][0] - 0.15
T3 = VOICE[15][0] - 0.15


def _pick(q, i, kind="video"):
    return {h["id"]: h for h in stock_search(q, kind, n=12, lang="en")}[i]


CLIP_GLOVE = Clip(stock_get(_pick("gloves phone", 6594)), start=0.5)        # Hand im Handschuh, Eis (2016)
CLIP_PHONE = Clip(stock_get(_pick("gloves phone", 47743)), start=0.5)       # Hände mit Handy (2020)
CLIP_SNOW = Clip(stock_get(_pick("snow winter city", 63967)), start=0.5)    # verschneite Straße nachts (2021)
CLIP_STREET = Clip(stock_get(_pick("snow winter city", 63974)), start=0.5)  # Winterstraße nachts (2021)

E = {k: at(WORDS, k) for k in ["Handy", "Warum", "dick,", "kalt", "leitet", "Rate", "Feld", "Finger", "spürt",
                               "Wolle", "nichts.", "Wurst.", "feucht", "salzig.", "Fäden", "Fingerspitzen.",
                               "Kommentare."]}
E["leitet2"] = at(WORDS, "leitet", 1)   # „Der Handschuh leitet nicht.“
E["Team"] = at(WORDS, "Team")
E["Team2"] = at(WORDS, "Team", 1)


def pop(t, t0, d=0.18):
    x = max(0.0, min(1.0, (t - t0) / d))
    return x * (1 + 0.25 * math.sin(math.pi * x)) if x < 1 else 1.0


def big(d, y, s, size, col, k, dy=30):
    if k <= 0:
        return
    f = font(BLACK, max(8, int(size * (0.7 + 0.3 * min(k, 1.2)))))
    d.text((W // 2, y + int(dy * (1 - min(k, 1)))), s, font=f, fill=mix(BG, col, min(k, 1)), anchor="mm")


def phone(d, x, y, s, a, glow=0.0):
    """Stilisiertes Handy (Mitte x, y), optional Touch-Kreis."""
    w, h = 150 * s, 290 * s
    d.rounded_rectangle([x - w, y - h, x + w, y + h], radius=int(40 * s), fill=mix(BG, PANEL, a),
                        outline=mix(BG, CY, a), width=max(3, int(6 * s)))
    d.rounded_rectangle([x - w + 18 * s, y - h + 40 * s, x + w - 18 * s, y + h - 40 * s], radius=int(16 * s),
                        fill=mix(BG, (20, 26, 34), a))
    if glow > 0:
        r = 40 * s + 60 * s * glow
        d.ellipse([x - r, y - r, x + r, y + r], outline=mix(BG, GN, a * (1 - glow * 0.6)), width=max(3, int(6 * s)))


OPTS = [("dick,", "A", "ZU DICK"), ("kalt", "B", "ZU KALT"), ("leitet", "C", "LEITET NICHT")]


def option(d, i, k):
    if k <= 0:
        return
    a = min(1, k); y = 690 + i * 140; dx = int(40 * (1 - a))
    d.rounded_rectangle([150 + dx, y, 930, y + 120], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, CY, a), width=4)
    d.ellipse([172 + dx, y + 17, 258 + dx, y + 103], fill=mix(BG, CY, a))
    d.text((215 + dx, y + 60), OPTS[i][1], font=font(BLACK, 50), fill=BG, anchor="mm")
    d.text((290 + dx, y + 62), OPTS[i][2], font=font(BLACK, 58), fill=mix(BG, WH, a), anchor="lm")


def s1(t):  # Hook + Raten + Countdown (Hook-Zeile ab Frame 0)
    img = stock_bg(CLIP_GLOVE, t, dim=0.6)
    img = punch(img, t)
    d = ImageDraw.Draw(img); header(d, LABEL)
    d.text((W // 2, 330), "HANDSCHUHE AN.", font=font(BLACK, 92), fill=WH, anchor="mm")
    kh = pop(t, E["Handy"] - 0.1)
    if kh > 0:  # „Handy reagiert nicht“ – rotes Kreuz
        a = min(1, kh)
        d.text((W // 2, 450), "Handy: nichts.", font=font(BLACK, 66), fill=mix(BG, RD, a), anchor="mm")
    kw = pop(t, E["Warum"] - 0.05)
    if kw > 0:
        d.text((W // 2, 580), "WARUM?", font=font(BLACK, 70), fill=mix(BG, CY, min(1, kw)), anchor="mm")
    for i, (w, _, _) in enumerate(OPTS):
        option(d, i, pop(t, E[w] - 0.08))
    if t >= CD0 - 0.05:
        n = 3 - int((t - CD0) / (COUNT / 3))
        if n >= 1:
            ph = ((t - CD0) % (COUNT / 3)) / (COUNT / 3)
            r = 80; cy = 1205
            d.ellipse([W // 2 - r, cy - r, W // 2 + r, cy + r], outline=mix(BG, SUB_HL, 0.35), width=10)
            d.arc([W // 2 - r, cy - r, W // 2 + r, cy + r], -90, -90 + 360 * (1 - ph), fill=SUB_HL, width=10)
            sz = int(110 * (1 + 0.25 * (1 - ease(ph / 0.25))))
            d.text((W // 2, cy), str(n), font=font(BLACK, sz), fill=SUB_HL, anchor="mm")
    elif t >= E["Rate"] - 0.05:
        k = pop(t, E["Rate"] - 0.05)
        d.text((W // 2, 1205), "RATE MIT!", font=font(BLACK, 80), fill=mix(BG, SUB_HL, min(1, k)), anchor="mm")
    return img


def s2(t0):  # Auflösung C + Feld-Erklärung
    t = t0 + T1
    img = stock_bg(CLIP_PHONE, t0, dim=0.78); d = ImageDraw.Draw(img); header(d, LABEL)
    k = pop(t, VOICE[4][0] - 0.05)
    if k > 0:
        a = min(1, k); s = 1 + 0.35 * (1 - min(1, k))
        d.rounded_rectangle([W // 2 - int(380 * s), 380 - int(70 * s), W // 2 + int(380 * s), 380 + int(70 * s)],
                            radius=24, fill=mix(BG, GN, a))
        d.text((W // 2, 380), "C: LEITET NICHT", font=font(BLACK, int(72 * s)), fill=BG, anchor="mm")
    kf = pop(t, E["Feld"] - 0.3)
    if kf > 0:  # Handy mit Feldlinien
        a = min(1, kf); cx, cy = 330, 820
        phone(d, cx, cy, 0.8, a)
        for j in range(4):
            ph = ((t - E["Feld"]) * 0.8 + j / 4) % 1
            yy = cy - 200 + 400 * ph
            d.line([(cx - 90, yy), (cx + 90, yy)], fill=mix(BG, CY, a * (0.3 + 0.5 * math.sin(math.pi * ph))), width=4)
        d.text((cx, cy + 290), "feines Feld", font=font(SEMI, 42), fill=mix(BG, GR, a), anchor="mm")
    kfi = pop(t, E["Finger"] - 0.1)
    if kfi > 0:  # Finger → Feld ändert sich → grüner Haken
        a = min(1, kfi); x = 750
        d.text((x, 620), "Finger", font=font(BLACK, 60), fill=mix(BG, WH, a), anchor="mm")
        d.text((x, 690), "leitet", font=font(SEMI, 44), fill=mix(BG, GN, a), anchor="mm")
        ks = pop(t, E["spürt"] - 0.1)
        if ks > 0 and t < E["nichts."] - 0.1:
            g = ((t - E["spürt"]) % 0.8) / 0.8
            r = 40 + 50 * g
            d.ellipse([x - r, 820 - r, x + r, 820 + r], outline=mix(BG, GN, min(1, ks) * (1 - g)), width=8)
            d.text((x, 820), "✓", font=font(BLACK, 80), fill=mix(BG, GN, min(1, ks)), anchor="mm")
    kw = pop(t, E["Wolle"] - 0.1)
    if kw > 0:  # Wolle/Leder → rot
        a = min(1, kw)
        d.rounded_rectangle([140, 1080, 940, 1200], radius=30, fill=mix(BG, PANEL, a), outline=mix(BG, RD, a), width=4)
        d.text((W // 2, 1140), "Wolle, Leder: leiten kaum", font=font(BLACK, 54), fill=mix(BG, RD, a), anchor="mm")
    kn = pop(t, E["nichts."] - 0.1)
    if kn > 0 and kfi > 0:
        d.text((750, 820), "✗", font=font(BLACK, 90), fill=mix(BG, RD, min(1, kn)), anchor="mm")
    return img


def sausage(d, cx, cy, a):
    c = mix(BG, (196, 110, 80), a)
    d.rounded_rectangle([cx - 230, cy - 55, cx + 230, cy + 55], radius=55, fill=c)
    d.line([(cx - 150, cy - 20), (cx + 150, cy - 30)], fill=mix(BG, (230, 160, 130), a), width=8)
    for ex in (cx - 238, cx + 238):
        d.ellipse([ex - 12, cy - 12, ex + 12, cy + 12], fill=mix(BG, (150, 80, 60), a))


def s3(t0):  # Kurios: Wurst + Touch-Handschuhe
    t = t0 + T2
    img = stock_bg(CLIP_SNOW, t0, dim=0.74); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 360, "SOGAR MIT WURST", 82, CY, pop(t, E["Wurst."] - 0.4))
    ks = pop(t, E["Wurst."] - 0.1)
    if ks > 0:
        a = min(1, ks); wob = 8 * math.sin((t - E["Wurst."]) * 6)
        sausage(d, W // 2, 520 + int(wob), a)
    kf = pop(t, E["feucht"] - 0.1)
    if kf > 0:
        d.text((W // 2, 660), "feucht + salzig", font=font(BLACK, 58), fill=mix(BG, WH, min(1, kf)), anchor="mm")
    kl = pop(t, E["salzig."] + 0.4)
    if kl > 0:
        d.text((W // 2, 750), "= leitet ✓", font=font(BLACK, 58), fill=mix(BG, GN, min(1, kl)), anchor="mm")
    kt = pop(t, E["Fäden"] - 0.5)
    if kt > 0:  # Touch-Handschuh mit leitender Fingerspitze
        a = min(1, kt); x0, y0 = 380, 880
        d.rounded_rectangle([x0, y0 + 120, x0 + 320, y0 + 300], radius=40, fill=mix(BG, PANEL, a), outline=mix(BG, WH, a), width=5)
        for i, fx in enumerate((x0 + 20, x0 + 95, x0 + 170, x0 + 245)):
            top = y0 + (30 if i in (1, 2) else 60)
            d.rounded_rectangle([fx, top, fx + 58, y0 + 160], radius=29, fill=mix(BG, PANEL, a), outline=mix(BG, WH, a), width=5)
        kp = pop(t, E["Fingerspitzen."] - 0.2)
        if kp > 0:
            g = 0.5 + 0.5 * math.sin((t - E["Fingerspitzen."]) * 8)
            for i, fx in enumerate((x0 + 20, x0 + 95, x0 + 170, x0 + 245)):
                top = y0 + (30 if i in (1, 2) else 60)
                d.rounded_rectangle([fx + 6, top + 6, fx + 52, top + 46], radius=20, fill=mix(BG, CY, min(1, kp) * (0.6 + 0.4 * g)))
        d.text((W // 2, y0 + 345), "Touch-Handschuh: leitende Fäden", font=font(SEMI, 42), fill=mix(BG, GR, a), anchor="mm")
    return img


def s4(t0):  # Interaktionsfrage
    t = t0 + T3
    img = stock_bg(CLIP_STREET, t0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 420, "UND DU?", 90, CY, pop(t, VOICE[15][0]))
    for i, (key, txt) in enumerate([("Team", "TEAM HANDSCHUH"), ("Team2", "TEAM KALTE FINGER")]):
        k = pop(t, E[key] - 0.05)
        if k > 0:
            a = min(1, k); y = 560 + i * 160
            d.rounded_rectangle([120, y, 960, y + 130], radius=65, fill=mix(BG, PANEL, a), outline=mix(BG, SUB_HL, a), width=4)
            d.text((W // 2, y + 66), txt, font=font(BLACK, 58), fill=mix(BG, SUB_HL, a), anchor="mm")
    kc = pop(t, E["Kommentare."] - 0.6)
    if kc > 0:
        d.text((W // 2, 1000), "Ab in die Kommentare!", font=font(BLACK, 56), fill=mix(BG, WH, min(1, kc)), anchor="mm")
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
        print(stills(SCENES, "/home/claude/bitweise-out/tag24", voice=VOICE))
    else:
        print(build(SCENES, "tag24_handschuhe", seed=24, voice=VOICE, pausen_ok=[PAUSE],
                    typing=[(CD0, 3, COUNT / 3)]))
        write_credits("Tag 24 – Rate mal: Warum geht der Touchscreen mit Handschuhen nicht?")

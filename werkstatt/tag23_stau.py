"""Tag 23 – Rate mal: Woher weiß Google Maps, dass Stau ist? (Format v3 + Mitmach-Einstieg:
A/B/C-Frage in Sek. 0–5, 3-s-Countdown, dann Auflösung; Tempo 0,82, ohne Ton-Akzent).
Fakten (Grundwissen, bewusst vereinfacht): Google Maps berechnet die Verkehrslage vor allem aus anonymisierten,
zusammengefassten Standort- und Geschwindigkeitsdaten von Handys, bei denen der Standortdienst an ist
(Google-Blog „Google Maps 101: How AI helps predict traffic“, 2020), ergänzt um historische Verkehrsmuster.
Bewegen sich viele Geräte auf einem Abschnitt langsam → Abschnitt rot. Kurios: Der Berliner Künstler Simon Weckert
zog im Februar 2020 einen Bollerwagen mit 99 Smartphones (Navigation an) durch leere Straßen – Google Maps zeigte
dort Stau („Google Maps Hacks“)."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stil import *
import stil
import math

stil.AUSSPRACHE_WORT["Maps"] = "Mäpps"  # sonst deutsch „Mahps“
say.__defaults__ = (0.82,)
LABEL = "RATE MAL"
COUNT = 3.0

VOICE = timeline([
    "Stau auf der Karte.",
    "Alles rot.",
    "Woher weiß Google das?",
    ("Kameras, Polizei oder Handys? Rate mit!", 0.2),
    ("Es sind die Handys.", COUNT),
    "Genauer gesagt die Handys in den Autos.",
    "Ist der Standort an, meldet Google Maps anonym, wo sie sind.",
    "Und wie schnell sie vorankommen.",
    "Stehen viele Handys fast still?",
    "Dann wird die Straße rot.",
    ("Das kann man sogar austricksen.", 0.35),
    "Ein Künstler zog in Berlin neunundneunzig Handys im Bollerwagen durch die Stadt.",
    "Und Google Maps zeigte Stau.",
    "Auf leeren Straßen.",
    ("Team Navi oder Team Bauchgefühl?", 0.35),
    "Ab in die Kommentare.",
])
WORDS = word_timings(VOICE)
END = VOICE[-1][0] + say(VOICE[-1][1])[1] + 0.8
CD0 = VOICE[3][0] + say(VOICE[3][1])[1] + 0.05
PAUSE = (CD0 - 0.06, VOICE[4][0] + 0.01)

T1 = VOICE[4][0] - 0.12
T2 = VOICE[10][0] - 0.15
T3 = VOICE[14][0] - 0.15


def _pick(q, i, kind="video"):
    return {h["id"]: h for h in stock_search(q, kind, n=12, lang="en")}[i]


CLIP_JAM = Clip(stock_get(_pick("traffic jam", 10881)), start=0.5)       # Stau im Schnee (2017)
CLIP_PHONE = Clip(stock_get(_pick("navigation phone", 38084)), start=0.5)  # Hände mit Handy (2020)
CLIP_ROAD = Clip(stock_get(_pick("empty street", 63973)), start=0.5)     # leere Straße bei Nacht (2021)
CLIP_NIGHT = Clip(stock_get(_pick("traffic jam", 87884)), start=0.5)     # Straße bei Nacht (2021)

E = {k: at(WORDS, k) for k in ["rot.", "Google", "Kameras,", "Polizei", "Handys?", "Rate", "Autos.", "Standort",
                               "schnell", "still?", "rot.", "austricksen.", "neunundneunzig", "Bollerwagen",
                               "Stau.", "leeren", "Kommentare."]}
E["rot2"] = at(WORDS, "rot.", 1)
E["Stau."] = at(WORDS, "Stau.", 1)  # 1. Vorkommen = Hook „Stau auf der Karte“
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


def check(d, cx, cy, s, col, a):
    c = mix(BG, col, a)
    d.line([(cx - 22 * s, cy), (cx - 6 * s, cy + 16 * s), (cx + 24 * s, cy - 18 * s)], fill=c, width=int(9 * s), joint="curve")


ORANGE = (255, 160, 40)


def road_map(d, t, y0=280, red=1.0):
    """Hook-Grafik ab Frame 0: stilisierte Karte, Straße grün → rot (Stau)."""
    d.rounded_rectangle([110, y0, 970, y0 + 200], radius=30, fill=PANEL, outline=CY, width=4)
    pts = [(160, y0 + 150), (330, y0 + 110), (520, y0 + 130), (700, y0 + 70), (920, y0 + 60)]
    for i in range(len(pts) - 1):
        col = GN if i == 0 else (ORANGE if i == 1 else mix(GN, RD, red))
        d.line([pts[i], pts[i + 1]], fill=col, width=22)
    # Positions-Pin am Ende
    px, py = 920, y0 + 60
    d.ellipse([px - 20, py - 52, px + 20, py - 12], fill=CY)
    d.polygon([(px - 14, py - 24), (px + 14, py - 24), (px, py - 2)], fill=CY)
    d.ellipse([px - 8, py - 40, px + 8, py - 24], fill=BG)


OPTS = [("Kameras,", "A", "KAMERAS"), ("Polizei", "B", "POLIZEI"), ("Handys?", "C", "HANDYS")]


def option(d, i, k):
    if k <= 0:
        return
    a = min(1, k); y = 690 + i * 140; dx = int(40 * (1 - a))
    d.rounded_rectangle([150 + dx, y, 930, y + 120], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, CY, a), width=4)
    d.ellipse([172 + dx, y + 17, 258 + dx, y + 103], fill=mix(BG, CY, a))
    d.text((215 + dx, y + 60), OPTS[i][1], font=font(BLACK, 50), fill=BG, anchor="mm")
    d.text((290 + dx, y + 62), OPTS[i][2], font=font(BLACK, 58), fill=mix(BG, WH, a), anchor="lm")


def s1(t):  # Hook + Raten + Countdown (Karte + Frage ab Frame 0)
    img = stock_bg(CLIP_JAM, t, dim=0.62)
    img = punch(img, t)
    d = ImageDraw.Draw(img); header(d, LABEL)
    road_map(d, t, red=1.0)
    d.text((W // 2, 570), "WOHER WEISS GOOGLE DAS?", font=font(BLACK, 62), fill=WH, anchor="mm")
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


def phone_icon(d, x, y, s, col, a):
    c = mix(BG, col, a)
    d.rounded_rectangle([x - 18 * s, y - 32 * s, x + 18 * s, y + 32 * s], radius=int(7 * s), outline=c, width=max(2, int(4 * s)))
    d.ellipse([x - 3 * s, y + 22 * s, x + 3 * s, y + 28 * s], fill=c)


def s2(t0):  # Auflösung C + wie es funktioniert
    t = t0 + T1
    img = stock_bg(CLIP_PHONE, t0, dim=0.76); d = ImageDraw.Draw(img); header(d, LABEL)
    k = pop(t, VOICE[4][0] - 0.05)
    if k > 0:
        a = min(1, k); s = 1 + 0.35 * (1 - min(1, k))
        d.rounded_rectangle([W // 2 - int(330 * s), 390 - int(70 * s), W // 2 + int(330 * s), 390 + int(70 * s)],
                            radius=24, fill=mix(BG, CY, a))
        d.text((W // 2, 390), "C: HANDYS", font=font(BLACK, int(76 * s)), fill=BG, anchor="mm")
    big(d, 530, "in den Autos", 66, WH, pop(t, E["Autos."] - 0.3))
    # Straße mit Handys, die langsamer werden und Abschnitt rot färben
    kr = pop(t, E["Standort"] - 0.2)
    if kr > 0:
        a = min(1, kr)
        d.rounded_rectangle([90, 620, 990, 960], radius=28, fill=mix(BG, PANEL, a), outline=mix(BG, CY, a * 0.8), width=4)
        slow = 0.0
        if t > E["still?"] - 0.1:
            slow = min(1, (t - E["still?"] + 0.1) / 1.2)
        road_col = mix(GN, RD, slow)
        d.line([(140, 820), (940, 820)], fill=mix(BG, road_col, a), width=26)
        speed = 0.45 * (1 - 0.85 * slow)
        for j in range(5):
            ph = ((t - E["Standort"]) * speed + j / 5) % 1
            x = 160 + int(760 * ph)
            phone_icon(d, x, 740, 1.0, WH, a)
        ks = pop(t, E["schnell"] - 0.1)
        if ks > 0:
            d.text((140, 680), "anonym: wo + wie schnell", font=font(SEMI, 42), fill=mix(BG, GR, min(1, ks)), anchor="lm")
        if slow > 0:
            d.text((W // 2, 900), "langsam = rot", font=font(BLACK, 56), fill=mix(BG, RD, slow * a), anchor="mm")
    kz = pop(t, E["rot2"] - 0.1)
    if kz > 0:
        a = min(1, kz)
        d.rounded_rectangle([200, 1040, 880, 1180], radius=30, fill=mix(BG, RD, a))
        d.text((W // 2, 1110), "STAU", font=font(BLACK, 80), fill=BG, anchor="mm")
    return img


def s3(t0):  # Kurios: 99 Handys im Bollerwagen
    t = t0 + T2
    img = stock_bg(CLIP_ROAD, t0, dim=0.74); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 380, "AUSTRICKSEN?", 82, CY, ease(t0 / 0.3))
    kn = pop(t, E["neunundneunzig"] - 0.1)
    if kn > 0:
        a = min(1, kn)
        d.text((W // 2, 520), "BERLIN 2020", font=font(MONO, 44), fill=mix(BG, GR, a), anchor="mm")
        big(d, 650, "99 Handys", 120, WH, kn)
    kb = pop(t, E["Bollerwagen"] - 0.1)
    if kb > 0:  # Bollerwagen mit Handys
        a = min(1, kb); x0 = 300; y0 = 800
        d.rounded_rectangle([x0, y0, x0 + 420, y0 + 130], radius=16, outline=mix(BG, WH, a), width=6)
        for r in range(2):
            for c in range(7):
                phone_icon(d, x0 + 40 + c * 57, y0 + 40 + r * 52, 0.6, CY, a)
        for wx in (x0 + 80, x0 + 340):
            d.ellipse([wx - 32, y0 + 120, wx + 32, y0 + 184], outline=mix(BG, WH, a), width=8)
        d.line([(x0 + 420, y0 + 30), (x0 + 560, y0 - 40)], fill=mix(BG, WH, a), width=8)
    ks = pop(t, E["Stau."] - 0.1)
    if ks > 0:
        a = min(1, ks)
        d.rounded_rectangle([140, 1060, 940, 1180], radius=30, fill=mix(BG, RD, a))
        d.text((W // 2, 1120), "Karte: STAU", font=font(BLACK, 66), fill=BG, anchor="mm")
    kl = pop(t, E["leeren"] - 0.1)
    if kl > 0:
        d.text((W // 2, 1250), "Straße: leer", font=font(BLACK, 54), fill=mix(BG, GN, min(1, kl)), anchor="mm")
    return img


def s4(t0):  # Interaktionsfrage
    t = t0 + T3
    img = stock_bg(CLIP_NIGHT, t0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 420, "UND DU?", 90, CY, pop(t, VOICE[14][0]))
    for i, (key, txt) in enumerate([("Team", "TEAM NAVI"), ("Team2", "TEAM BAUCHGEFÜHL")]):
        k = pop(t, E[key] - 0.05)
        if k > 0:
            a = min(1, k); y = 560 + i * 160
            d.rounded_rectangle([140, y, 940, y + 130], radius=65, fill=mix(BG, PANEL, a), outline=mix(BG, SUB_HL, a), width=4)
            d.text((W // 2, y + 66), txt, font=font(BLACK, 60), fill=mix(BG, SUB_HL, a), anchor="mm")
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
        print(stills(SCENES, "/home/claude/bitweise-out/tag23", voice=VOICE))
    else:
        print(build(SCENES, "tag23_stau", seed=23, voice=VOICE, pausen_ok=[PAUSE],
                    typing=[(CD0, 3, COUNT / 3)]))
        write_credits("Tag 23 – Rate mal: Woher weiß Google Maps, dass Stau ist?")

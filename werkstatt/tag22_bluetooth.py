"""Tag 22 – Rate mal: Warum kommt der Ton beim Zocken zu spät? (Format v3 + Mitmach-Einstieg:
A/B/C-Frage in Sek. 0–5, 3-s-Countdown, dann Auflösung; Tempo 0,82, ohne Ton-Akzent).
Fakten (Grundwissen, bewusst vereinfacht): Bluetooth-Audio wird komprimiert (Codec, z. B. SBC/AAC), in Paketen
gefunkt und im Kopfhörer kurz gepuffert, damit es bei Funkstörungen nicht aussetzt → typische Verzögerung bei
gängigen Kopfhörern deutlich über 100 ms (oft 150–300 ms); Kabel praktisch ohne Verzögerung. Bei Videos gleicht
das Abspielgerät die gemeldete Verzögerung aus (Bild wird passend verzögert, A/V-Sync); bei Spielen entsteht der
Ton erst durch die Eingabe → kein Ausgleich möglich. Abhilfe: Spiel-/Low-Latency-Modus mancher Kopfhörer,
Gaming-Headsets mit eigenem Funk-Stick, Kabel."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stil import *
import stil
import math

stil.AUSSPRACHE_WORT["Bluetooth"] = "Bluhtuhs"  # sonst deutsch „Blu-e-to-oth“
say.__defaults__ = (0.82,)
LABEL = "RATE MAL"
COUNT = 3.0

VOICE = timeline([
    "Du drückst ab.",
    "Und der Knall kommt zu spät?",
    "Woran liegt das?",
    ("Handy, Kopfhörer oder Spiel? Rate mit!", 0.2),
    ("Es sind die Kopfhörer.", COUNT),
    "Genauer gesagt liegt es am Funk.",
    "Der Ton wird zusammengepackt und verschickt.",
    "Die Kopfhörer sammeln ihn kurz, damit nichts ruckelt.",
    "Das dauert oft mehr als eine Zehntelsekunde.",
    ("Und warum passt es bei Videos?", 0.35),
    "Da hält das Handy einfach das Bild zurück.",
    "Beim Zocken geht das nicht.",
    "Der Ton entsteht erst, wenn du drückst.",
    ("Was hilft?", 0.35),
    "Ein Spielmodus, falls deine Kopfhörer einen haben.",
    "Oder einfach ein Kabel.",
    ("Team Kabel oder Team Bluetooth?", 0.3),
    "Ab in die Kommentare.",
])
WORDS = word_timings(VOICE)
END = VOICE[-1][0] + say(VOICE[-1][1])[1] + 0.7
CD0 = VOICE[3][0] + say(VOICE[3][1])[1] + 0.05
PAUSE = (CD0 - 0.06, VOICE[4][0] + 0.01)

T1 = VOICE[4][0] - 0.12
T2 = VOICE[9][0] - 0.15
T3 = VOICE[13][0] - 0.15


def _pick(q, i, kind="video"):
    return {h["id"]: h for h in stock_search(q, kind, n=12, lang="en")}[i]


CLIP_PHONE = Clip(stock_get(_pick("gamer", 26619)), start=0.5)          # Handy mit Controller, Rennspiel (2019)
CLIP_GAMER = Clip(stock_get(_pick("gamer", 69856)), start=0.5)          # Spieler mit Headset am PC (2021)
CLIP_PAD = Clip(stock_get(_pick("video game", 64597)), start=0.5)       # Hände am Controller (2021)
CLIP_JACK = Clip(stock_get(_pick("headphones", 2289)), start=0.5)       # Klinkenstecker (2016)

E = {k: at(WORDS, k) for k in ["Knall", "Handy,", "Kopfhörer", "Spiel?", "Rate", "Funk.", "zusammengepackt",
                               "sammeln", "ruckelt.", "Zehntelsekunde.", "Videos?", "Bild", "Zocken",
                               "entsteht", "Spielmodus,", "Kabel.", "Kommentare."]}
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


def cross(d, cx, cy, s, col, a):
    c = mix(BG, col, a); r = int(20 * s)
    d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=c, width=int(9 * s))
    d.line([(cx - r, cy + r), (cx + r, cy - r)], fill=c, width=int(9 * s))


def lag_bar(d, t):
    """Hook-Grafik ab Frame 0: Klick (Bild) vs. Knall (Ton) mit sichtbarem Abstand."""
    d.rounded_rectangle([110, 290, 970, 470], radius=30, fill=PANEL, outline=CY, width=4)
    d.text((160, 340), "BILD", font=font(MONO, 36), fill=GR, anchor="lm")
    d.text((160, 420), "TON", font=font(MONO, 36), fill=GR, anchor="lm")
    x0, x1 = 290, 920
    d.line([(x0, 340), (x1, 340)], fill=mix(BG, GR, 0.5), width=4)
    d.line([(x0, 420), (x1, 420)], fill=mix(BG, GR, 0.5), width=4)
    xa = x0 + 140
    d.ellipse([xa - 22, 318, xa + 22, 362], fill=CY)
    ph = (t % 1.6) / 1.6
    xb = xa + int(260 * min(1, ph * 2.2))
    d.ellipse([xb - 22, 398, xb + 22, 442], fill=SUB_HL)
    d.line([(xa, 372), (xa, 388)], fill=WH, width=3)
    if ph * 2.2 >= 1:
        d.text(((xa + xb) // 2, 380), "zu spät", font=font(SEMI, 32), fill=RD, anchor="mm")


OPTS = [("Handy,", "A", "HANDY"), ("Kopfhörer", "B", "KOPFHÖRER"), ("Spiel?", "C", "SPIEL")]


def option(d, i, k):
    if k <= 0:
        return
    a = min(1, k); y = 690 + i * 140; dx = int(40 * (1 - a))
    d.rounded_rectangle([150 + dx, y, 930, y + 120], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, CY, a), width=4)
    d.ellipse([172 + dx, y + 17, 258 + dx, y + 103], fill=mix(BG, CY, a))
    d.text((215 + dx, y + 60), OPTS[i][1], font=font(BLACK, 50), fill=BG, anchor="mm")
    d.text((290 + dx, y + 62), OPTS[i][2], font=font(BLACK, 58), fill=mix(BG, WH, a), anchor="lm")


def s1(t):  # Hook + Raten + Countdown (Grafik + Frage ab Frame 0)
    img = stock_bg(CLIP_PHONE, t, dim=0.62)
    img = punch(img, t)
    d = ImageDraw.Draw(img); header(d, LABEL)
    lag_bar(d, t)
    d.text((W // 2, 570), "TON ZU SPÄT?", font=font(BLACK, 84), fill=WH, anchor="mm")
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


def packet(d, x, y, s, col, a):
    c = mix(BG, col, a)
    d.rounded_rectangle([x - 34 * s, y - 24 * s, x + 34 * s, y + 24 * s], radius=int(8 * s), fill=c)
    d.line([(x - 34 * s, y - 24 * s), (x, y + 4 * s), (x + 34 * s, y - 24 * s)], fill=mix(BG, PANEL, a), width=max(2, int(4 * s)))


def s2(t0):  # Auflösung B + Funk: packen → funken → sammeln → > 0,1 s
    t = t0 + T1
    img = stock_bg(CLIP_GAMER, t0, dim=0.76); d = ImageDraw.Draw(img); header(d, LABEL)
    k = pop(t, VOICE[4][0] - 0.05)
    if k > 0:
        a = min(1, k); s = 1 + 0.35 * (1 - min(1, k))
        d.rounded_rectangle([W // 2 - int(380 * s), 390 - int(70 * s), W // 2 + int(380 * s), 390 + int(70 * s)],
                            radius=24, fill=mix(BG, CY, a))
        d.text((W // 2, 390), "B: KOPFHÖRER", font=font(BLACK, int(72 * s)), fill=BG, anchor="mm")
    big(d, 530, "genauer: der Funk", 66, WH, pop(t, E["Funk."] - 0.3))
    # Kette: Handy → Pakete → Kopfhörer-Puffer
    kc = pop(t, E["zusammengepackt"] - 0.2)
    if kc > 0:
        a = min(1, kc)
        d.rounded_rectangle([90, 620, 990, 900], radius=28, fill=mix(BG, PANEL, a), outline=mix(BG, CY, a * 0.8), width=4)
        # Handy links
        d.rounded_rectangle([140, 660, 230, 820], radius=14, outline=mix(BG, WH, a), width=5)
        d.text((185, 865), "Handy", font=font(SEMI, 36), fill=mix(BG, GR, a), anchor="mm")
        # Kopfhörer rechts
        cx, cy = 880, 740
        d.arc([cx - 60, cy - 70, cx + 60, cy + 50], 180, 360, fill=mix(BG, WH, a), width=8)
        d.rounded_rectangle([cx - 72, cy - 10, cx - 42, cy + 50], radius=10, fill=mix(BG, WH, a))
        d.rounded_rectangle([cx + 42, cy - 10, cx + 72, cy + 50], radius=10, fill=mix(BG, WH, a))
        d.text((cx, 865), "Kopfhörer", font=font(SEMI, 36), fill=mix(BG, GR, a), anchor="mm")
        # fliegende Pakete
        for j in range(3):
            ph = ((t - E["zusammengepackt"]) * 0.8 + j / 3) % 1
            x = 270 + int(480 * ph)
            packet(d, x, 740 + int(14 * math.sin(ph * 6.3)), 1.0, SUB_HL, a * (1 - abs(ph - 0.5) * 0.6))
    ks = pop(t, E["sammeln"] - 0.1)
    if ks > 0:  # Puffer füllt sich
        a = min(1, ks)
        fill = min(1, (t - E["sammeln"]) / 1.2)
        d.text((110, 975), "Puffer", font=font(SEMI, 42), fill=mix(BG, GR, a), anchor="ls")
        d.rounded_rectangle([280, 940, 970, 990], radius=25, fill=mix(BG, PANEL, a), outline=mix(BG, GR, a * 0.6), width=3)
        if fill > 0:
            d.rounded_rectangle([280, 940, 280 + max(50, int(690 * fill)), 990], radius=25, fill=mix(BG, CY, a))
    kz = pop(t, E["Zehntelsekunde."] - 0.4)
    if kz > 0:
        a = min(1, kz)
        d.rounded_rectangle([170, 1060, 910, 1200], radius=30, fill=mix(BG, RD, a))
        d.text((W // 2, 1130), "oft über 0,1 Sek.", font=font(BLACK, 70), fill=BG, anchor="mm")
    return img


def s3(t0):  # Videos vs. Zocken
    t = t0 + T2
    img = stock_bg(CLIP_PAD, t0, dim=0.74); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 380, "UND BEI VIDEOS?", 82, CY, ease(t0 / 0.3))
    kv = pop(t, E["Bild"] - 0.1)
    if kv > 0:
        a = min(1, kv)
        d.rounded_rectangle([90, 470, 990, 670], radius=28, fill=mix(BG, PANEL, a), outline=mix(BG, GN, a * 0.8), width=4)
        check(d, 170, 570, 1.25, GN, a)
        d.text((250, 555), "Video: passt", font=font(BLACK, 56), fill=mix(BG, WH, a), anchor="ls")
        d.text((250, 620), "Handy hält das Bild zurück", font=font(SEMI, 40), fill=mix(BG, GR, a), anchor="ls")
    kz = pop(t, E["Zocken"] - 0.1)
    if kz > 0:
        a = min(1, kz)
        d.rounded_rectangle([90, 710, 990, 910], radius=28, fill=mix(BG, PANEL, a), outline=mix(BG, RD, a * 0.8), width=4)
        cross(d, 170, 810, 1.25, RD, a)
        d.text((250, 795), "Zocken: geht nicht", font=font(BLACK, 56), fill=mix(BG, WH, a), anchor="ls")
        ke = pop(t, E["entsteht"] - 0.1)
        if ke > 0:
            d.text((250, 860), "Ton entsteht erst beim Drücken", font=font(SEMI, 40), fill=mix(BG, GR, min(1, ke)), anchor="ls")
    return img


def s4(t0):  # Abhilfe + Interaktionsfrage
    t = t0 + T3
    img = stock_bg(CLIP_JACK, t0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 370, "WAS HILFT?", 84, GN, pop(t, VOICE[13][0]))
    for i, (key, txt) in enumerate([("Spielmodus,", "Spielmodus (falls vorhanden)"), ("Kabel.", "Kabel")]):
        k = pop(t, E[key] - 0.1)
        if k > 0:
            a = min(1, k); y = 440 + i * 130
            d.rounded_rectangle([90, y, 990, y + 110], radius=55, fill=mix(BG, PANEL, a), outline=mix(BG, GN, a), width=4)
            check(d, 165, y + 55, 1.1, GN, a)
            d.text((230, y + 57), txt, font=font(BLACK, 52), fill=mix(BG, WH, a), anchor="lm")
    for i, (key, txt) in enumerate([("Team", "TEAM KABEL"), ("Team2", "TEAM BLUETOOTH")]):
        k = pop(t, E[key] - 0.05)
        if k > 0:
            a = min(1, k); x0 = 60 + i * 490
            d.rounded_rectangle([x0, 800, x0 + 470, 920], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, SUB_HL, a), width=4)
            d.text((x0 + 235, 862), txt, font=font(BLACK, 48), fill=mix(BG, SUB_HL, a), anchor="mm")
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
        print(stills(SCENES, "/home/claude/bitweise-out/tag22", voice=VOICE))
    else:
        print(build(SCENES, "tag22_bluetooth", seed=22, voice=VOICE, pausen_ok=[PAUSE],
                    typing=[(CD0, 3, COUNT / 3)]))
        write_credits("Tag 22 – Rate mal: Warum kommt der Ton beim Zocken zu spät?")

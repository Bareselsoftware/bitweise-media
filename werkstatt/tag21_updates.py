"""Tag 21 – Mythos-Check: Machen Updates dein Handy langsam? (Format v3 + Mitmach-Einstieg:
A/B/C-Frage in Sek. 0–5, 3-s-Countdown, dann Auflösung; Tempo 0,82, ohne Ton-Akzent).
Fakten (Grundwissen, bewusst vereinfacht): Nach einem System-Update arbeitet das Handy eine Weile im Hintergrund nach
(Android optimiert Apps neu, iOS indexiert Daten neu) → kurzzeitig langsamer/wärmer, Akku leert schneller; nach
etwa ein bis zwei Tagen normal. Neue Systemversionen bringen neue Funktionen, die mehr Rechenleistung brauchen →
auf alten Geräten kann es dauerhaft langsamer werden. Apple hat im Dezember 2017 bestätigt, dass ein iOS-Update
(10.2.1) ältere iPhones mit abgenutztem Akku drosselt, um plötzliches Abschalten zu verhindern („Batterygate“).
Updates trotzdem installieren: Sie schließen Sicherheitslücken."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stil import *
import stil
import math

stil.AUSSPRACHE_WORT["Apple"] = "Äppel"     # sonst deutsch „Apple“ mit a
stil.AUSSPRACHE_WORT["iPhones"] = "Eifohns"  # sonst „Ih-fohnes“
say.__defaults__ = (0.82,)
LABEL = "MYTHOS-CHECK"
COUNT = 3.0

VOICE = timeline([
    "Update gemacht.",
    "Jetzt ist alles lahm?",
    "Machen Updates dein Handy langsam?",
    ("Ja, nein oder kommt drauf an? Rate mit!", 0.2),
    ("Es kommt drauf an. Meistens ist es nur kurz.", COUNT),
    "Danach räumt dein Handy im Hintergrund auf.",
    "Das kann ein, zwei Tage dauern.",
    "Dann läuft es wieder normal.",
    ("Und alte Handys?", 0.35),
    "Neue Funktionen brauchen mehr Leistung.",
    "Apple hat zugegeben: Alte iPhones mit schwachem Akku wurden gebremst.",
    "Damit sich das Handy nicht plötzlich abschaltet.",
    ("Updates trotzdem installieren!", 0.35),
    "Sie stopfen Sicherheitslücken.",
    ("Sofort oder später?", 0.3),
    ("Team Sofort oder Team Später?", 0.25),
    "Ab in die Kommentare.",
])
WORDS = word_timings(VOICE)
END = VOICE[-1][0] + say(VOICE[-1][1])[1] + 0.7
CD0 = VOICE[3][0] + say(VOICE[3][1])[1] + 0.05
PAUSE = (CD0 - 0.06, VOICE[4][0] + 0.01)

T1 = VOICE[4][0] - 0.12
T2 = VOICE[8][0] - 0.15
T3 = VOICE[12][0] - 0.15


def _pick(q, i, kind="video"):
    return {h["id"]: h for h in stock_search(q, kind, n=12, lang="en")}[i]


CLIP_FRUST = Clip(stock_get(_pick("smartphone loading", 42408)), start=1.0)  # Mann schaut genervt aufs Handy (2020)
CLIP_CLOSE = Clip(stock_get(_pick("smartphone hand", 3172)), start=0.5)      # Handy-Nahaufnahme (2016)
CLIP_TYPE = Clip(stock_get(_pick("smartphone loading", 9490)), start=0.5)    # Hände tippen aufs Handy (2017)
CLIP_HANDS = Clip(stock_get(_pick("smartphone loading", 38084)), start=0.5)  # Frau hält Handy (2020)

E = {k: at(WORDS, k) for k in ["lahm?", "Ja,", "nein", "kommt", "Rate", "Meistens", "Hintergrund", "Tage",
                               "normal.", "Funktionen", "Apple", "gebremst.", "plötzlich",
                               "installieren!", "Sicherheitslücken.", "Sofort", "Kommentare."]}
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


def snail(d, cx, cy, s, col, a):
    """Schnecken-Symbol (langsam): Haus als Spirale + Körper."""
    c = mix(BG, col, a)
    d.rounded_rectangle([cx - int(55 * s), cy + int(8 * s), cx + int(60 * s), cy + int(28 * s)], radius=int(10 * s), fill=c)
    d.ellipse([cx - int(38 * s), cy - int(40 * s), cx + int(30 * s), cy + int(20 * s)], outline=c, width=max(3, int(8 * s)))
    d.ellipse([cx - int(18 * s), cy - int(20 * s), cx + int(10 * s), cy + int(4 * s)], outline=c, width=max(3, int(6 * s)))
    d.line([(cx + int(48 * s), cy + int(10 * s)), (cx + int(58 * s), cy - int(22 * s))], fill=c, width=max(2, int(5 * s)))


def update_box(d, t):
    """Update-Fortschritt (ab Frame 0 bei 100 %) – Hook-Grafik oben."""
    d.rounded_rectangle([140, 300, 940, 440], radius=30, fill=PANEL, outline=CY, width=4)
    d.text((190, 345), "SYSTEM-UPDATE", font=font(MONO, 38), fill=GR, anchor="lm")
    d.text((890, 345), "100 %", font=font(BLACK, 44), fill=GN, anchor="rm")
    d.rounded_rectangle([190, 385, 890, 410], radius=12, fill=mix(BG, GR, 0.3))
    d.rounded_rectangle([190, 385, 890, 410], radius=12, fill=GN)


OPTS = [("Ja,", "A", "JA"), ("nein", "B", "NEIN"), ("kommt", "C", "KOMMT DRAUF AN")]


def option(d, i, k):
    if k <= 0:
        return
    a = min(1, k); y = 690 + i * 140; dx = int(40 * (1 - a))
    d.rounded_rectangle([150 + dx, y, 930, y + 120], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, CY, a), width=4)
    d.ellipse([172 + dx, y + 17, 258 + dx, y + 103], fill=mix(BG, CY, a))
    d.text((215 + dx, y + 60), OPTS[i][1], font=font(BLACK, 50), fill=BG, anchor="mm")
    d.text((290 + dx, y + 62), OPTS[i][2], font=font(BLACK, 58), fill=mix(BG, WH, a), anchor="lm")


def s1(t):  # Hook + Raten + Countdown (Update-Box + Frage stehen ab Frame 0)
    img = stock_bg(CLIP_FRUST, t, dim=0.62)
    img = punch(img, t)
    d = ImageDraw.Draw(img); header(d, LABEL)
    update_box(d, t)
    d.text((W // 2 - 55, 560), "JETZT ALLES LAHM?", font=font(BLACK, 76), fill=WH, anchor="mm")
    ks = pop(t, E["lahm?"] - 0.1)
    if ks > 0:
        snail(d, 950, 560, 0.85, RD, min(1, ks))
    for i, (w, _, _) in enumerate(OPTS):
        option(d, i, pop(t, E[w] - 0.08))
    if t >= CD0 - 0.05:
        n = 3 - int((t - CD0) / (COUNT / 3))
        if n >= 1:
            ph = ((t - CD0) % (COUNT / 3)) / (COUNT / 3)
            r = 80
            cy = 1205
            d.ellipse([W // 2 - r, cy - r, W // 2 + r, cy + r], outline=mix(BG, SUB_HL, 0.35), width=10)
            d.arc([W // 2 - r, cy - r, W // 2 + r, cy + r], -90, -90 + 360 * (1 - ph), fill=SUB_HL, width=10)
            sz = int(110 * (1 + 0.25 * (1 - ease(ph / 0.25))))
            d.text((W // 2, cy), str(n), font=font(BLACK, sz), fill=SUB_HL, anchor="mm")
    elif t >= E["Rate"] - 0.05:
        k = pop(t, E["Rate"] - 0.05)
        d.text((W // 2, 1205), "RATE MIT!", font=font(BLACK, 80), fill=mix(BG, SUB_HL, min(1, k)), anchor="mm")
    return img


def card(d, y, k, mark, col, title, sub):
    if k <= 0:
        return
    kk = min(1, k)
    d.rounded_rectangle([90, y, 990, y + 175], radius=28, fill=mix(BG, PANEL, kk), outline=mix(BG, col, kk * 0.8), width=4)
    mark(d, 170, y + 88, 1.25, col, kk)
    d.text((250 + int(30 * (1 - kk)), y + 85), title, font=font(BLACK, 56), fill=mix(BG, WH, kk), anchor="ls")
    d.text((250, y + 140), sub, font=font(SEMI, 40), fill=mix(BG, GR, kk), anchor="ls")


def gear(d, cx, cy, r, ang, col, a):
    c = mix(BG, col, a)
    for i in range(8):
        th = ang + i * math.pi / 4
        x, y = cx + math.cos(th) * r * 1.05, cy + math.sin(th) * r * 1.05
        d.ellipse([x - r * 0.28, y - r * 0.28, x + r * 0.28, y + r * 0.28], fill=c)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    d.ellipse([cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42], fill=mix(BG, PANEL, a))


def s2(t0):  # Auflösung: C + kurzzeitig langsamer (Hintergrund), 1–2 Tage
    t = t0 + T1
    img = stock_bg(CLIP_CLOSE, t0, dim=0.74); d = ImageDraw.Draw(img); header(d, LABEL)
    k = pop(t, VOICE[4][0] - 0.05)
    if k > 0:  # Stempel C
        a = min(1, k); s = 1 + 0.35 * (1 - min(1, k))
        d.rounded_rectangle([W // 2 - int(430 * s), 390 - int(70 * s), W // 2 + int(430 * s), 390 + int(70 * s)],
                            radius=24, fill=mix(BG, CY, a))
        d.text((W // 2, 390), "C: KOMMT DRAUF AN", font=font(BLACK, int(66 * s)), fill=BG, anchor="mm")
    big(d, 530, "meistens nur kurz", 66, WH, pop(t, E["Meistens"] - 0.1))
    kh = pop(t, E["Hintergrund"] - 0.3)
    if kh > 0:
        a = min(1, kh)
        d.rounded_rectangle([90, 630, 990, 830], radius=28, fill=mix(BG, PANEL, a), outline=mix(BG, CY, a * 0.8), width=4)
        gear(d, 190, 730, 46, (t - E["Hintergrund"]) * 2.5, CY, a)
        d.text((280, 715), "Räumt im Hintergrund auf", font=font(BLACK, 50), fill=mix(BG, WH, a), anchor="ls")
        d.text((280, 780), "Apps & Daten werden angepasst", font=font(SEMI, 40), fill=mix(BG, GR, a), anchor="ls")
    kt = pop(t, E["Tage"] - 0.25)
    if kt > 0:  # Zeitleiste: Tag 1 – Tag 2 – normal
        a = min(1, kt)
        x0, x1, y = 150, 930, 980
        prog = max(0.0, min(1.0, (t - E["Tage"] + 0.25) / max(0.5, E["normal."] - E["Tage"] + 0.25)))
        d.rounded_rectangle([x0, y - 12, x1, y + 12], radius=12, fill=mix(BG, PANEL, a))
        d.rounded_rectangle([x0, y - 12, x0 + max(24, int((x1 - x0) * prog)), y + 12], radius=12,
                            fill=mix(BG, mix(RD, GN, prog), a))
        for frac, lab in [(0.0, "Update"), (0.33, "Tag 1"), (0.66, "Tag 2")]:
            x = int(x0 + (x1 - x0) * frac)
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=mix(BG, WH, a))
            d.text((x, y + 60), lab, font=font(SEMI, 40), fill=mix(BG, GR, a), anchor="mm")
        kn = pop(t, E["normal."] - 0.2)
        if kn > 0:
            check(d, x1 - 10, y, 1.3, GN, min(1, kn))
            d.text((x1, y + 60), "normal", font=font(BLACK, 44), fill=mix(BG, GN, min(1, kn)), anchor="rm")
    return img


def s3(t0):  # Alte Handys + Apple 2017
    t = t0 + T2
    img = stock_bg(CLIP_TYPE, t0, dim=0.76); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 380, "UND ALTE HANDYS?", 82, CY, ease(t0 / 0.3))
    card(d, 470, pop(t, E["Funktionen"] - 0.1), snail, RD, "Neues braucht Leistung", "alte Handys werden langsamer")
    ka = pop(t, E["Apple"] - 0.05)
    if ka > 0:
        a = min(1, ka)
        d.rounded_rectangle([90, 700, 990, 1060], radius=28, fill=mix(BG, PANEL, a), outline=mix(BG, SUB_HL, a * 0.8), width=4)
        d.text((140, 770), "APPLE, 2017", font=font(MONO, 44), fill=mix(BG, SUB_HL, a), anchor="ls")
        d.text((140, 860), "Alte iPhones mit", font=font(BLACK, 58), fill=mix(BG, WH, a), anchor="ls")
        d.text((140, 935), "schwachem Akku", font=font(BLACK, 58), fill=mix(BG, WH, a), anchor="ls")
        kg = pop(t, E["gebremst."] - 0.1)
        if kg > 0:
            s = 1 + 0.3 * (1 - min(1, kg))
            d.rounded_rectangle([620 - int(10 * s), 755 - int(40 * s), 940 + int(10 * s), 755 + int(40 * s)],
                                radius=20, fill=mix(BG, RD, min(1, kg)))
            d.text((780, 755), "GEBREMST", font=font(BLACK, int(50 * s)), fill=BG, anchor="mm")
        kp = pop(t, E["plötzlich"] - 0.1)
        if kp > 0:
            d.text((140, 1015), "damit sie sich nicht plötzlich abschalten", font=font(SEMI, 42),
                   fill=mix(BG, GR, min(1, kp)), anchor="ls")
    return img


def s4(t0):  # Trotzdem installieren + Interaktionsfrage
    t = t0 + T3
    img = stock_bg(CLIP_HANDS, t0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 380, "TROTZDEM INSTALLIEREN!", 72, GN, pop(t, VOICE[12][0]))
    ks = pop(t, E["Sicherheitslücken."] - 0.4)
    if ks > 0:
        a = min(1, ks)
        d.rounded_rectangle([90, 450, 990, 560], radius=55, fill=mix(BG, PANEL, a), outline=mix(BG, GN, a), width=4)
        check(d, 165, 505, 1.1, GN, a)
        d.text((230, 507), "stopft Sicherheitslücken", font=font(BLACK, 54), fill=mix(BG, WH, a), anchor="lm")
    kq = pop(t, VOICE[14][0])
    big(d, 700, "Sofort updaten", 84, WH, kq)
    big(d, 800, "oder später?", 84, WH, kq)
    for i, (key, txt) in enumerate([("Team", "TEAM SOFORT"), ("Team2", "TEAM SPÄTER")]):
        k = pop(t, E[key] - 0.05)
        if k > 0:
            a = min(1, k); x0 = 90 + i * 460
            d.rounded_rectangle([x0, 900, x0 + 440, 1020], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, SUB_HL, a), width=4)
            d.text((x0 + 220, 962), txt, font=font(BLACK, 50), fill=mix(BG, SUB_HL, a), anchor="mm")
    kc = pop(t, E["Kommentare."] - 0.6)
    if kc > 0:
        d.text((W // 2, 1100), "Ab in die Kommentare!", font=font(BLACK, 56), fill=mix(BG, WH, min(1, kc)), anchor="mm")
    kf = pop(t, END - 1.0)
    if kf > 0:
        d.text((W // 2, 1230), "Folgen = morgen schlauer", font=font(BLACK, 54), fill=mix(BG, CY, min(1, kf)), anchor="mm")
    return img


SCENES = [("s1", s1, T1), ("s2", s2, T2 - T1), ("s3", s3, T3 - T2), ("s4", s4, END - T3)]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for st, txt in VOICE:
            print(f"{st:5.2f}–{st + say(txt)[1]:5.2f}  {txt}")
        print("END", END, "CD0", CD0)
        print(stills(SCENES, "/home/claude/bitweise-out/tag21", voice=VOICE))
    else:
        print(build(SCENES, "tag21_updates", seed=21, voice=VOICE, pausen_ok=[PAUSE],
                    typing=[(CD0, 3, COUNT / 3)]))
        write_credits("Tag 21 – Mythos-Check: Machen Updates dein Handy langsam?")

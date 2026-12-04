"""Tag 25 – Mythos-Check / Rate mal: „Alle akzeptieren?“ – Was erlaubst du beim Cookie-Banner?
(Format v3 + Mitmach-Einstieg: A/B/C-Frage in Sek. 0–5, 3-s-Countdown, dann Auflösung; Tempo 0,82, ohne Ton-Akzent).
Fakten (Grundwissen, bewusst vereinfacht): Cookies = kleine Datensätze, die eine Webseite im Browser speichert.
Technisch notwendige Cookies (angemeldet bleiben, Warenkorb) dürfen ohne Einwilligung gesetzt werden (§ 25 TDDDG);
für alles andere – v. a. Werbe-/Tracking-Cookies von Drittanbietern – braucht es die Einwilligung. „Alle akzeptieren“
erlaubt also auch Werbefirmen, dich über viele Seiten hinweg wiederzuerkennen und ein Interessenprofil für Werbung zu
bilden. „Ablehnen“/„Nur notwendige“: Die Seite funktioniert in aller Regel trotzdem (Ausnahme z. B. „Pur-Abo“-Seiten,
darum „meistens“). Cookies sind keine Programme und machen das Handy nicht spürbar langsamer → A falsch, C falsch."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stil import *
import stil
import math

stil.AUSSPRACHE_WORT["Cookies"] = "Kuckies"
say.__defaults__ = (0.82,)
LABEL = "MYTHOS-CHECK"
COUNT = 3.0

VOICE = timeline([
    "Alle akzeptieren?",
    "Klick, und das Banner ist weg.",
    "Aber was hast du damit eigentlich erlaubt?",
    ("Langsameres Handy, Werbung folgt dir oder gar nichts? Rate mit!", 0.2),
    ("Es ist B.", COUNT),
    "Cookies sind kleine Notizen, die eine Webseite in deinem Browser speichert.",
    "Manche brauchst du wirklich.",
    "Zum Beispiel, damit du angemeldet bleibst.",
    ("Andere kommen von Werbefirmen.", 0.3),
    "Die erkennen dich auf vielen Seiten wieder.",
    "So entsteht ein Profil deiner Interessen.",
    ("Klick lieber auf Ablehnen.", 0.35),
    "Die Seite funktioniert meistens trotzdem.",
    ("Team Alle akzeptieren oder Team Ablehnen?", 0.35),
    "Ab in die Kommentare.",
])
WORDS = word_timings(VOICE)
END = VOICE[-1][0] + say(VOICE[-1][1])[1] + 0.8
CD0 = VOICE[3][0] + say(VOICE[3][1])[1] + 0.05
PAUSE = (CD0 - 0.06, VOICE[4][0] + 0.01)

T1 = VOICE[4][0] - 0.12
T2 = VOICE[8][0] - 0.15
T3 = VOICE[11][0] - 0.15
T4 = VOICE[13][0] - 0.15


def _pick(q, i, kind="video"):
    return {h["id"]: h for h in stock_search(q, kind, n=12, lang="en")}[i]


CLIP_CLICK = Clip(stock_get(_pick("laptop browsing", 4941)), start=0.5)     # Cursor klickt „search“ (2016)
CLIP_PHONE = Clip(stock_get(_pick("smartphone browsing", 103)), start=0.5)  # Finger tippt aufs Handy (2015)
CLIP_KEYS = Clip(stock_get(_pick("laptop browsing", 10822)), start=0.5)     # Tastatur (2017)
CLIP_DESK = Clip(stock_get(_pick("online shopping laptop", 2988)), start=0.5)  # Hände am Schreibtisch (2016)

E = {k: at(WORDS, k) for k in ["Klick,", "weg.", "erlaubt?", "Langsameres", "gar", "Rate", "Notizen,", "Browser",
                               "brauchst", "angemeldet", "bleibst.", "Werbefirmen.", "vielen", "Profil",
                               "Interessen.", "Ablehnen.", "trotzdem.", "Kommentare."]}
E["Werbung"] = at(WORDS, "Werbung")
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


def cursor(d, x, y, a, press=0.0):
    s = 1 - 0.15 * press
    pts = [(0, 0), (0, 70), (18, 54), (32, 84), (44, 78), (30, 49), (54, 49)]
    d.polygon([(x + px * s, y + py * s) for px, py in pts], fill=mix(BG, WH, a), outline=mix(BG, BG, a))


OPTS = [("Langsameres", "A", "HANDY LANGSAMER"), ("Werbung", "B", "WERBUNG FOLGT DIR"), ("gar", "C", "GAR NICHTS")]


def option(d, i, k):
    if k <= 0:
        return
    a = min(1, k); y = 690 + i * 140; dx = int(40 * (1 - a))
    d.rounded_rectangle([110 + dx, y, 970, y + 120], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, CY, a), width=4)
    d.ellipse([132 + dx, y + 17, 218 + dx, y + 103], fill=mix(BG, CY, a))
    d.text((175 + dx, y + 60), OPTS[i][1], font=font(BLACK, 50), fill=BG, anchor="mm")
    d.text((250 + dx, y + 62), OPTS[i][2], font=font(BLACK, 54), fill=mix(BG, WH, a), anchor="lm")


def s1(t):  # Hook + Banner + Raten + Countdown (Hook-Zeile ab Frame 0)
    img = stock_bg(CLIP_CLICK, t, dim=0.62)
    img = punch(img, t)
    d = ImageDraw.Draw(img); header(d, LABEL)
    d.text((W // 2, 330), "ALLE AKZEPTIEREN?", font=font(BLACK, 80), fill=WH, anchor="mm")
    gone = pop(t, E["weg."] - 0.05)
    if gone < 1:  # Cookie-Banner, das nach dem Klick verschwindet
        a = 1 - min(1, gone); y0 = 430 + int(60 * min(1, gone))
        d.rounded_rectangle([130, y0, 950, y0 + 230], radius=26, fill=mix(BG, PANEL, a), outline=mix(BG, GR, a), width=3)
        d.text((170, y0 + 50), "Wir verwenden Cookies", font=font(SEMI, 42), fill=mix(BG, WH, a), anchor="lm")
        d.rounded_rectangle([170, y0 + 110, 600, y0 + 190], radius=40, fill=mix(BG, GN, a))
        d.text((385, y0 + 150), "Alle akzeptieren", font=font(BLACK, 40), fill=mix(BG, BG, a), anchor="mm")
        d.rounded_rectangle([630, y0 + 110, 910, y0 + 190], radius=40, outline=mix(BG, GR, a), width=3)
        d.text((770, y0 + 150), "Ablehnen", font=font(SEMI, 38), fill=mix(BG, GR, a), anchor="mm")
        kc = pop(t, E["Klick,"] - 0.5, d=0.5)
        if kc > 0:
            m = ease(min(1, kc))
            cx = int(800 - 370 * m); cy = int(y0 + 280 - 130 * m)
            press = max(0.0, 1 - abs(t - E["Klick,"]) / 0.15)
            cursor(d, cx, cy, a, press)
    ke = pop(t, E["erlaubt?"] - 0.1)
    if ke > 0:
        d.text((W // 2, 560), "WAS HAST DU ERLAUBT?", font=font(BLACK, 62), fill=mix(BG, CY, min(1, ke)), anchor="mm")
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


def s2(t0):  # Auflösung B + was Cookies sind + notwendige Cookies
    t = t0 + T1
    img = stock_bg(CLIP_PHONE, t0, dim=0.78); d = ImageDraw.Draw(img); header(d, LABEL)
    k = pop(t, VOICE[4][0] - 0.05)
    if k > 0:
        a = min(1, k); s = 1 + 0.35 * (1 - min(1, k))
        d.rounded_rectangle([W // 2 - int(420 * s), 380 - int(70 * s), W // 2 + int(420 * s), 380 + int(70 * s)],
                            radius=24, fill=mix(BG, GN, a))
        d.text((W // 2, 380), "B: WERBUNG FOLGT DIR", font=font(BLACK, int(66 * s)), fill=BG, anchor="mm")
    kn = pop(t, E["Notizen,"] - 0.2)
    if kn > 0:  # Notizzettel im Browserfenster
        a = min(1, kn); x0, y0 = 180, 520
        d.rounded_rectangle([x0, y0, 900, y0 + 330], radius=22, fill=mix(BG, PANEL, a), outline=mix(BG, CY, a), width=4)
        d.rectangle([x0 + 4, y0 + 4, 896, y0 + 56], fill=mix(BG, (30, 38, 48), a))
        for j, c in enumerate((RD, SUB_HL, GN)):
            d.ellipse([x0 + 24 + j * 40, y0 + 18, x0 + 48 + j * 40, y0 + 42], fill=mix(BG, c, a))
        kb = pop(t, E["Browser"] - 0.1)
        d.text((x0 + 170, y0 + 30), "Browser", font=font(SEMI, 34), fill=mix(BG, GR, a * min(1, max(kb, 0.3))), anchor="lm")
        wob = 4 * math.sin((t - E["Notizen,"]) * 5)
        d.rounded_rectangle([x0 + 50, y0 + 100 + wob, x0 + 330, y0 + 290 + wob], radius=10, fill=mix(BG, SUB_HL, a))
        for j in range(3):
            d.line([(x0 + 80, y0 + 150 + j * 40 + wob), (x0 + 300 - j * 40, y0 + 150 + j * 40 + wob)], fill=mix(BG, BG, a), width=8)
        d.text((x0 + 380, y0 + 195), "Cookie =", font=font(BLACK, 48), fill=mix(BG, WH, a), anchor="lm")
        d.text((x0 + 380, y0 + 255), "kleine Notiz", font=font(SEMI, 42), fill=mix(BG, CY, a), anchor="lm")
    for i, (key, txt) in enumerate([("angemeldet", "angemeldet bleiben"), ("bleibst.", "Warenkorb")]):
        kk = pop(t, E[key] - 0.1)
        if kk > 0:
            a = min(1, kk); y = 920 + i * 140
            d.rounded_rectangle([180, y, 900, y + 115], radius=30, fill=mix(BG, PANEL, a), outline=mix(BG, GN, a), width=4)
            d.text((240, y + 58), "✓", font=font(BLACK, 60), fill=mix(BG, GN, a), anchor="mm")
            d.text((300, y + 60), txt, font=font(BLACK, 54), fill=mix(BG, WH, a), anchor="lm")
    kb = pop(t, E["brauchst"] - 0.1)
    if kb > 0 and t < E["angemeldet"] - 0.1:
        d.text((W // 2, 1000), "NÖTIG", font=font(BLACK, 70), fill=mix(BG, GN, min(1, kb)), anchor="mm")
    return img


def s3(t0):  # Werbefirmen erkennen dich auf vielen Seiten → Profil
    t = t0 + T2
    img = stock_bg(CLIP_KEYS, t0, dim=0.78); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 380, "WERBEFIRMEN", 96, RD, pop(t, E["Werbefirmen."] - 0.3))
    hub = (W // 2, 620)
    kh = pop(t, E["Werbefirmen."] - 0.1)
    if kh > 0:  # „Auge“ der Werbefirma
        a = min(1, kh); x, y = hub
        d.ellipse([x - 90, y - 50, x + 90, y + 50], outline=mix(BG, RD, a), width=8)
        d.ellipse([x - 32, y - 32, x + 32, y + 32], fill=mix(BG, RD, a))
    sites = [(200, 860, "Shop"), (W // 2, 900, "News"), (880, 860, "Reisen")]
    for i, (x, y, name) in enumerate(sites):
        ks = pop(t, E["vielen"] - 0.25 + i * 0.18)
        if ks > 0:
            a = min(1, ks)
            pulse = ((t - E["vielen"]) * 1.4 + i / 3) % 1
            d.line([(x, y - 60), hub], fill=mix(BG, RD, a * (0.4 + 0.6 * (1 - pulse))), width=5)
            d.rounded_rectangle([x - 120, y - 60, x + 120, y + 60], radius=20, fill=mix(BG, PANEL, a), outline=mix(BG, WH, a), width=3)
            d.text((x, y), name, font=font(BLACK, 46), fill=mix(BG, WH, a), anchor="mm")
    kp = pop(t, E["Profil"] - 0.15)
    if kp > 0:  # Profilkarte
        a = min(1, kp)
        d.rounded_rectangle([170, 1010, 910, 1250], radius=26, fill=mix(BG, PANEL, a), outline=mix(BG, SUB_HL, a), width=4)
        d.text((W // 2, 1060), "DEIN PROFIL", font=font(MONO, 40), fill=mix(BG, SUB_HL, a), anchor="mm")
        for j, tag in enumerate(["Schuhe", "Urlaub", "Handys"]):
            kt = pop(t, E["Interessen."] - 0.1 + j * 0.2)
            if kt > 0:
                b = min(1, kt); x = 210 + j * 230
                d.rounded_rectangle([x, 1120, x + 200, 1200], radius=40, fill=mix(BG, CY, b))
                d.text((x + 100, 1160), tag, font=font(BLACK, 40), fill=BG, anchor="mm")
    return img


def s4(t0):  # Tipp: Ablehnen
    t = t0 + T3
    img = stock_bg(CLIP_CLICK, t0 + 3.0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 420, "MEIN TIPP", 90, CY, pop(t, VOICE[11][0] - 0.05))
    ka = pop(t, E["Ablehnen."] - 0.15)
    if ka > 0:
        a = min(1, ka); g = 0.5 + 0.5 * math.sin((t - E["Ablehnen."]) * 6)
        d.rounded_rectangle([190, 560, 890, 700], radius=70, fill=mix(BG, GN, a), outline=mix(BG, WH, a * g), width=6)
        d.text((W // 2, 630), "ABLEHNEN", font=font(BLACK, 76), fill=BG, anchor="mm")
        d.text((W // 2, 760), "oder „Nur notwendige“", font=font(SEMI, 46), fill=mix(BG, GR, a), anchor="mm")
    kt = pop(t, E["trotzdem."] - 0.5)
    if kt > 0:
        a = min(1, kt)
        d.rounded_rectangle([150, 880, 930, 1010], radius=30, fill=mix(BG, PANEL, a), outline=mix(BG, GN, a), width=4)
        d.text((W // 2, 945), "Seite läuft meist trotzdem ✓", font=font(BLACK, 50), fill=mix(BG, WH, a), anchor="mm")
    return img


def s5(t0):  # Interaktionsfrage
    t = t0 + T4
    img = stock_bg(CLIP_DESK, t0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 420, "UND DU?", 90, CY, pop(t, VOICE[13][0]))
    for i, (key, txt) in enumerate([("Team", "TEAM ALLE AKZEPTIEREN"), ("Team2", "TEAM ABLEHNEN")]):
        k = pop(t, E[key] - 0.05)
        if k > 0:
            a = min(1, k); y = 560 + i * 160
            d.rounded_rectangle([100, y, 980, y + 130], radius=65, fill=mix(BG, PANEL, a), outline=mix(BG, SUB_HL, a), width=4)
            d.text((W // 2, y + 66), txt, font=font(BLACK, 54), fill=mix(BG, SUB_HL, a), anchor="mm")
    kc = pop(t, E["Kommentare."] - 0.6)
    if kc > 0:
        d.text((W // 2, 1000), "Ab in die Kommentare!", font=font(BLACK, 56), fill=mix(BG, WH, min(1, kc)), anchor="mm")
    kf = pop(t, END - 1.0)
    if kf > 0:
        d.text((W // 2, 1180), "Folgen = morgen schlauer", font=font(BLACK, 54), fill=mix(BG, CY, min(1, kf)), anchor="mm")
    return img


SCENES = [("s1", s1, T1), ("s2", s2, T2 - T1), ("s3", s3, T3 - T2), ("s4", s4, T4 - T3), ("s5", s5, END - T4)]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for st, txt in VOICE:
            print(f"{st:5.2f}–{st + say(txt)[1]:5.2f}  {txt}")
        print("END", END, "CD0", CD0)
        print(stills(SCENES, "/home/claude/bitweise-out/tag25", voice=VOICE))
    else:
        print(build(SCENES, "tag25_cookies", seed=25, voice=VOICE, pausen_ok=[PAUSE],
                    typing=[(CD0, 3, COUNT / 3)]))
        write_credits("Tag 25 – Mythos-Check: Was erlaubst du mit „Alle akzeptieren“?")

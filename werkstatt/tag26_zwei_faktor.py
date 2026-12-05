"""Tag 26 – Rate mal / Alltags-Trick: „Dein Passwort ist geklaut. Und trotzdem kommt keiner rein?“ – 2-Faktor-Anmeldung
(Format v3 + Mitmach-Einstieg: A/B/C-Frage in Sek. 0–5, 3-s-Countdown, dann Auflösung; Tempo 0,82, ohne Ton-Akzent).
Fakten (Grundwissen, bewusst vereinfacht): Bei der Zwei-Faktor-Anmeldung (2FA) braucht ein Login neben dem Passwort
einen zweiten Nachweis – meist einen Einmal-Code aus einer Authenticator-App oder per SMS bzw. eine Bestätigung auf dem
Handy. Wer nur das (z. B. per Phishing oder Datenleck) erbeutete Passwort hat, kommt damit allein nicht ins Konto.
Ein längeres Passwort hilft gegen Erraten, aber nicht, wenn es schon geklaut ist; ein Virenscanner schützt kein
Online-Konto vor Logins von fremden Geräten → A, C falsch. Einschalten meist in den Konto-Einstellungen unter
„Sicherheit“. E-Mail zuerst: Über das E-Mail-Postfach lassen sich die Passwörter fast aller anderen Konten zurücksetzen.
Den Code nie weitergeben – Betrüger fragen gezielt danach („Ich hab dir aus Versehen einen Code geschickt …“)."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stil import *
import stil
import math

stil.AUSSPRACHE_WORT["Virenscanner"] = "Virenskänner"
stil.AUSSPRACHE_WORT["Code"] = "Kohd"
say.__defaults__ = (0.82,)
LABEL = "RATE MAL"
COUNT = 3.0

VOICE = timeline([
    "Dein Passwort ist geklaut.",
    "Und trotzdem kommt keiner rein?",
    "Was schützt dich da?",
    ("Langes Passwort, zweiter Schlüssel oder Virenscanner? Rate mit!", 0.2),
    ("Es ist B.", COUNT),
    "Die Zwei-Faktor-Anmeldung.",
    "Nach dem Passwort will die Seite noch einen Code.",
    "Der kommt auf dein Handy.",
    ("Nur mit dem Passwort kommt keiner rein.", 0.3),
    ("Schalte es in den Einstellungen ein.", 0.35),
    "Meistens unter Sicherheit.",
    "Fang mit deiner E-Mail an.",
    "Darüber lassen sich alle anderen Passwörter zurücksetzen.",
    ("Den Code gibst du niemals weiter.", 0.3),
    ("Speicher dir das.", 0.35),
    "Ist es bei dir schon an? Ja oder nein?",
    "Ab in die Kommentare.",
])
WORDS = word_timings(VOICE)
END = VOICE[-1][0] + say(VOICE[-1][1])[1] + 0.8
CD0 = VOICE[3][0] + say(VOICE[3][1])[1] + 0.05
PAUSE = (CD0 - 0.06, VOICE[4][0] + 0.01)

T1 = VOICE[4][0] - 0.12
T2 = VOICE[9][0] - 0.15
T3 = VOICE[14][0] - 0.15


def _pick(q, i, kind="video"):
    return {h["id"]: h for h in stock_search(q, kind, n=12, lang="en")}[i]


CLIP_KEYS = Clip(stock_get(_pick("typing smartphone", 3174)), start=0.5)   # Hände tippen auf Tastatur (2016)
CLIP_TEXT = Clip(stock_get(_pick("smartphone login", 9490)), start=0.5)    # Hände tippen aufs Handy (2017)
CLIP_TAP = Clip(stock_get(_pick("smartphone login", 3176)), start=0.5)     # Finger tippt aufs Handy (2016)
CLIP_DESK = Clip(stock_get(_pick("typing smartphone", 197)), start=0.5)    # Laptop am Schreibtisch (2015)

E = {k: at(WORDS, k) for k in ["geklaut.", "trotzdem", "keiner", "schützt", "Langes", "zweiter", "Virenscanner?",
                               "Rate", "Zwei-Faktor-Anmeldung.", "Code.", "Handy.", "Nur", "rein.",
                               "Einstellungen", "Sicherheit.", "E-Mail", "alle", "zurücksetzen.", "niemals",
                               "Speicher", "Ja", "nein?", "Kommentare."]}
E["Passwort2"] = at(WORDS, "Passwort", 2)


def pop(t, t0, d=0.18):
    x = max(0.0, min(1.0, (t - t0) / d))
    return x * (1 + 0.25 * math.sin(math.pi * x)) if x < 1 else 1.0


def big(d, y, s, size, col, k, dy=30):
    if k <= 0:
        return
    f = font(BLACK, max(8, int(size * (0.7 + 0.3 * min(k, 1.2)))))
    d.text((W // 2, y + int(dy * (1 - min(k, 1)))), s, font=f, fill=mix(BG, col, min(k, 1)), anchor="mm")


def lock(d, cx, cy, s, col, a, open_=0.0):
    """Vorhängeschloss; open_ 0..1 hebt den Bügel an."""
    c = mix(BG, col, a)
    lift = int(26 * s * open_)
    d.arc([cx - 42 * s, cy - 95 * s - lift, cx + 42 * s, cy - 10 * s - lift], 180, 360, fill=c, width=int(14 * s))
    d.line([(cx - 42 * s + 7 * s, cy - 52 * s - lift), (cx - 42 * s + 7 * s, cy - 20 * s)], fill=c, width=int(14 * s))
    d.line([(cx + 42 * s - 7 * s, cy - 52 * s - lift), (cx + 42 * s - 7 * s, cy - 20 * s - lift)], fill=c, width=int(14 * s))
    d.rounded_rectangle([cx - 62 * s, cy - 30 * s, cx + 62 * s, cy + 62 * s], radius=int(14 * s), fill=c)
    d.ellipse([cx - 11 * s, cy + 2 * s, cx + 11 * s, cy + 24 * s], fill=BG)


OPTS = [("Langes", "A", "LANGES PASSWORT"), ("zweiter", "B", "ZWEITER SCHLÜSSEL"), ("Virenscanner?", "C", "VIRENSCANNER")]


def option(d, i, k):
    if k <= 0:
        return
    a = min(1, k); y = 690 + i * 140; dx = int(40 * (1 - a))
    d.rounded_rectangle([110 + dx, y, 970, y + 120], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, CY, a), width=4)
    d.ellipse([132 + dx, y + 17, 218 + dx, y + 103], fill=mix(BG, CY, a))
    d.text((175 + dx, y + 60), OPTS[i][1], font=font(BLACK, 50), fill=BG, anchor="mm")
    d.text((250 + dx, y + 62), OPTS[i][2], font=font(BLACK, 52), fill=mix(BG, WH, a), anchor="lm")


def s1(t):  # Hook (ab Frame 0) + Raten + Countdown
    img = stock_bg(CLIP_KEYS, t, dim=0.62)
    img = punch(img, t)
    d = ImageDraw.Draw(img); header(d, LABEL)
    d.text((W // 2, 330), "PASSWORT GEKLAUT", font=font(BLACK, 82), fill=RD, anchor="mm")
    # Passwortfeld mit Punkten, das „gestohlen“ wird
    a = 1.0
    d.rounded_rectangle([170, 420, 910, 520], radius=22, fill=mix(BG, PANEL, a), outline=mix(BG, RD, a), width=4)
    for j in range(10):
        d.ellipse([215 + j * 62, 455, 245 + j * 62, 485], fill=WH)
    kt = pop(t, E["trotzdem"] - 0.1)
    if kt > 0:
        lock(d, W // 2, 590 - 20, 0.75, GN, min(1, kt))
    ks = pop(t, E["schützt"] - 0.1)
    if ks > 0 and t < E["Langes"] - 0.1:
        big(d, 1000, "WAS SCHÜTZT DICH?", 72, CY, ks)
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


def s2(t0):  # Auflösung B + wie 2FA funktioniert
    t = t0 + T1
    img = stock_bg(CLIP_TEXT, t0, dim=0.78); d = ImageDraw.Draw(img); header(d, LABEL)
    k = pop(t, VOICE[4][0] - 0.05)
    if k > 0:
        a = min(1, k); s = 1 + 0.35 * (1 - min(1, k))
        d.rounded_rectangle([W // 2 - int(430 * s), 370 - int(70 * s), W // 2 + int(430 * s), 370 + int(70 * s)],
                            radius=24, fill=mix(BG, GN, a))
        d.text((W // 2, 370), "B: ZWEITER SCHLÜSSEL", font=font(BLACK, int(62 * s)), fill=BG, anchor="mm")
    kz = pop(t, E["Zwei-Faktor-Anmeldung."] - 0.1)
    if kz > 0:
        d.text((W // 2, 500), "ZWEI-FAKTOR-ANMELDUNG", font=font(BLACK, 58), fill=mix(BG, CY, min(1, kz)), anchor="mm")
    # Schritt 1: Passwort, Schritt 2: Code aufs Handy
    kp = pop(t, E["Passwort2"] - 0.15)
    if kp > 0:
        a = min(1, kp)
        d.rounded_rectangle([110, 600, 500, 780], radius=26, fill=mix(BG, PANEL, a), outline=mix(BG, WH, a), width=4)
        d.text((305, 650), "1", font=font(BLACK, 54), fill=mix(BG, CY, a), anchor="mm")
        d.text((305, 725), "Passwort", font=font(BLACK, 50), fill=mix(BG, WH, a), anchor="mm")
    kc = pop(t, E["Code."] - 0.2)
    if kc > 0:
        a = min(1, kc)
        d.rounded_rectangle([580, 600, 970, 780], radius=26, fill=mix(BG, PANEL, a), outline=mix(BG, SUB_HL, a), width=4)
        d.text((775, 650), "2", font=font(BLACK, 54), fill=mix(BG, SUB_HL, a), anchor="mm")
        d.text((775, 725), "Code", font=font(BLACK, 50), fill=mix(BG, WH, a), anchor="mm")
        d.text((540, 690), "+", font=font(BLACK, 60), fill=mix(BG, WH, a), anchor="mm")
    kh = pop(t, E["Handy."] - 0.15)
    if kh > 0:  # Handy mit Code
        a = min(1, kh); x0, y0 = 380, 830; wob = 5 * math.sin((t - E["Handy."]) * 6)
        d.rounded_rectangle([x0, y0 + wob, x0 + 320, y0 + 300 + wob], radius=34, fill=mix(BG, (20, 26, 34), a),
                            outline=mix(BG, WH, a), width=5)
        d.text((x0 + 160, y0 + 70 + wob), "Dein Code", font=font(SEMI, 36), fill=mix(BG, GR, a), anchor="mm")
        d.text((x0 + 160, y0 + 160 + wob), "483 917", font=font(BLACK, 66), fill=mix(BG, SUB_HL, a), anchor="mm")
    kn = pop(t, E["Nur"] - 0.1)
    if kn > 0:  # Dieb mit nur Passwort → abgewiesen
        a = min(1, kn)
        d.rounded_rectangle([140, 1170, 940, 1280], radius=30, fill=mix(BG, PANEL, a), outline=mix(BG, RD, a), width=4)
        d.text((W // 2, 1226), "Nur Passwort = kein Zutritt ✗", font=font(BLACK, 50), fill=mix(BG, RD, a), anchor="mm")
    return img


def s3(t0):  # Tipp: einschalten, E-Mail zuerst, Code nie weitergeben
    t = t0 + T2
    img = stock_bg(CLIP_TAP, t0, dim=0.74); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 400, "SO GEHT'S", 90, CY, pop(t, VOICE[9][0] - 0.05))
    steps = [("Einstellungen", "Einstellungen"), ("Sicherheit.", "→ Sicherheit"), ("E-Mail", "E-Mail zuerst")]
    for i, (key, txt) in enumerate(steps):
        kk = pop(t, E[key] - 0.1)
        if kk > 0:
            a = min(1, kk); y = 500 + i * 150; dx = int(40 * (1 - a))
            d.rounded_rectangle([150 + dx, y, 930, y + 120], radius=30, fill=mix(BG, PANEL, a), outline=mix(BG, GN, a), width=4)
            d.text((230 + dx, y + 60), "✓", font=font(BLACK, 58), fill=mix(BG, GN, a), anchor="mm")
            d.text((290 + dx, y + 62), txt, font=font(BLACK, 54), fill=mix(BG, WH, a), anchor="lm")
    ka = pop(t, E["alle"] - 0.1)
    if ka > 0 and t < E["niemals"] - 0.3:
        d.text((W // 2, 990), "= Schlüssel zu allen Konten", font=font(SEMI, 44), fill=mix(BG, SUB_HL, min(1, ka)), anchor="mm")
    kn = pop(t, E["niemals"] - 0.25)
    if kn > 0:
        a = min(1, kn)
        d.rounded_rectangle([130, 1060, 950, 1220], radius=30, fill=mix(BG, RD, a))
        d.text((W // 2, 1140), "CODE NIE WEITERGEBEN", font=font(BLACK, 58), fill=BG, anchor="mm")
    return img


def s4(t0):  # Speicher dir das + Interaktionsfrage
    t = t0 + T3
    img = stock_bg(CLIP_DESK, t0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    ks = pop(t, E["Speicher"] - 0.05)
    if ks > 0:  # Lesezeichen-Symbol
        a = min(1, ks); x, y = W // 2, 380
        d.polygon([(x - 45, y - 70), (x + 45, y - 70), (x + 45, y + 60), (x, y + 25), (x - 45, y + 60)], fill=mix(BG, SUB_HL, a))
        big(d, 520, "SPEICHER DIR DAS", 80, SUB_HL, ks)
    big(d, 680, "Ist es bei dir an?", 80, WH, pop(t, VOICE[15][0]))
    for i, (key, txt, col) in enumerate([("Ja", "JA", GN), ("nein?", "NEIN", RD)]):
        k = pop(t, E[key] - 0.05)
        if k > 0:
            a = min(1, k); x = 190 + i * 380
            d.rounded_rectangle([x, 780, x + 320, 910], radius=65, fill=mix(BG, PANEL, a), outline=mix(BG, col, a), width=5)
            d.text((x + 160, 846), txt, font=font(BLACK, 66), fill=mix(BG, col, a), anchor="mm")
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
        print(stills(SCENES, "/home/claude/bitweise-out/tag26", voice=VOICE))
    else:
        print(build(SCENES, "tag26_zwei_faktor", seed=26, voice=VOICE, pausen_ok=[PAUSE],
                    typing=[(CD0, 3, COUNT / 3)]))
        write_credits("Tag 26 – Rate mal: Passwort geklaut – was schützt dich? (2-Faktor-Anmeldung)")

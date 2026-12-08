"""Tag 29 – Meta / Rate mal: „Ich bin eine KI. Kann ich dich anlügen?“
(Format v3 + Mitmach-Einstieg: A/B/C-Frage in Sek. 0–5, 3-s-Countdown, dann Auflösung; Tempo 0,82, ohne Ton-Akzent.)
Fakten (Grundwissen, bewusst vereinfacht):
- Sprachmodelle erzeugen Text, indem sie Wort für Wort vorhersagen, was wahrscheinlich passt. Ob die Aussage stimmt,
  wird dabei nicht automatisch geprüft. Ergebnis: erfundene Fakten, Quellen oder Zitate, die überzeugend klingen –
  üblicher Fachbegriff „Halluzination“.
- „Ich will dich nicht anlügen“ = Aussage der KI über ihre Absicht; der Punkt des Videos ist, dass Fehler trotzdem
  vorkommen, ohne dass sie es merkt → Antwort C „komplizierter“.
- Anwalt in New York: Fall Mata v. Avianca (US-Bezirksgericht Southern District of New York, 2023). Ein Schriftsatz
  zitierte von ChatGPT erfundene Urteile; die Anwälte wurden zu 5.000 US-Dollar Strafe verurteilt (Juni 2023).
  Im Video ohne Produktnamen („eine KI“), Jahr + Strafe nur in der Caption.
- Stock: Gerichtsgebäude im Bild ist ein beliebiges Gebäude (Illustration), nicht das Gericht aus dem Fall."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stil import *
import stil
import math

stil.AUSSPRACHE_WORT["New"] = "Nju"
stil.AUSSPRACHE_WORT["York"] = "Jork"
say.__defaults__ = (0.82,)
LABEL = "RATE MAL"
COUNT = 3.0

VOICE = timeline([
    "Ich bin eine KI.",
    "Kann ich dich anlügen?",
    ("Ja, nein, oder ist es komplizierter? Rate mit!", 0.2),
    ("Es ist C.", COUNT),
    "Ich will dich nicht anlügen.",
    "Trotzdem denke ich mir manchmal Dinge aus.",
    "Und dabei total sicher klingen.",
    ("Das nennt man Halluzinieren.", 0.3),
    ("Ich baue Sätze aus Wörtern, die wahrscheinlich passen.", 0.3),
    "Stimmen muss das nicht.",
    ("Ein Anwalt in New York zitierte vor Gericht Urteile.", 0.35),
    "Eine KI hatte sie erfunden.",
    ("Darum: Wichtiges immer nachprüfen.", 0.35),
    "Auch bei mir.",
    ("Würdest du mir trotzdem glauben?", 0.35),
    "Ja oder nein?",
    "Ab in die Kommentare.",
])
WORDS = word_timings(VOICE)
END = VOICE[-1][0] + say(VOICE[-1][1])[1] + 0.8
CD0 = VOICE[2][0] + say(VOICE[2][1])[1] + 0.05
PAUSE = (CD0 - 0.06, VOICE[3][0] + 0.01)

T1 = VOICE[3][0] - 0.12    # Auflösung
T2 = VOICE[8][0] - 0.15    # Wie es passiert + Anwalt
T3 = VOICE[12][0] - 0.15   # Nachprüfen + Frage
T25 = VOICE[10][0] - 0.15  # Wechsel auf Gerichts-Clip innerhalb s3


def _pick(q, i, kind="video"):
    return {h["id"]: h for h in stock_search(q, kind, n=12, lang="en")}[i]


CLIP_CODE = Clip(stock_get(_pick("computer code", 4733)), start=0.5)      # Quellcode am Bildschirm (2016)
CLIP_REFL = Clip(stock_get(_pick("computer code", 1021)), start=0.5)      # Code mit Spiegelung (2015)
CLIP_COURT = Clip(stock_get(_pick("courtroom", 72883)), start=0.5)        # Gerichtsgebäude, Abend (2021)
CLIP_TAP = Clip(stock_get(_pick("smartphone chat", 3176)), start=0.5)     # Finger tippt aufs Handy (2016)

E = {k: at(WORDS, k) for k in ["Kann", "Ja,", "nein,", "komplizierter?", "Rate", "will", "aus.", "sicher",
                               "Halluzinieren.", "Wörtern,", "wahrscheinlich", "Stimmen", "Anwalt", "Urteile.",
                               "erfunden.", "Wichtiges", "nachprüfen.", "Auch", "glauben?", "Kommentare."]}
E["KI0"] = at(WORDS, "KI", 0)
E["Ja2"] = at(WORDS, "Ja", 1)


def pop(t, t0, d=0.18):
    x = max(0.0, min(1.0, (t - t0) / d))
    return x * (1 + 0.25 * math.sin(math.pi * x)) if x < 1 else 1.0


def big(d, y, s, size, col, k, dy=30):
    if k <= 0:
        return
    f = font(BLACK, max(8, int(size * (0.7 + 0.3 * min(k, 1.2)))))
    d.text((W // 2, y + int(dy * (1 - min(k, 1)))), s, font=f, fill=mix(BG, col, min(k, 1)), anchor="mm")


def option(d, y, letter, txt, col, a, hl=0.0):
    x0, x1 = 130, 950
    oc = mix(mix(BG, col, a), GN, hl)
    d.rounded_rectangle([x0, y, x1, y + 120], radius=60, fill=mix(BG, PANEL, a), outline=oc, width=5 + int(4 * hl))
    d.ellipse([x0 + 18, y + 14, x0 + 110, y + 106], fill=oc)
    d.text((x0 + 64, y + 60), letter, font=font(BLACK, 56), fill=BG, anchor="mm")
    d.text((x0 + 150, y + 62), txt, font=font(BLACK, 60), fill=mix(BG, WH, a), anchor="lm")


def s1(t):  # Hook (ab Frame 0) + Raten + Countdown
    img = stock_bg(CLIP_CODE, t, dim=0.7)
    img = punch(img, t)
    d = ImageDraw.Draw(img); header(d, LABEL)
    d.rounded_rectangle([250, 300, 830, 400], radius=50, fill=CY)
    d.text((W // 2, 350), "ICH BIN EINE KI", font=font(BLACK, 56), fill=BG, anchor="mm")
    big(d, 500, "Kann ich dich", 96, WH, 1.0)
    big(d, 610, "anlügen?", 120, SUB_HL, 1.0)
    for key, letter, txt, col, y in [("Ja,", "A", "JA", WH, 730), ("nein,", "B", "NEIN", WH, 870),
                                     ("komplizierter?", "C", "KOMPLIZIERTER", WH, 1010)]:
        k = pop(t, E[key] - 0.1)
        if k > 0:
            option(d, y, letter, txt, col, min(1, k))
    if t >= CD0 - 0.05:
        n = 3 - int((t - CD0) / (COUNT / 3))
        if n >= 1:
            ph = ((t - CD0) % (COUNT / 3)) / (COUNT / 3)
            r = 58; cy = 1215
            d.ellipse([W // 2 - r, cy - r, W // 2 + r, cy + r], outline=mix(BG, SUB_HL, 0.35), width=9)
            d.arc([W // 2 - r, cy - r, W // 2 + r, cy + r], -90, -90 + 360 * (1 - ph), fill=SUB_HL, width=9)
            sz = int(80 * (1 + 0.25 * (1 - ease(ph / 0.25))))
            d.text((W // 2, cy), str(n), font=font(BLACK, sz), fill=SUB_HL, anchor="mm")
    elif t >= E["Rate"] - 0.05:
        k = pop(t, E["Rate"] - 0.05)
        d.text((W // 2, 1215), "RATE MIT!", font=font(BLACK, 72), fill=mix(BG, SUB_HL, min(1, k)), anchor="mm")
    return img


def s2(t0):  # Auflösung C + Halluzinieren
    t = t0 + T1
    img = stock_bg(CLIP_REFL, t0, dim=0.76); d = ImageDraw.Draw(img); header(d, LABEL)
    k = pop(t, VOICE[3][0] - 0.05)
    option(d, 330, "C", "KOMPLIZIERTER", WH, 1.0, hl=min(1, k))
    kw = pop(t, E["will"] - 0.1)
    if kw > 0:
        big(d, 540, "Nicht mit Absicht.", 74, WH, kw)
    ka = pop(t, E["aus."] - 0.3)
    if ka > 0:
        big(d, 660, "Aber: erfundene Fakten", 66, RD, ka)
    ks = pop(t, E["sicher"] - 0.1)
    if ks > 0:
        big(d, 760, "– klingen total sicher", 66, RD, ks)
    kh = pop(t, E["Halluzinieren."] - 0.15)
    if kh > 0:
        a = min(1, kh); s = 1 + 0.3 * (1 - a)
        d.rounded_rectangle([W // 2 - int(400 * s), 900 - int(85 * s), W // 2 + int(400 * s), 900 + int(85 * s)],
                            radius=26, fill=mix(BG, SUB_HL, a))
        d.text((W // 2, 900), "HALLUZINIEREN", font=font(BLACK, int(84 * s)), fill=BG, anchor="mm")
    return img


def s3(t0):  # Wie es passiert + Anwalt
    t = t0 + T2
    if t < T25:
        img = stock_bg(CLIP_REFL, t0 + (T2 - T1), dim=0.8); d = ImageDraw.Draw(img); header(d, LABEL)
        big(d, 400, "SO PASSIERT'S", 80, CY, ease(t0 / 0.3))
        # Wortkette: Wort für Wort, das wahrscheinlichste
        words = ["Der", "Himmel", "ist", "…"]
        for i, w in enumerate(words):
            kk = pop(t, E["Wörtern,"] - 0.3 + i * 0.35)
            if kk > 0:
                x = 160 + i * 230
                d.rounded_rectangle([x - 100, 560, x + 100, 660], radius=22, fill=mix(BG, PANEL, min(1, kk)),
                                    outline=mix(BG, CY, min(1, kk)), width=4)
                d.text((x, 610), w, font=font(BLACK, 50), fill=mix(BG, WH, min(1, kk)), anchor="mm")
        kp = pop(t, E["wahrscheinlich"] - 0.1)
        if kp > 0:
            a = min(1, kp)
            for i, (w, frac, col) in enumerate([("blau", 1.0, GN), ("grau", 0.45, GR), ("grün", 0.12, GR)]):
                y = 730 + i * 110  # Balken = Wahrscheinlichkeit, nur schematisch (keine echten Werte)
                d.text((180, y), w, font=font(BLACK, 62), fill=mix(BG, col, a), anchor="lm")
                d.rounded_rectangle([420, y - 30, 420 + int(480 * frac * ease(min(1, (t - E["wahrscheinlich"]) / 0.6))) + 30, y + 30],
                                    radius=30, fill=mix(BG, col, a))
            d.text((W // 2, 1090), "wahrscheinlich ≠ wahr", font=font(BLACK, 62),
                   fill=mix(BG, RD, min(1, pop(t, E["Stimmen"] - 0.1))), anchor="mm")
    else:
        img = stock_bg(CLIP_COURT, t - T25, dim=0.66); d = ImageDraw.Draw(img); header(d, LABEL)
        big(d, 400, "ECHTER FALL", 80, CY, pop(t, T25 + 0.05))
        big(d, 520, "Anwalt, New York", 70, WH, pop(t, E["Anwalt"] - 0.1))
        ku = pop(t, E["Urteile."] - 0.25)
        if ku > 0:
            a = min(1, ku)
            for i in range(3):
                x0 = 200 + i * 240; y0 = 640
                d.rounded_rectangle([x0, y0, x0 + 200, y0 + 260], radius=14, fill=mix(BG, (236, 238, 242), a))
                for j in range(5):
                    d.line([(x0 + 25, y0 + 50 + j * 40), (x0 + 175 - (j % 2) * 40, y0 + 50 + j * 40)],
                           fill=mix(BG, (120, 126, 136), a), width=8)
        ke = pop(t, E["erfunden."] - 0.2)
        if ke > 0:  # Stempel „ERFUNDEN“
            a = min(1, ke); s = 1 + 0.4 * (1 - a)
            d.rounded_rectangle([W // 2 - int(330 * s), 1000 - int(80 * s), W // 2 + int(330 * s), 1000 + int(80 * s)],
                                radius=18, outline=mix(BG, RD, a), width=10)
            d.text((W // 2, 1000), "ERFUNDEN", font=font(BLACK, int(96 * s)), fill=mix(BG, RD, a), anchor="mm")
    return img


def s4(t0):  # Nachprüfen + Interaktionsfrage
    t = t0 + T3
    img = stock_bg(CLIP_TAP, t0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    if t < E["glauben?"] - 1.4:
        big(d, 450, "WICHTIGES", 92, GN, pop(t, E["Wichtiges"] - 0.1))
        big(d, 560, "NACHPRÜFEN", 92, GN, pop(t, E["nachprüfen."] - 0.3))
        ka = pop(t, E["Auch"] - 0.1)
        if ka > 0:
            a = min(1, ka)
            d.rounded_rectangle([230, 700, 850, 810], radius=55, fill=mix(BG, CY, a))
            d.text((W // 2, 755), "Auch bei mir.", font=font(BLACK, 62), fill=BG, anchor="mm")
    else:
        big(d, 470, "Würdest du mir", 88, WH, pop(t, VOICE[14][0] - 0.05))
        big(d, 580, "trotzdem glauben?", 88, WH, pop(t, E["glauben?"] - 0.4))
        for key, txt, col, x in [("Ja2", "JA", GN, 170), ("Ja2", "NEIN", RD, 590)]:
            k = pop(t, E[key] - 0.05 + (0.3 if txt == "NEIN" else 0))
            if k > 0:
                a = min(1, k)
                d.rounded_rectangle([x, 700, x + 320, 820], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, col, a), width=5)
                d.text((x + 160, 761), txt, font=font(BLACK, 62), fill=mix(BG, col, a), anchor="mm")
        kc = pop(t, E["Kommentare."] - 0.6)
        if kc > 0:
            d.text((W // 2, 950), "Ab in die Kommentare!", font=font(BLACK, 56), fill=mix(BG, WH, min(1, kc)), anchor="mm")
        kf = pop(t, END - 1.0)
        if kf > 0:
            d.text((W // 2, 1120), "Folgen = morgen schlauer", font=font(BLACK, 54), fill=mix(BG, CY, min(1, kf)), anchor="mm")
    return img


SCENES = [("s1", s1, T1), ("s2", s2, T2 - T1), ("s3", s3, T3 - T2), ("s4", s4, END - T3)]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for st, txt in VOICE:
            print(f"{st:5.2f}–{st + say(txt)[1]:5.2f}  {txt}")
        print("END", END, "CD0", CD0)
        print(stills(SCENES, "/home/claude/bitweise-out/tag29", voice=VOICE))
    else:
        print(build(SCENES, "tag29_ki_luegen", seed=29, voice=VOICE, pausen_ok=[PAUSE],
                    typing=[(CD0, 3, COUNT / 3)]))
        write_credits("Tag 29 – Kann eine KI lügen?")

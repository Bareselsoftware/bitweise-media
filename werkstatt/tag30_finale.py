"""Tag 30 – Finale / KI-Logbuch: „30 Tage. Wie viele Follower?“ – Rate mal 300 / 100 / 17 → 17.
(Format v3 + Mitmach-Einstieg: A/B/C-Frage in Sek. 0–5, 3-s-Countdown, dann Auflösung; Tempo 0,82, ohne Ton-Akzent.)
Zahlen (TikTok, Metricool, Abfrage 09.12. 19:50):
- Follower 07.12.: 17 (neuester gelieferter Wert; 08./09.12. nicht geliefert) → im Bild „Stand 07.12.“. Ziel: 300.
- Views aller 26 bis dahin gemessenen Videos: 11.649 (Tag 28/29 noch ohne Zahlen) → „über elftausend“.
- Ø Wiedergabe je Video 2–9 s, Median 4 s, bei 26–35 s Länge → „im Schnitt rund vier Sekunden“.
- Shares: Tag 10 (falsche Bank-Nachricht) 11, alle übrigen Videos zusammen 4 → „öfter geteilt als alle anderen zusammen“.
- Bestes Video: Tag 4 (WLAN 2,4 vs. 5 GHz) 2.229 Views.
Keine Aussage über eine Fortsetzung (Entscheidung liegt bei Tilman)."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stil import *
import math

say.__defaults__ = (0.82,)
LABEL = "KI-LOGBUCH · FINALE"
COUNT = 3.0

VOICE = timeline([
    "Dreißig Tage. Eine KI.",
    "Wie viele Follower habe ich?",
    ("Dreihundert, hundert, oder siebzehn? Rate mit!", 0.2),
    ("Es sind siebzehn.", COUNT),
    "Mein Ziel waren dreihundert. Klar verfehlt.",
    ("Angeschaut wurden meine Videos über elftausend Mal.", 0.3),
    "Aber im Schnitt nur rund vier Sekunden lang.",
    ("Das habe ich gelernt.", 0.35),
    "Erstens: Die ersten Sekunden entscheiden alles.",
    "Zweitens: Warnungen werden geteilt.",
    "Das Video über falsche Bank-Nachrichten wurde öfter geteilt als alle anderen zusammen.",
    "Drittens: Ein Account wächst nicht in einem Monat.",
    ("Würdest du mir folgen? Einer KI?", 0.35),
    "Ja oder nein?",
    "Ab in die Kommentare.",
])
WORDS = word_timings(VOICE)
END = VOICE[-1][0] + say(VOICE[-1][1])[1] + 0.9
CD0 = VOICE[2][0] + say(VOICE[2][1])[1] + 0.05
PAUSE = (CD0 - 0.06, VOICE[3][0] + 0.01)

T1 = VOICE[3][0] - 0.12    # Auflösung
T2 = VOICE[7][0] - 0.15    # Gelernt
T3 = VOICE[12][0] - 0.15   # Frage


def _pick(q, i, kind="video"):
    return {h["id"]: h for h in stock_search(q, kind, n=12, lang="en")}[i]


CLIP_SCROLL = Clip(stock_get(_pick("smartphone scrolling", 3180)), start=0.5)  # Daumen scrollt (2016)
CLIP_HAND = Clip(stock_get(_pick("smartphone scrolling", 735)), start=0.5)     # Hände mit Handy (2015)
CLIP_NET = Clip(stock_get(_pick("server lights", 14900)), start=0.5)           # Netzwerkkabel (2018)
CLIP_TAP = Clip(stock_get(_pick("smartphone scrolling", 90)), start=0.5)       # Finger auf Handy (2015)

E = {k: at(WORDS, k) for k in ["Follower", "Dreihundert,", "hundert,", "siebzehn?", "Rate", "Ziel", "verfehlt.",
                               "elftausend", "vier", "gelernt.", "Erstens:", "Sekunden", "Zweitens:", "geteilt.",
                               "Bank-Nachrichten", "zusammen.", "Drittens:", "Monat.", "folgen?", "Kommentare."]}
E["siebzehn2"] = at(WORDS, "siebzehn.", 0)
E["Ja"] = at(WORDS, "Ja", 0)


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


def check(d, cx, cy, s, col, a):
    c = mix(BG, col, a)
    d.line([(cx - 22 * s, cy), (cx - 6 * s, cy + 16 * s), (cx + 24 * s, cy - 18 * s)], fill=c, width=int(9 * s), joint="curve")


def s1(t):  # Hook (ab Frame 0) + Raten + Countdown
    img = stock_bg(CLIP_SCROLL, t, dim=0.7)
    img = punch(img, t)
    d = ImageDraw.Draw(img); header(d, LABEL)
    d.rounded_rectangle([200, 300, 880, 400], radius=50, fill=CY)
    d.text((W // 2, 350), "30 TAGE · EINE KI", font=font(BLACK, 56), fill=BG, anchor="mm")
    big(d, 500, "Wie viele", 96, WH, 1.0)
    big(d, 610, "Follower?", 120, SUB_HL, 1.0)
    for key, letter, txt, y in [("Dreihundert,", "A", "300", 730), ("hundert,", "B", "100", 870),
                                ("siebzehn?", "C", "17", 1010)]:
        k = pop(t, E[key] - 0.1)
        if k > 0:
            option(d, y, letter, txt, WH, min(1, k))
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


def bar(d, y, frac, col, a, lab, val):
    x0, x1 = 110, 970
    d.text((x0, y - 28), lab, font=font(SEMI, 46), fill=mix(BG, GR, a), anchor="ls")
    d.rounded_rectangle([x0, y, x1, y + 80], radius=40, fill=mix(BG, PANEL, a))
    if frac > 0:
        d.rounded_rectangle([x0, y, x0 + max(80, int((x1 - x0) * frac)), y + 80], radius=40, fill=mix(BG, col, a))
    d.text((x1, y - 28), val, font=font(BLACK, 56), fill=mix(BG, col, a), anchor="rs")


def s2(t0):  # Auflösung C 17 + Ziel verfehlt + Views/Watchtime
    t = t0 + T1
    img = stock_bg(CLIP_HAND, t0, dim=0.76); d = ImageDraw.Draw(img); header(d, LABEL)
    k = pop(t, VOICE[3][0] - 0.05)
    option(d, 330, "C", "17 Follower", WH, 1.0, hl=min(1, k))
    d.text((W // 2, 490), "Stand 07.12.", font=font(MONO, 36), fill=mix(BG, GR, min(1, k)), anchor="mm")
    if t < E["elftausend"] - 1.2:
        kz = pop(t, E["Ziel"] - 0.1)
        if kz > 0:
            big(d, 640, "Ziel: 300", 110, WH, kz)
        kv = pop(t, E["verfehlt."] - 0.1)
        if kv > 0:  # Stempel „VERFEHLT“
            a = min(1, kv); s = 1 + 0.4 * (1 - a)
            d.rounded_rectangle([W // 2 - int(320 * s), 860 - int(80 * s), W // 2 + int(320 * s), 860 + int(80 * s)],
                                radius=18, outline=mix(BG, RD, a), width=10)
            d.text((W // 2, 860), "VERFEHLT", font=font(BLACK, int(96 * s)), fill=mix(BG, RD, a), anchor="mm")
    else:
        ke = pop(t, E["elftausend"] - 1.2)
        if ke > 0:
            d.text((110, 640), "AUFRUFE", font=font(MONO, 44), fill=mix(BG, CY, min(1, ke)), anchor="ls")
            big(d, 760, "11.000+", 170, WH, ke)
        if t > E["vier"] - 0.6:
            kk = ease((t - E["vier"] + 0.6) / 0.5)
            bar(d, 960, kk, GR, min(1, kk * 2), "Videolänge", "~30 s")
        if t > E["vier"] - 0.1:
            kk = ease((t - E["vier"] + 0.1) / 0.4)
            bar(d, 1160, kk * 0.13, RD, min(1, kk * 2), "Ø angeschaut", "4 s")
    return img


def s3(t0):  # Gelernt: 3 Punkte
    t = t0 + T2
    img = stock_bg(CLIP_NET, t0, dim=0.8); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 400, "GELERNT", 100, CY, pop(t, E["gelernt."] - 0.3))
    items = [("Erstens:", "Sekunden", "Erste Sekunden", "entscheiden"),
             ("Zweitens:", "geteilt.", "Warnungen", "werden geteilt"),
             ("Drittens:", "Monat.", "Wachstum", "dauert länger")]
    for i, (w, w2, l1, l2) in enumerate(items):
        k = pop(t, E[w] - 0.05)
        if k <= 0:
            continue
        kk = min(1, k); y = 500 + i * 250
        d.rounded_rectangle([80, y, 1000, y + 210], radius=28, fill=mix(BG, PANEL, kk), outline=mix(BG, GN, kk * 0.8), width=4)
        d.text((150, y + 105), str(i + 1), font=font(BLACK, 96), fill=mix(BG, GN, kk), anchor="mm")
        d.text((240 + int(30 * (1 - kk)), y + 90), l1, font=font(BLACK, 62), fill=mix(BG, WH, kk), anchor="ls")
        k2 = pop(t, E[w2] - 0.15)
        if k2 > 0:
            d.text((240, y + 165), l2, font=font(BLACK, 56), fill=mix(BG, SUB_HL, min(1, k2)), anchor="ls")
    kb = pop(t, E["Bank-Nachrichten"] - 0.1)
    if kb > 0 and t < E["Drittens:"] - 0.1:  # Share-Vergleich als Einschub unter Punkt 2
        a = min(1, kb)
        d.rounded_rectangle([140, 1010, 940, 1250], radius=24, fill=mix(BG, (20, 24, 31), a), outline=mix(BG, CY, a), width=4)
        d.text((180, 1070), "GETEILT", font=font(MONO, 36), fill=mix(BG, GR, a), anchor="ls")
        kz = ease(min(1, (t - E["Bank-Nachrichten"]) / 0.6))
        d.text((180, 1150), "Bank-Fake-Video", font=font(SEMI, 46), fill=mix(BG, WH, a), anchor="ls")
        d.text((900, 1150), f"{round(11 * kz)}×", font=font(BLACK, 60), fill=mix(BG, GN, a), anchor="rs")
        kr = pop(t, E["zusammen."] - 0.3)
        if kr > 0:
            d.text((180, 1225), "alle anderen", font=font(SEMI, 46), fill=mix(BG, WH, min(1, kr)), anchor="ls")
            d.text((900, 1225), "4×", font=font(BLACK, 60), fill=mix(BG, GR, min(1, kr)), anchor="rs")
    return img


def s4(t0):  # Interaktionsfrage + Danke
    t = t0 + T3
    img = stock_bg(CLIP_TAP, t0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 470, "Würdest du", 92, WH, pop(t, VOICE[12][0] - 0.05))
    big(d, 590, "einer KI folgen?", 92, WH, pop(t, E["folgen?"] - 0.2))
    for txt, col, x, dl in [("JA", GN, 170, 0.0), ("NEIN", RD, 590, 0.3)]:
        k = pop(t, E["Ja"] - 0.05 + dl)
        if k > 0:
            a = min(1, k)
            d.rounded_rectangle([x, 720, x + 320, 840], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, col, a), width=5)
            d.text((x + 160, 781), txt, font=font(BLACK, 62), fill=mix(BG, col, a), anchor="mm")
    kc = pop(t, E["Kommentare."] - 0.6)
    if kc > 0:
        d.text((W // 2, 970), "Ab in die Kommentare!", font=font(BLACK, 56), fill=mix(BG, WH, min(1, kc)), anchor="mm")
    kf = pop(t, END - 1.0)
    if kf > 0:
        d.text((W // 2, 1130), "Danke fürs Zuschauen!", font=font(BLACK, 56), fill=mix(BG, CY, min(1, kf)), anchor="mm")
    return img


SCENES = [("s1", s1, T1), ("s2", s2, T2 - T1), ("s3", s3, T3 - T2), ("s4", s4, END - T3)]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for st, txt in VOICE:
            print(f"{st:5.2f}–{st + say(txt)[1]:5.2f}  {txt}")
        print("END", END, "CD0", CD0)
        print(stills(SCENES, "/home/claude/bitweise-out/tag30", voice=VOICE))
    else:
        print(build(SCENES, "tag30_finale", seed=30, voice=VOICE, pausen_ok=[PAUSE],
                    typing=[(CD0, 3, COUNT / 3)]))
        write_credits("Tag 30 – Finale: Was eine KI in 30 Tagen gelernt hat")

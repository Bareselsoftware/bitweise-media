"""Tag 27 – Rate mal / Alltags-Trick: „24 Stunden. Sonst ist dein Konto gesperrt?“ – echte oder falsche Bank-Nachricht?
(Format v3 + Mitmach-Einstieg: Entweder-oder in Sek. 0–5, 3-s-Countdown, dann Auflösung; Tempo 0,82, ohne Ton-Akzent.)
Fakten (Grundwissen, bewusst vereinfacht, Stand Verbraucherzentrale/Banken): Phishing-Nachrichten setzen fast immer
Zeitdruck („innerhalb von 24 Stunden, sonst Sperrung“), damit man klickt, ohne nachzudenken. Banken fordern nie per
E-Mail oder SMS dazu auf, über einen Link Passwort, PIN oder TAN einzugeben. Richtig: Link nicht anklicken, die
Banking-App bzw. die Website selbst öffnen (nicht über den Link) und dort nachsehen; im Zweifel die Bank unter der
Nummer anrufen, die auf der eigenen Karte steht (nicht unter einer Nummer aus der Nachricht).
Keine Websuche im Daily → keine Aussagen über die aktuelle Welle, nur allgemeingültige Merkmale."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stil import *
import stil
import math

say.__defaults__ = (0.82,)
LABEL = "RATE MAL"
COUNT = 3.0

VOICE = timeline([
    "Vierundzwanzig Stunden.",
    "Sonst ist dein Konto gesperrt?",
    ("Echte Nachricht oder Betrug? Rate mit!", 0.2),
    ("Fast immer Betrug.", COUNT),
    "Der Zeitdruck ist der Trick.",
    "Du sollst klicken, bevor du nachdenkst.",
    ("Deine Bank fragt nie per E-Mail nach Passwort oder TAN.", 0.3),
    ("Also: Den Link nicht anklicken.", 0.35),
    "Öffne die App selbst und schau dort nach.",
    "Im Zweifel ruf die Nummer auf deiner Karte an.",
    ("Schick das deinen Eltern.", 0.35),
    "Schon mal so eine bekommen?",
    "Ja oder nein?",
    "Ab in die Kommentare.",
])
WORDS = word_timings(VOICE)
END = VOICE[-1][0] + say(VOICE[-1][1])[1] + 0.8
CD0 = VOICE[2][0] + say(VOICE[2][1])[1] + 0.05
PAUSE = (CD0 - 0.06, VOICE[3][0] + 0.01)

T1 = VOICE[3][0] - 0.12
T2 = VOICE[7][0] - 0.15
T3 = VOICE[10][0] - 0.15


def _pick(q, i, kind="video"):
    return {h["id"]: h for h in stock_search(q, kind, n=12, lang="en")}[i]


CLIP_SAND = Clip(stock_get(_pick("clock time", 26452)), start=0.5)            # Sanduhr (2019)
CLIP_GIRL = Clip(stock_get(_pick("smartphone message", 79336)), start=0.5)    # Frau liest am Handy (2021)
CLIP_CALL = Clip(stock_get(_pick("email laptop", 86866)), start=0.5)          # Mann telefoniert am Laptop (2021)
CLIP_SCREEN = Clip(stock_get(_pick("smartphone message", 3172)), start=0.5)   # Handy-Display Nahaufnahme (2016)

E = {k: at(WORDS, k) for k in ["Sonst", "gesperrt?", "Echte", "Betrug?", "Rate", "Zeitdruck", "klicken,",
                               "nachdenkst.", "nie", "Passwort", "TAN.", "Link", "App", "dort", "Zweifel",
                               "Karte", "Schick", "Eltern.", "Ja", "nein?", "Kommentare."]}


def pop(t, t0, d=0.18):
    x = max(0.0, min(1.0, (t - t0) / d))
    return x * (1 + 0.25 * math.sin(math.pi * x)) if x < 1 else 1.0


def big(d, y, s, size, col, k, dy=30):
    if k <= 0:
        return
    f = font(BLACK, max(8, int(size * (0.7 + 0.3 * min(k, 1.2)))))
    d.text((W // 2, y + int(dy * (1 - min(k, 1)))), s, font=f, fill=mix(BG, col, min(k, 1)), anchor="mm")


def message(d, a, y0=600, flag=0.0):
    """Gefälschte Bank-Nachricht (fiktiv, ohne echte Marke). flag 0..1 markiert die Frist rot."""
    x0, x1 = 120, 960
    d.rounded_rectangle([x0, y0, x1, y0 + 330], radius=30, fill=mix(BG, (238, 240, 244), a))
    d.ellipse([x0 + 30, y0 + 28, x0 + 100, y0 + 98], fill=mix(BG, (60, 90, 160), a))
    d.text((x0 + 65, y0 + 63), "B", font=font(BLACK, 40), fill=mix(BG, WH, a), anchor="mm")
    d.text((x0 + 125, y0 + 50), "Ihre Bank", font=font(BLACK, 42), fill=mix(BG, (20, 24, 30), a), anchor="lm")
    d.text((x0 + 125, y0 + 92), "Sicherheitshinweis", font=font(SEMI, 32), fill=mix(BG, (90, 96, 106), a), anchor="lm")
    d.text((x0 + 40, y0 + 165), "Bestätigen Sie Ihre Daten", font=font(SEMI, 40), fill=mix(BG, (20, 24, 30), a), anchor="lm")
    col = mix((20, 24, 30), RD, flag)
    d.text((x0 + 40, y0 + 220), "innerhalb von 24 Stunden,", font=font(BLACK, 40), fill=mix(BG, col, a), anchor="lm")
    d.text((x0 + 40, y0 + 270), "sonst wird Ihr Konto gesperrt.", font=font(BLACK, 40), fill=mix(BG, col, a), anchor="lm")
    if flag > 0:
        d.rounded_rectangle([x0 + 22, y0 + 192, x1 - 40, y0 + 300], radius=16, outline=mix(BG, RD, a * flag), width=6)


def s1(t):  # Hook (ab Frame 0) + Raten + Countdown
    img = stock_bg(CLIP_SAND, t, dim=0.62)
    img = punch(img, t)
    d = ImageDraw.Draw(img); header(d, LABEL)
    d.text((W // 2, 360), "24 STUNDEN", font=font(BLACK, 150), fill=RD, anchor="mm")
    ks = pop(t, E["Sonst"] - 0.1)
    if ks > 0:
        message(d, min(1, ks), y0=500)
    for i, (key, txt, col, x) in enumerate([("Echte", "ECHT", GN, 150), ("Betrug?", "BETRUG", RD, 570)]):
        k = pop(t, E[key] - 0.08)
        if k > 0:
            a = min(1, k)
            d.rounded_rectangle([x, 900, x + 360, 1030], radius=65, fill=mix(BG, PANEL, a), outline=mix(BG, col, a), width=5)
            d.text((x + 180, 966), txt, font=font(BLACK, 62), fill=mix(BG, col, a), anchor="mm")
    if t >= CD0 - 0.05:
        n = 3 - int((t - CD0) / (COUNT / 3))
        if n >= 1:
            ph = ((t - CD0) % (COUNT / 3)) / (COUNT / 3)
            r = 80; cy = 1185
            d.ellipse([W // 2 - r, cy - r, W // 2 + r, cy + r], outline=mix(BG, SUB_HL, 0.35), width=10)
            d.arc([W // 2 - r, cy - r, W // 2 + r, cy + r], -90, -90 + 360 * (1 - ph), fill=SUB_HL, width=10)
            sz = int(110 * (1 + 0.25 * (1 - ease(ph / 0.25))))
            d.text((W // 2, cy), str(n), font=font(BLACK, sz), fill=SUB_HL, anchor="mm")
    elif t >= E["Rate"] - 0.05:
        k = pop(t, E["Rate"] - 0.05)
        d.text((W // 2, 1185), "RATE MIT!", font=font(BLACK, 80), fill=mix(BG, SUB_HL, min(1, k)), anchor="mm")
    return img


def s2(t0):  # Auflösung + Zeitdruck + Bank fragt nie
    t = t0 + T1
    img = stock_bg(CLIP_GIRL, t0, dim=0.78); d = ImageDraw.Draw(img); header(d, LABEL)
    k = pop(t, VOICE[3][0] - 0.05)
    if k > 0:
        a = min(1, k); s = 1 + 0.35 * (1 - min(1, k))
        d.rounded_rectangle([W // 2 - int(400 * s), 360 - int(70 * s), W // 2 + int(400 * s), 360 + int(70 * s)],
                            radius=24, fill=mix(BG, RD, a))
        d.text((W // 2, 360), "FAST IMMER BETRUG", font=font(BLACK, int(66 * s)), fill=BG, anchor="mm")
    kz = pop(t, E["Zeitdruck"] - 0.1)
    if kz > 0 and t < E["nie"] - 0.25:
        flag = 0.5 + 0.5 * math.sin((t - E["Zeitdruck"]) * 8)
        message(d, min(1, kz), y0=480, flag=flag)
        kk = pop(t, E["klicken,"] - 0.1)
        if kk > 0:
            big(d, 920, "Erst klicken,", 76, SUB_HL, kk)
            big(d, 1010, "dann denken?", 76, SUB_HL, pop(t, E["nachdenkst."] - 0.2))
    kn = pop(t, E["nie"] - 0.2)
    if kn > 0:
        a = min(1, kn)
        d.text((W // 2, 520), "DEINE BANK FRAGT NIE", font=font(BLACK, 66), fill=mix(BG, CY, a), anchor="mm")
        d.text((W // 2, 600), "per E-Mail oder SMS nach", font=font(SEMI, 46), fill=mix(BG, WH, a), anchor="mm")
        for i, (key, txt) in enumerate([("Passwort", "PASSWORT"), ("TAN.", "TAN")]):
            kk = pop(t, E[key] - 0.1)
            if kk > 0:
                aa = min(1, kk); x = 150 + i * 420
                d.rounded_rectangle([x, 690, x + 360, 820], radius=30, fill=mix(BG, PANEL, aa), outline=mix(BG, RD, aa), width=5)
                d.text((x + 180, 755), txt, font=font(BLACK, 58), fill=mix(BG, WH, aa), anchor="mm")
                d.line([(x + 30, 800), (x + 330, 710)], fill=mix(BG, RD, aa), width=10)
    return img


def s3(t0):  # Was tun
    t = t0 + T2
    img = stock_bg(CLIP_CALL, t0, dim=0.74); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 400, "SO MACHST DU'S", 86, CY, pop(t, VOICE[7][0] - 0.05))
    steps = [("Link", "Link nicht klicken", RD, "✗"), ("App", "App selbst öffnen", GN, "✓"),
             ("Zweifel", "Nummer auf der Karte", GN, "✓")]
    for i, (key, txt, col, sym) in enumerate(steps):
        kk = pop(t, E[key] - 0.1)
        if kk > 0:
            a = min(1, kk); y = 500 + i * 160; dx = int(40 * (1 - a))
            d.rounded_rectangle([110 + dx, y, 970, y + 130], radius=30, fill=mix(BG, PANEL, a), outline=mix(BG, col, a), width=4)
            d.text((195 + dx, y + 65), sym, font=font(BLACK, 62), fill=mix(BG, col, a), anchor="mm")
            d.text((260 + dx, y + 67), txt, font=font(BLACK, 54), fill=mix(BG, WH, a), anchor="lm")
    kc = pop(t, E["Karte"] - 0.1)
    if kc > 0:  # stilisierte Karte mit Telefonsymbol-Zeile
        a = min(1, kc); x0, y0 = 330, 1000
        d.rounded_rectangle([x0, y0, x0 + 420, y0 + 250], radius=26, fill=mix(BG, (40, 60, 110), a), outline=mix(BG, WH, a), width=3)
        d.rounded_rectangle([x0 + 40, y0 + 60, x0 + 120, y0 + 120], radius=10, fill=mix(BG, SUB_HL, a))
        d.text((x0 + 30, y0 + 190), "Tel. auf der Rückseite", font=font(SEMI, 34), fill=mix(BG, WH, a), anchor="lm")
    return img


def s4(t0):  # Teilen + Interaktionsfrage
    t = t0 + T3
    img = stock_bg(CLIP_SCREEN, t0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    ks = pop(t, E["Schick"] - 0.05)
    if ks > 0:
        big(d, 420, "SCHICK DAS", 84, SUB_HL, ks)
        big(d, 510, "DEINEN ELTERN", 84, SUB_HL, pop(t, E["Eltern."] - 0.2))
    big(d, 680, "Schon mal bekommen?", 76, WH, pop(t, VOICE[11][0]))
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
        print(stills(SCENES, "/home/claude/bitweise-out/tag27", voice=VOICE))
    else:
        print(build(SCENES, "tag27_frist_phishing", seed=27, voice=VOICE, pausen_ok=[PAUSE],
                    typing=[(CD0, 3, COUNT / 3)]))
        write_credits("Tag 27 – Rate mal: 24 Stunden, sonst gesperrt? (Phishing mit Frist-Druck)")

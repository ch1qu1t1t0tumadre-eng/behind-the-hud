"""Behind the HUD · 024 (EN) — Pokémon Wasn't Called Pokémon At First. Formato historia.
Sin dibujar Pokémon, Poké Balls ni logos: cápsulas genéricas (azul/amarillo), emojis de bichos, portátiles genéricas.
Datos: Satoshi Tajiri propuso el juego a Nintendo hacia 1990 como «Capsule Monsters» (por las máquinas de cápsulas
gashapon); no pudo registrar la marca y pasó a «CapuMon» y luego a «Pocket Monsters» (Bulbapedia, Fandom, TechRaptor).
De niño en Machida (Tokio) coleccionaba insectos y lo llamaban «Dr. Bug» (TIME 1999, TechRaptor). Imaginó bichos
cruzando el cable link de la Game Boy (TIME, TechRaptor). Casi 6 años de desarrollo y Game Freak casi quiebra
(TIME, TechRaptor, Fandom)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *  # noqa
from hud import *  # noqa

TAG = "BEHIND THE HUD // FILE 024"
SUBTITULO = subtitulo_hud
PYEL = (1.0, 0.82, 0.10)
PBLU = (0.15, 0.45, 1.0)
LCD = (0.62, 0.74, 0.25)
BUGS = ["🐛", "🪲", "🦋", "🐞", "🦗", "🐜"]


def capsule(ctx, x, y, r, rot=0.0, top=PBLU, bot=PYEL, a=1.0):
    """Cápsula de juguete genérica (dos mitades azul/amarilla), no es una Poké Ball."""
    if a <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    soft_shadow(ctx, 0, r * 1.05, r * 0.9, r * 0.18, 0.3 * a)
    ctx.arc(0, 0, r, math.pi, 2 * math.pi); ctx.close_path(); fill(ctx, top, a)
    ctx.arc(0, 0, r, 0, math.pi); ctx.close_path(); fill(ctx, bot, a)
    ctx.rectangle(-r, -r * 0.05, 2 * r, r * 0.1); fill(ctx, (0.1, 0.1, 0.15), a)
    ellipse(ctx, -r * 0.35, -r * 0.5, r * 0.22, r * 0.12); fill(ctx, WHITE, 0.55 * a)
    ctx.restore()


def handheld(ctx, x, y, s, T, on=1.0):
    """Portátil genérica vertical (sin marcas)."""
    if s <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150, -230, 300, 460, 34); fill(ctx, (0.78, 0.78, 0.80))
    rrect(ctx, -115, -195, 230, 190, 14); fill(ctx, (0.30, 0.30, 0.36))
    ctx.rectangle(-90, -175, 180, 150); fill(ctx, LCD if on else (0.2, 0.22, 0.18))
    for k in range(3):
        icon(ctx, BUGS[(k + int(T * 2)) % len(BUGS)], -50 + 50 * k, -100 + 12 * math.sin(T * 5 + k), 44, on)
    dcol = (0.12, 0.12, 0.15)
    ctx.rectangle(-105, 60, 80, 26); fill(ctx, dcol)
    ctx.rectangle(-78, 33, 26, 80); fill(ctx, dcol)
    for bx, by in ((70, 50), (110, 85)):
        circle(ctx, bx, by, 24); fill(ctx, (0.65, 0.12, 0.35))
    ctx.restore()


def hero(ctx, T, zoom):
    """Gancho (inicio y final del bucle): cápsula gigante + ficha de Pokémon."""
    camera(ctx, zoom, W / 2, 960)
    bg_arcade(ctx, T, (0.05, 0.05, 0.20), floor=False)
    rays(ctx, W / 2, 600, T, PYEL, 0.07)
    capsule(ctx, W / 2, 620, 225, rot=0.15 * math.sin(T * 2.5))
    icon(ctx, "❓", W / 2 + 230, 440, 130, 1.0, rot=0.15)
    ficha(ctx, "POKÉMON", "NINTENDO · GAME FREAK · 1996", W / 2, 880, 1.0, emoji="⚡", accent=PYEL, w=760)
    hud(ctx, T, TAG, PYEL)
    pill(ctx, "REAL STORY", W / 2, 1400, 1.0, size=52, rgb=PBLU)


def e_hook(ctx, lt, dur, T):  # «Pokémon wasn't called»
    hero(ctx, T, keyframes(lt, [(0, 1.0), (dur, 1.06)]))


def e_name(ctx, lt, dur, T):  # «POKÉMON at first.»  (primer corte ~1,2 s)
    camera(ctx, keyframes(lt, [(0, 1.25), (0.25, 1.0), (dur, 1.05)]), W / 2, 960)
    bg_arcade(ctx, T, (0.14, 0.04, 0.06), floor=False)
    rays(ctx, W / 2, 600, T, RED, 0.08)
    word_tiles(ctx, "POKEMON", 600, lt, 9, "POKEMON", PYEL, size=118, gap=10)
    x_mark(ctx, W / 2, 600, 260, clamp((lt - 0.35) / 0.25))
    hud(ctx, T, TAG, RED)
    stamp(ctx, "NOT THE FIRST NAME", W / 2, 1400, clamp((lt - 0.2) / 0.25), RED, size=70, rot=-0.06)


def e_1990(ctx, lt, dur, T):  # «In 1990, Satoshi Tajiri pitched it to Nintendo»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 960)
    bg_blueprint(ctx, T)
    calendar_page(ctx, W / 2, 480, 0.8, "THE PITCH", "1990", "TO NINTENDO", RED, pop(lt, 0.0))
    ficha(ctx, "SATOSHI TAJIRI", "CREATOR · GAME FREAK", W / 2, 1380, pop(lt, 0.9), emoji="🧑‍💻", accent=PYEL, w=820)
    hud(ctx, T, TAG, PYEL)


def e_capsule(ctx, lt, dur, T):  # «as Capsule MONSTERS, after toy capsule machines.»
    camera(ctx, keyframes(lt, [(0, 1.05), (dur, 1.0)]), W / 2, 960)
    bg_arcade(ctx, T, (0.04, 0.08, 0.20), floor=False)
    # máquina de cápsulas genérica
    m = pop(lt, 0.9)
    if m > 0.02:
        ctx.save(); ctx.translate(W / 2, 700); ctx.scale(m, m)
        circle(ctx, 0, -60, 200); fill(ctx, (0.75, 0.9, 1.0), 0.35)
        stroke(ctx, WHITE, 6)
        for i in range(7):
            capsule(ctx, -120 + 60 * i * 0.68 + 30 * (i % 2), 20 - 50 * (i % 3), 48, rot=i,
                    top=[PBLU, RED, LIME, MAGENTA][i % 4], bot=PYEL)
        rrect(ctx, -170, 130, 340, 190, 20); fill(ctx, RED)
        circle(ctx, 0, 200, 42); fill(ctx, (0.95, 0.95, 0.95)); stroke(ctx, (0.2, 0.2, 0.2), 6)
        ctx.restore()
    text(ctx, "CAPSULE MONSTERS", W / 2, 330, 96, PYEL, a=pop(lt, 0.0), font="Anton")
    hud(ctx, T, TAG, PBLU)
    pill(ctx, "THE FIRST NAME", W / 2, 1400, pop(lt, 0.2), size=58, rgb=PBLU)


def e_tm(ctx, lt, dur, T):  # «But he couldn't TRADEMARK that name.»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 960)
    bg_dark(ctx, T)
    text(ctx, "CAPSULE MONSTERS", W / 2, 470, 90, WHITE, font="Anton")
    text(ctx, "™", W / 2, 700, 300, PYEL, font="Anton")
    x_mark(ctx, W / 2, 680, 180, clamp((lt - 0.5) / 0.25))
    hud(ctx, T, TAG, RED)
    stamp(ctx, "TRADEMARK DENIED", W / 2, 1400, clamp((lt - 0.4) / 0.25), RED, size=72, rot=-0.06)


def e_capumon(ctx, lt, dur, T):  # «So it became CapuMon.»
    camera(ctx, keyframes(lt, [(0, 1.15), (0.25, 1.0), (dur, 1.05)]), W / 2, 960)
    bg_arcade(ctx, T, (0.10, 0.05, 0.18), floor=False)
    word_tiles(ctx, "CAPUMON", 560, lt, 9, "CAPUMON", MAGENTA, size=118, gap=10)
    capsule(ctx, W / 2, 800, 90, rot=T, a=pop(lt, 0.4))
    hud(ctx, T, TAG, MAGENTA)
    pill(ctx, "NAME #2", W / 2, 1400, pop(lt, 0.1), size=58, rgb=MAGENTA)


def e_pocket(ctx, lt, dur, T):  # «Then Pocket Monsters.»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 960)
    bg_arcade(ctx, T, (0.04, 0.10, 0.08), floor=False)
    rays(ctx, W / 2, 600, T, LIME, 0.07)
    icon(ctx, "👖", W / 2, 600, 360, pop(lt, 0.0))
    for i in range(3):
        icon(ctx, BUGS[i], W / 2 - 120 + 120 * i, 470 - 40 * pop(lt, 0.4 + 0.15 * i), 90, pop(lt, 0.4 + 0.15 * i))
    hud(ctx, T, TAG, LIME)
    pill(ctx, "POCKET MONSTERS", W / 2, 1400, pop(lt, 0.1), size=60, rgb=LIME)


def e_child(ctx, lt, dur, T):  # «The idea came from his CHILDHOOD.»
    camera(ctx, keyframes(lt, [(0, 1.05), (dur, 1.0)]), W / 2, 960)
    bg_sky(ctx, T)
    ground(ctx, 900, (0.25, 0.55, 0.30))
    icon(ctx, "👦", W / 2, 640, 340, pop(lt, 0.0))
    icon(ctx, "🌳", 200, 720, 240, 1.0)
    icon(ctx, "🌳", 880, 740, 220, 1.0)
    hud(ctx, T, TAG, LIME)
    stamp(ctx, "HIS CHILDHOOD", W / 2, 1400, clamp((lt - 0.4) / 0.25), YELLOW, size=78, rot=-0.06)


def e_bugs(ctx, lt, dur, T):  # «Growing up near Tokyo, Tajiri collected so many insects»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 960)
    bg_arcade(ctx, T, (0.03, 0.10, 0.05), floor=False)
    for i in range(14):
        x = 150 + (i % 5) * 195 + 30 * math.sin(T * 2 + i)
        y = 400 + (i // 5) * 190 + 20 * math.cos(T * 3 + i)
        icon(ctx, BUGS[i % len(BUGS)], x, y, 120, pop(lt, 0.6 + 0.12 * i))
    hud(ctx, T, TAG, LIME)
    pill(ctx, "MACHIDA · TOKYO", W / 2, 1400, pop(lt, 0.0), size=58, rgb=LIME)


def e_drbug(ctx, lt, dur, T):  # «that kids called him Doctor BUG.»
    camera(ctx, keyframes(lt, [(0, 1.2), (0.25, 1.0), (dur, 1.05)]), W / 2, 960)
    bg_arcade(ctx, T, (0.04, 0.12, 0.06), floor=False)
    rays(ctx, W / 2, 600, T, LIME, 0.1)
    icon(ctx, "🪲", W / 2, 560, 360, 1.0, rot=0.08 * math.sin(T * 6))
    icon(ctx, "🔍", W / 2 + 230, 420, 150, pop(lt, 0.3))
    ficha(ctx, "\"DR. BUG\"", "WHAT THE KIDS CALLED HIM", W / 2, 1380, pop(lt, 0.5), emoji="🐛", accent=LIME, w=820)
    hud(ctx, T, TAG, LIME)


def e_owords(ctx, lt, dur, T):  # «In other words, every Pokémon you ever caught started as a bug in a jar.» (2.º gancho)
    camera(ctx, keyframes(lt, [(0, 1.7), (0.3, 1.0), (dur, 1.1)]) + 0.012 * math.sin(T * 45) * (lt < 0.45), W / 2, 960)
    bg_arcade(ctx, T, (0.06, 0.05, 0.20), floor=False)
    rays(ctx, W / 2, 600, T, PYEL, 0.12)
    icon(ctx, "🫙", W / 2, 620, 460, 1.0)
    icon(ctx, "🐛", W / 2 + 10 * math.sin(T * 7), 650, 170, pop(lt, 0.4))
    for i in range(6):
        a = T * 1.2 + i * math.pi / 3
        capsule(ctx, W / 2 + 360 * math.cos(a), 620 + 280 * math.sin(a), 46, rot=a, a=pop(lt, 1.0 + i * 0.12))
    hud(ctx, T, TAG, PYEL)
    stamp(ctx, "A BUG IN A JAR", W / 2, 1400, clamp((lt - 1.4) / 0.25), YELLOW, size=78, rot=-0.06)


def _cable(ctx, p, T, bugs=0.0):
    x0, x1, y = 290, 790, 760
    ctx.move_to(x0, y - 40)
    ctx.curve_to(x0 + 40, y + 160, x1 - 40, y + 160, x0 + (x1 - x0) * p, y - 40 + 0 * p)
    if p > 0.01:
        stroke(ctx, (0.15, 0.15, 0.2), 18)
    if bugs > 0:
        for k in range(4):
            u = ((T * 0.35 + k / 4) % 1.0)
            bx = x0 + (x1 - x0) * u
            by = y - 40 + 3 * 0.75 * (1 - u) * u * 200
            icon(ctx, BUGS[k], bx, by - 20, 115, bugs, rot=0.3 * math.sin(T * 8 + k))


def e_cable(ctx, lt, dur, T):  # «Then he saw two Game Boys joined by a CABLE,»  (sin pill: aquí va el aviso SUBSCRIBE)
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 960)
    bg_blueprint(ctx, T)
    handheld(ctx, 270, 520, 0.85 * pop(lt, 0.0), T)
    handheld(ctx, 810, 520, 0.85 * pop(lt, 0.4), T)
    _cable(ctx, ease(clamp((lt - 0.9) / 0.8)), T)
    hud(ctx, T, TAG, PBLU)


def e_crawl(ctx, lt, dur, T):  # «and pictured bugs crawling across it.»
    camera(ctx, keyframes(lt, [(0, 1.06), (dur, 1.12)]), W / 2, 960)
    bg_blueprint(ctx, T)
    handheld(ctx, 270, 520, 0.85, T)
    handheld(ctx, 810, 520, 0.85, T)
    _cable(ctx, 1.0, T, bugs=pop(lt, 0.0))
    hud(ctx, T, TAG, LIME)
    pill(ctx, "BUGS ON THE CABLE", W / 2, 1400, pop(lt, 0.5), size=56, rgb=LIME)


def e_trade(ctx, lt, dur, T):  # «That's how Pokémon TRADING was born.»
    camera(ctx, keyframes(lt, [(0, 1.3), (0.25, 1.0), (dur, 1.05)]), W / 2, 960)
    bg_arcade(ctx, T, (0.05, 0.05, 0.20), floor=False)
    rays(ctx, W / 2, 620, T, PYEL, 0.1)
    handheld(ctx, 270, 560, 0.7, T)
    handheld(ctx, 810, 560, 0.7, T)
    p = (T * 0.8) % 1.0
    capsule(ctx, 330 + 420 * p, 470, 60, rot=T * 4)
    capsule(ctx, 750 - 420 * p, 650, 60, rot=-T * 4, top=RED)
    icon(ctx, "🤝", W / 2, 860, 150, pop(lt, 0.2))
    hud(ctx, T, TAG, PYEL)
    stamp(ctx, "TRADING WAS BORN", W / 2, 1400, clamp((lt - 0.8) / 0.25), YELLOW, size=72, rot=-0.06)


def e_six(ctx, lt, dur, T):  # «It took six years,»
    camera(ctx, keyframes(lt, [(0, 1.15), (0.2, 1.0), (dur, 1.05)]), W / 2, 960)
    bg_dark(ctx, T)
    big_number(ctx, "6", W / 2, 560, size=420, rgb=YELLOW, appear=pop(lt, 0.0))
    text(ctx, "YEARS", W / 2, 860, 110, WHITE, a=pop(lt, 0.2), font="Anton")
    hud(ctx, T, TAG, YELLOW)
    pill(ctx, "1990 → 1996", W / 2, 1400, pop(lt, 0.1), size=60, rgb=ORANGE)


def e_broke(ctx, lt, dur, T):  # «and his studio almost went BROKE.»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]) + 0.01 * math.sin(T * 45) * (lt > 1.0), W / 2, 960)
    bg_arcade(ctx, T, (0.18, 0.03, 0.04), floor=False)
    icon(ctx, "👛", W / 2, 620, 340, 1.0)
    for i in range(4):
        icon(ctx, "💸", 300 + 160 * i, 420 - 120 * ((lt * 0.8 + i * 0.25) % 1.0), 100, clamp(1 - ((lt * 0.8 + i * 0.25) % 1.0)))
    hud(ctx, T, TAG, RED)
    stamp(ctx, "ALMOST BROKE", W / 2, 1400, clamp((lt - 0.7) / 0.25), RED, size=84, rot=-0.06)


def e_before(ctx, lt, dur, T):  # «And before Pikachu, before Ash,»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 960)
    bg_arcade(ctx, T, (0.05, 0.05, 0.20), floor=False)
    card(ctx, 310, 640, 0.85, "⚡", "PIKACHU", PYEL, T, appear=pop(lt, 0.15), rot=-0.06)
    card(ctx, 770, 640, 0.85, "🧢", "ASH", RED, T, appear=pop(lt, 1.2), rot=0.06)
    hud(ctx, T, TAG, PYEL)
    pill(ctx, "BEFORE ALL OF IT", W / 2, 1400, pop(lt, 0.1), size=56, rgb=PBLU)


def e_end(ctx, lt, dur, T):  # «before any of it,» -> bucle
    hero(ctx, T, keyframes(lt, [(0, 1.06), (dur, 1.0)]))


ESCENAS = [(0.0, e_hook), (1.23, e_name), (2.39, e_1990), (5.30, e_capsule), (8.03, e_tm), (9.63, e_capumon),
           (10.97, e_pocket), (12.19, e_child), (13.86, e_bugs), (17.03, e_drbug), (18.60, e_owords),
           (22.54, e_cable), (25.05, e_crawl), (26.82, e_trade), (28.73, e_six), (29.89, e_broke),
           (31.62, e_before), (33.50, e_end)]
HOOK = "POKÉMON WASN'T ITS NAME"
COLA = 0.02
SFX = [(1.25, "pop"), (8.6, "pop"), (27.9, "ding"), (31.2, "pop")]
CTA = 22.6  # justo después del «in other words», sobre el plano de las portátiles (sin pill abajo)


def MINIATURA(ctx):
    bg_arcade(ctx, 1.0, (0.05, 0.05, 0.20), floor=False)
    rays(ctx, W / 2, 1080, 1.0, PYEL, 0.07)
    capsule(ctx, W / 2, 1100, 330, rot=-0.15)
    thumb_circle(ctx, W / 2, 1100, 380, 380)
    thumb_arrow(ctx, 120, 1780, W / 2 - 230, 1350)
    thumb_vignette(ctx)
    thumb_text(ctx, [("POKÉMON'S", WHITE), "FIRST NAME?"], y=330)

"""Behind the HUD · 025 (EN) — Roblox Wasn't Called Roblox At First. Formato historia.
Sin logo de Roblox ni avatares oficiales: cubos isométricos propios, emojis genéricos y nombres en texto.
Datos: Roblox se llamaba al principio Dynablox / DynaBlocks (TechCrunch 2019, Beebom, esports.net, Sportskeeda); lo empezaron
David Baszucki y Erik Cassel en 2004; Cassel había trabajado en Knowledge Revolution, la empresa de Baszucki que hacía
software educativo de física (Interactive Physics) para simular experimentos (TechCrunch, Beebom, esports.net).
El nombre Roblox une «robots» y «blocks» (Beebom, esports.net). Lanzamiento público en 2006."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *  # noqa
from hud import *  # noqa

TAG = "BEHIND THE HUD // FILE 025"
SUBTITULO = subtitulo_hud
RRED = (0.95, 0.22, 0.22)
RBLU = (0.20, 0.55, 1.0)
RGRN = (0.30, 0.85, 0.40)


def cube(ctx, x, y, s, col, a=1.0):
    """Cubo isométrico genérico (bloque de construcción)."""
    if a <= 0.01 or s <= 0.01:
        return
    h = s * 0.58
    def poly(pts, c, k):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path(); fill(ctx, (c[0] * k, c[1] * k, c[2] * k), a)
    top = [(x, y - h), (x + s, y - h / 2), (x, y), (x - s, y - h / 2)]
    left = [(x - s, y - h / 2), (x, y), (x, y + s), (x - s, y + s - h / 2)]
    right = [(x + s, y - h / 2), (x, y), (x, y + s), (x + s, y + s - h / 2)]
    poly(top, col, 1.0); poly(left, col, 0.72); poly(right, col, 0.52)


def tower(ctx, cx, cy, s, T, build=1.0):
    cols = [RRED, RBLU, RGRN, YELLOW, MAGENTA, ORANGE]
    k = 0
    for row, n in enumerate((3, 2, 1)):
        for i in range(n):
            ap = clamp(build * 6 - k)
            dy = -200 * (1 - ease(ap))
            cube(ctx, cx + (i - (n - 1) / 2) * 2 * s, cy - row * s * 1.15 + dy, s, cols[k % 6], ap)
            k += 1


def hero(ctx, T, zoom):
    """Gancho (inicio y final del bucle): torre de bloques + ficha de Roblox."""
    camera(ctx, zoom, W / 2, 960)
    bg_arcade(ctx, T, (0.12, 0.03, 0.05), floor=False)
    rays(ctx, W / 2, 600, T, RRED, 0.07)
    tower(ctx, W / 2, 640, 95, T)
    icon(ctx, "❓", W / 2 + 300, 430, 130, 1.0, rot=0.15)
    ficha(ctx, "ROBLOX", "ROBLOX CORPORATION · 2006", W / 2, 880, 1.0, emoji="🧱", accent=RRED, w=760)
    hud(ctx, T, TAG, RRED)
    pill(ctx, "REAL STORY", W / 2, 1400, 1.0, size=52, rgb=RBLU)


def e_hook(ctx, lt, dur, T):  # «Roblox wasn't called»
    hero(ctx, T, keyframes(lt, [(0, 1.0), (dur, 1.06)]))


def e_name(ctx, lt, dur, T):  # «ROBLOX at first.»  (primer corte ~1,2 s)
    camera(ctx, keyframes(lt, [(0, 1.25), (0.25, 1.0), (dur, 1.05)]), W / 2, 960)
    bg_arcade(ctx, T, (0.14, 0.04, 0.06), floor=False)
    rays(ctx, W / 2, 600, T, RED, 0.08)
    word_tiles(ctx, "ROBLOX", 600, lt, 9, "ROBLOX", RRED, size=130, gap=12)
    x_mark(ctx, W / 2, 600, 250, clamp((lt - 0.3) / 0.25))
    hud(ctx, T, TAG, RED)
    stamp(ctx, "NOT THE FIRST NAME", W / 2, 1400, clamp((lt - 0.2) / 0.25), RED, size=70, rot=-0.06)


def e_dyna(ctx, lt, dur, T):  # «Its first name was DYNABLOX.»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 960)
    bg_arcade(ctx, T, (0.04, 0.06, 0.20), floor=False)
    rays(ctx, W / 2, 600, T, RBLU, 0.09)
    word_tiles(ctx, "DYNABLOX", 600, lt, 9, "DYNABLOX", RBLU, size=104, gap=9)
    hud(ctx, T, TAG, RBLU)
    pill(ctx, "THE FIRST NAME", W / 2, 1400, pop(lt, 0.9), size=58, rgb=RBLU)


def e_notgame(ctx, lt, dur, T):  # «And it didn't even start as a game.»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 960)
    bg_dark(ctx, T)
    gamepad(ctx, W / 2, 620, 1.3, T)
    x_mark(ctx, W / 2, 620, 230, clamp((lt - 0.6) / 0.25))
    hud(ctx, T, TAG, RED)
    stamp(ctx, "NOT A GAME", W / 2, 1400, clamp((lt - 0.7) / 0.25), RED, size=84, rot=-0.06)


def e_dave(ctx, lt, dur, T):  # «Before Roblox, David Baszucki ran a company»
    camera(ctx, keyframes(lt, [(0, 1.05), (dur, 1.0)]), W / 2, 960)
    bg_blueprint(ctx, T)
    icon(ctx, "🏢", W / 2, 560, 330, pop(lt, 0.0))
    text(ctx, "1989", W / 2 + 270, 400, 90, YELLOW, a=pop(lt, 0.6), font="Anton")
    ficha(ctx, "DAVID BASZUCKI", "FOUNDER · CEO", W / 2, 1380, pop(lt, 0.9), emoji="👨‍💼", accent=RBLU, w=820)
    hud(ctx, T, TAG, RBLU)


def e_physics(ctx, lt, dur, T):  # «that made PHYSICS software for schools.»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.07)]), W / 2, 960)
    bg_arcade(ctx, T, (0.04, 0.08, 0.16), floor=False)
    old_pc(ctx, W / 2, 620, 1.1, T)
    p = (lt * 0.9) % 1.0
    circle(ctx, W / 2 - 170 + 340 * p, 560 - 300 * p * (1 - p) * 1.5, 22); fill(ctx, ORANGE)
    hud(ctx, T, TAG, CYAN)
    pill(ctx, "PHYSICS SOFTWARE", W / 2, 1400, pop(lt, 0.2), size=58, rgb=CYAN)


def e_students(ctx, lt, dur, T):  # «Students used it to simulate science experiments.»
    camera(ctx, keyframes(lt, [(0, 1.05), (dur, 1.0)]), W / 2, 960)
    bg_blueprint(ctx, T)
    icon(ctx, "🧑‍🎓", 280, 640, 260, pop(lt, 0.0))
    icon(ctx, "🧪", 640, 560, 200, pop(lt, 0.4))
    icon(ctx, "🧲", 860, 720, 170, pop(lt, 0.7))
    hud(ctx, T, TAG, CYAN)
    pill(ctx, "FOR SCIENCE CLASS", W / 2, 1400, pop(lt, 0.2), size=58, rgb=CYAN)


def e_erik(ctx, lt, dur, T):  # «His engineer there was Erik Cassel.»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 960)
    bg_arcade(ctx, T, (0.05, 0.07, 0.16), floor=False)
    icon(ctx, "🛠️", W / 2, 560, 330, pop(lt, 0.0))
    ficha(ctx, "ERIK CASSEL", "ENGINEER · CO-FOUNDER", W / 2, 1380, pop(lt, 0.4), emoji="👨‍🔧", accent=LIME, w=820)
    hud(ctx, T, TAG, LIME)


def e_2004(ctx, lt, dur, T):  # «In 2004, the two of them started building»
    camera(ctx, keyframes(lt, [(0, 1.05), (dur, 1.0)]), W / 2, 960)
    bg_blueprint(ctx, T)
    calendar_page(ctx, W / 2, 500, 0.8, "THE START", "2004", "TWO GUYS", RRED, pop(lt, 0.0))
    icon(ctx, "👨‍💼", 300, 860, 150, pop(lt, 0.6))
    icon(ctx, "👨‍🔧", 780, 860, 150, pop(lt, 0.8))
    hud(ctx, T, TAG, RRED)


def e_blocks(ctx, lt, dur, T):  # «a world made of physics BLOCKS.»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 960)
    bg_arcade(ctx, T, (0.04, 0.08, 0.16))
    tower(ctx, W / 2, 700, 100, T, build=clamp(lt / 1.4))
    hud(ctx, T, TAG, RGRN)
    pill(ctx, "A WORLD OF BLOCKS", W / 2, 1400, pop(lt, 0.2), size=58, rgb=RGRN)


def e_dynablox(ctx, lt, dur, T):  # «They called it Dynablox.»
    camera(ctx, keyframes(lt, [(0, 1.2), (0.25, 1.0), (dur, 1.05)]), W / 2, 960)
    bg_arcade(ctx, T, (0.04, 0.06, 0.20), floor=False)
    rays(ctx, W / 2, 560, T, RBLU, 0.1)
    text(ctx, "DYNABLOX", W / 2, 560, 170, RBLU, font="Anton")
    cube(ctx, W / 2, 760, 80, RBLU, pop(lt, 0.3))
    hud(ctx, T, TAG, RBLU)
    stamp(ctx, "2004 BETA", W / 2, 1400, clamp((lt - 0.3) / 0.25), YELLOW, size=80, rot=-0.06)


def e_owords(ctx, lt, dur, T):  # «In other words, Roblox was born from school HOMEWORK software.» (2.º gancho)
    camera(ctx, keyframes(lt, [(0, 1.7), (0.3, 1.0), (dur, 1.1)]) + 0.012 * math.sin(T * 45) * (lt < 0.45), W / 2, 960)
    bg_arcade(ctx, T, (0.14, 0.04, 0.06), floor=False)
    rays(ctx, W / 2, 600, T, RRED, 0.12)
    icon(ctx, "📚", W / 2, 620, 420, 1.0)
    for i in range(6):
        a = T * 1.2 + i * math.pi / 3
        cube(ctx, W / 2 + 360 * math.cos(a), 600 + 270 * math.sin(a), 42, [RRED, RBLU, RGRN][i % 3], pop(lt, 0.9 + i * 0.12))
    hud(ctx, T, TAG, RRED)
    stamp(ctx, "BORN FROM HOMEWORK", W / 2, 1400, clamp((lt - 1.4) / 0.25), YELLOW, size=68, rot=-0.06)


def e_newname(ctx, lt, dur, T):  # «Then they picked a new name. So they mashed two words together.» (sin pill: aviso SUBSCRIBE)
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 960)
    bg_dark(ctx, T)
    text(ctx, "NEW NAME?", W / 2, 420, 120, YELLOW, a=pop(lt, 0.0), font="Anton")
    p = ease(clamp((lt - 1.3) / 1.0))
    card(ctx, 300 + 150 * p, 700, 0.75, "🤖", "", RBLU, T, appear=pop(lt, 1.1), rot=-0.08 * (1 - p))
    card(ctx, 780 - 150 * p, 700, 0.75, "🧱", "", RRED, T, appear=pop(lt, 1.2), rot=0.08 * (1 - p))
    hud(ctx, T, TAG, YELLOW)


def e_robots(ctx, lt, dur, T):  # «ROBOTS.»
    camera(ctx, keyframes(lt, [(0, 1.25), (0.2, 1.0), (dur, 1.05)]), W / 2, 960)
    bg_arcade(ctx, T, (0.04, 0.06, 0.20), floor=False)
    rays(ctx, W / 2, 600, T, RBLU, 0.1)
    card(ctx, W / 2, 620, 1.1, "🤖", "ROBOTS", RBLU, T, appear=1.0)
    hud(ctx, T, TAG, RBLU)


def e_blocks2(ctx, lt, dur, T):  # «And BLOCKS.»
    camera(ctx, keyframes(lt, [(0, 1.25), (0.2, 1.0), (dur, 1.05)]), W / 2, 960)
    bg_arcade(ctx, T, (0.14, 0.04, 0.06), floor=False)
    rays(ctx, W / 2, 600, T, RRED, 0.1)
    card(ctx, 300, 640, 0.7, "🤖", "ROBOTS", RBLU, T, appear=1.0, rot=-0.06)
    card(ctx, 780, 620, 1.0, "🧱", "BLOCKS", RRED, T, appear=1.0, rot=0.05)
    hud(ctx, T, TAG, RRED)


def e_merge(ctx, lt, dur, T):  # «Robo, plus blox. Roblox.»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 960)
    bg_arcade(ctx, T, (0.10, 0.04, 0.10), floor=False)
    rays(ctx, W / 2, 620, T, YELLOW, 0.1 * clamp((lt - 1.3) / 0.3))
    text(ctx, "ROBO", 300, 440, 120, RBLU, font="Anton", a=pop(lt, 0.0))
    text(ctx, "+", W / 2, 440, 120, WHITE, font="Anton", a=pop(lt, 0.4))
    text(ctx, "BLOX", 780, 440, 120, RRED, font="Anton", a=pop(lt, 0.6))
    text(ctx, "= ROBLOX", W / 2, 720, 170 * (0.8 + 0.2 * pop(lt, 1.35)), YELLOW, font="Anton", a=pop(lt, 1.35))
    hud(ctx, T, TAG, YELLOW)
    stamp(ctx, "ROBOTS + BLOCKS", W / 2, 1400, clamp((lt - 1.5) / 0.25), YELLOW, size=72, rot=-0.06)


def e_before(ctx, lt, dur, T):  # «And before anyone ever built a single obby, before the avatars,»
    camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 960)
    bg_arcade(ctx, T, (0.12, 0.03, 0.05), floor=False)
    card(ctx, 310, 640, 0.85, "🏁", "OBBY", RGRN, T, appear=pop(lt, 0.4), rot=-0.06)
    card(ctx, 770, 640, 0.85, "🧍", "AVATARS", RBLU, T, appear=pop(lt, 2.4), rot=0.06)
    hud(ctx, T, TAG, RRED)
    pill(ctx, "BEFORE ALL OF IT", W / 2, 1400, pop(lt, 0.1), size=56, rgb=RRED)


def e_end(ctx, lt, dur, T):  # «before any of it,» -> bucle
    hero(ctx, T, keyframes(lt, [(0, 1.06), (dur, 1.0)]))


ESCENAS = [(0.0, e_hook), (1.22, e_name), (2.37, e_dyna), (4.21, e_notgame), (5.78, e_dave), (8.34, e_physics),
           (9.99, e_students), (12.27, e_erik), (14.13, e_2004), (16.18, e_blocks), (17.94, e_dynablox),
           (19.28, e_owords), (23.0, e_newname), (25.96, e_robots), (26.75, e_blocks2), (27.31, e_merge),
           (29.22, e_before), (32.79, e_end)]
HOOK = "ROBLOX WASN'T ITS NAME"
COLA = 0.02
SFX = [(1.25, "pop"), (3.4, "pop"), (25.98, "pop"), (26.77, "pop"), (28.7, "ding")]
CTA = 23.1  # justo después del «in other words», plano del nombre nuevo (sin pill abajo)


def MINIATURA(ctx):
    bg_arcade(ctx, 1.0, (0.12, 0.03, 0.05), floor=False)
    rays(ctx, W / 2, 1080, 1.0, RRED, 0.07)
    tower(ctx, W / 2, 1180, 150, 1.0)
    thumb_circle(ctx, W / 2, 1060, 420, 400)
    thumb_arrow(ctx, 120, 1800, W / 2 - 260, 1380)
    thumb_vignette(ctx)
    thumb_text(ctx, [("ROBLOX'S", WHITE), "FIRST NAME?"], y=330)

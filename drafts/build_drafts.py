"""Builds the three style drafts for Woolbully Wintergames 27.

Usage: python3 build_drafts.py <output-dir>
Every draft has the same content; only the stylesheet differs.
"""
import random
import sys
from pathlib import Path


# ---------------------------------------------------------------- village scene

def build_scene():
    """Returns an inline SVG of a snowy village; colours come from CSS classes."""
    rng = random.Random(27)
    ground = 600
    parts = []

    parts.append('<circle class="s-moon" cx="1190" cy="300" r="52"/>')

    for _ in range(110):
        x = rng.randint(0, 1600)
        y = rng.randint(120, 560)
        r = rng.choice([1.5, 2, 2, 3])
        parts.append(f'<circle class="s-flake" cx="{x}" cy="{y}" r="{r}"/>')

    parts.append(
        '<path class="s-hill" d="M0 520 C200 430 380 470 560 500 '
        'S900 410 1120 470 S1450 430 1600 480 V640 H0Z"/>'
    )

    def tree(x, height):
        half = height * 0.28
        top = ground - height
        tiers = []
        for i in range(3):
            tier_top = top + i * height * 0.22
            tier_bottom = tier_top + height * 0.5
            spread = half * (0.6 + i * 0.2)
            tiers.append(
                f'<polygon class="s-tree" points="{x},{tier_top:.0f} '
                f'{x - spread:.0f},{tier_bottom:.0f} {x + spread:.0f},{tier_bottom:.0f}"/>'
            )
        return "".join(tiers)

    def house(x, width, wall, roof, chimney=False):
        top = ground - wall
        out = []
        if chimney:
            out.append(
                f'<rect class="s-house" x="{x + width * 0.68:.0f}" y="{top - roof * 0.75:.0f}" '
                f'width="14" height="{roof * 0.6:.0f}"/>'
            )
        out.append(f'<rect class="s-house" x="{x}" y="{top}" width="{width}" height="{wall + 60}"/>')
        out.append(
            f'<polygon class="s-house" points="{x - 10},{top} {x + width / 2:.0f},{top - roof} '
            f'{x + width + 10},{top} {x + width},{top + 3} {x},{top + 3}"/>'
        )
        out.append(
            f'<polyline class="s-snow" points="{x - 10},{top} {x + width / 2:.0f},{top - roof} '
            f'{x + width + 10},{top}"/>'
        )
        columns = max(1, int(width // 46))
        gap = width / (columns + 1)
        for column in range(columns):
            if rng.random() < 0.25:
                continue
            window_x = x + gap * (column + 1) - 8
            out.append(
                f'<rect class="s-window" x="{window_x:.0f}" y="{top + 22}" width="16" height="22"/>'
            )
        return "".join(out)

    def tower(x, width, height):
        top = ground - height
        out = [f'<rect class="s-house" x="{x}" y="{top}" width="{width}" height="{height + 60}"/>']
        out.append(
            f'<polygon class="s-house" points="{x - 12},{top} {x + width / 2:.0f},{top - 90} '
            f'{x + width + 12},{top} {x + width},{top + 3} {x},{top + 3}"/>'
        )
        out.append(
            f'<polyline class="s-snow" points="{x - 12},{top} {x + width / 2:.0f},{top - 90} '
            f'{x + width + 12},{top}"/>'
        )
        for row in range(2):
            out.append(
                f'<rect class="s-window" x="{x + width / 2 - 7:.0f}" y="{top + 30 + row * 62}" '
                f'width="14" height="26"/>'
            )
        return "".join(out)

    for x, height in [(40, 150), (250, 110), (470, 170), (1010, 120), (1235, 165), (1545, 140)]:
        parts.append(tree(x, height))

    parts.append(tower(690, 70, 230))
    houses = [
        (90, 140, 90, 80, True),
        (290, 110, 70, 70, False),
        (520, 150, 110, 90, True),
        (780, 210, 130, 110, True),
        (1050, 130, 80, 75, False),
        (1280, 160, 100, 85, True),
        (1440, 100, 65, 60, False),
    ]
    for x, width, wall, roof, chimney in houses:
        parts.append(house(x, width, wall, roof, chimney))

    parts.append(
        '<path class="s-ground" d="M0 612 C260 590 420 618 700 604 '
        'S1200 622 1600 600 V640 H0Z"/>'
    )

    return (
        '<svg class="scene" viewBox="0 0 1600 640" preserveAspectRatio="xMidYMax slice" '
        'aria-hidden="true">' + "".join(parts) + "</svg>"
    )


# ---------------------------------------------------------------- shared content

TICKET_URL = "https://billetfix.dk/da/e/woolbully-wintergames/"
CONTACT_EMAIL = "ulboelleforsamlingshus@gmail.com"

# The ticket page of our own site, which shows the Billetfix shop in a frame.
# Written with "index.html" so the link also works when the files are opened straight from disk.
TICKET_PAGE = "billetter/index.html"

# Categories give the programme pills and the add-ons their colour (classes "cat-..." in the CSS):
# "magic", "bb" (Blood Bowl), "table" (miniature and board games) and "shared" (for everyone).

# The two large game cards: label, title, text and a list of (when, what).
FEATURED_GAMES = [
    ("Hele weekenden", "Magic: The Gathering",
     "Tre drafts i løbet af weekenden, løse spil hele tiden og en Magic-biks med billige kort "
     "fra lokale samlere.",
     [
         ("Fre 19:00–00:00", "Commander Draft – Commander Legends: Battle for Baldur's Gate"),
         ("Lør 12:00–18:00", "Draft – Nauctis: The Sunken Realm"),
         ("Søn 09:30–14:30", "Børnedraft med voksne til at hjælpe"),
     ]),
    ("Lørdag og søndag", "Blood Bowl – Woolbully Sevens Cup",
     "Syv-mands Blood Bowl efter BB2025- og NAF-reglerne. Pointsystemet belønner både touchdowns "
     "og CAS, så et nederlag kan stadig give point. Trænerne stemmer selv om prisen til det bedst "
     "malede hold. Højst 20 trænere efter først til mølle-princippet.",
     [
         ("Lør 09:00", "Tre indledende runder"),
         ("Søndag", "Finale og bronzekamp for de fire bedste hold"),
         ("Søn 14:30", "Præmieuddeling"),
     ]),
]

# The small game cards: label, title, text. The label says when, so it never repeats the title.
SMALL_GAMES = [
    ("Necromunda lørdag 10:00", "Figurspil",
     "Necromunda fra lørdag kl. 10:00 og Trench Crusade. Vi arbejder også på flere systemer."),
    ("Mere info følger", "Rollespil", "Vi planlægger blandt andet D&amp;D og Pirate Borg."),
    ("Lørdag fra 16:00", "Brætspilscafé",
     "Sofaer og masser af spil i hjørnet ved baren. Tag gerne dit eget yndlingsspil med."),
]

# Each day: name, date and a list of (category, time, title, detail).
# A time that is not a clock time (e.g. "Aften") is shown as a dashed pill: the exact time is not set.
DAYS = [
    ("Fredag", "26. februar", [
        ("shared", "17:00", "Dørene åbner", ""),
        ("shared", "Aften", "Aftensmad", ""),
        ("magic", "19:00–00:00", "Commander Draft",
         "Commander Legends: Battle for Baldur's Gate · højst 16"),
    ]),
    ("Lørdag", "27. februar", [
        ("bb", "09:00", "Blood Bowl", "Tre indledende runder"),
        ("table", "10:00", "Necromunda", ""),
        ("magic", "12:00–18:00", "Magic Draft", "Nauctis: The Sunken Realm · højst 32"),
        ("table", "16:00", "Brætspilscaféen åbner", ""),
        ("shared", "Aften", "Aftensmad", ""),
    ]),
    ("Søndag", "28. februar", [
        ("magic", "09:30–14:30", "Børnedraft", "Med voksne til at hjælpe"),
        ("bb", "Søndag", "Blood Bowl", "Finale og bronzekamp"),
        ("bb", "14:30", "Præmieuddeling", "Blood Bowl"),
        ("shared", "15:00–16:00", "Fælles oprydning", "Alle hænder er velkomne"),
    ]),
]

# Prices are the ones on the ticket page. Each ticket: name, subtitle, price, what it includes,
# and a label for the highlighted ticket ("" for the others).
TICKETS = [
    ("Drop in", "1 dag", "155", ["Én valgfri dag: fredag, lørdag eller søndag"], ""),
    ("Partout", "3 dage", "255",
     ["Fredag til søndag", "Aftensmad fredag og lørdag", "Morgenboller lørdag og søndag",
      "Frokost søndag og snacks", "Du støtter Danmarks (måske) eneste non-profit landsby-CON"],
     "Hele weekenden"),
    ("Børnebillet", "Til og med 14 år", "55",
     ["Hele weekenden", "Magic-børnedraft søndag (tilkøb)"], ""),
]

# Each add-on: category, name, detail, price.
ADDONS = [
    ("magic", "Commander Draft", "Fredag · højst 16", "390 kr."),
    ("magic", "Magic Draft", "Lørdag · højst 32", "155 kr."),
    ("magic", "Børnedraft", "Søndag · kræver børnebillet", "155 kr."),
    ("bb", "Blood Bowl Sevens Cup", "Lørdag og søndag · højst 20", "55 kr."),
]

PLACE_NAME = "Ulbølle Forsamlingshus"
PLACE_ADDRESS = "Nyvej 50, 5762 Vester Skerninge"
MAP_URL = ("https://www.google.com/maps/search/?api=1"
           "&query=Ulb%C3%B8lle+Forsamlingshus%2C+Nyvej+50%2C+5762+Vester+Skerninge")

# Each fact: label, headline, text.
PRACTICAL = [
    ("Tider", "Fredag 17:00 – søndag 16:00",
     "Dørene åbner fredag kl. 17:00. Vi slutter søndag med fælles oprydning kl. 15:00–16:00."),
    ("Tilmelding", "Senest 12. februar 2027",
     "Billetter og tilkøb til turneringerne købes på Billetfix."),
    ("Mad og drikke", "Mad er med i partoutbilletten",
     "Aftensmad fredag og lørdag, morgenboller lørdag og søndag, frokost søndag og snacks. "
     "Baren er åben hele weekenden."),
    ("Børn", "Børnedraft søndag",
     "Børnebilletten gælder til og med 14 år. Ud over Magic-børnedraften er der ikke planlagte "
     "aktiviteter for børn."),
]


def build_practical():
    """Returns the practical info: a highlighted card for the place and a grid of fact cards."""
    facts = "".join(
        f'<div class="fact"><p class="fact-label">{label}</p><h3>{headline}</h3><p>{text}</p></div>'
        for label, headline, text in PRACTICAL
    )
    return f"""
    <div class="practical">
      <div class="place">
        <span class="tag">Sted</span>
        <h3>{PLACE_NAME}</h3>
        <p>{PLACE_ADDRESS}</p>
        <p class="buttons"><a class="btn btn-place" href="{MAP_URL}" target="_blank" rel="noopener">Find vej</a></p>
      </div>
      <div class="facts-grid">{facts}</div>
    </div>
"""


# Short explanations for newcomers: title and text. The texts are the organisers' own, from the
# page of the previous Woolbully (forsamlingshus.ulbølle.net/woolbully).
EXPLANATIONS = [
    ("Magic: The Gathering",
     "Magic: The Gathering er et strategisk kortspil, hvor spillere træder i rollen som planeswalkere: "
     "magtfulde troldmænd, der kæmper mod hinanden med formularer, væsener og artefakter. Ved at bygge "
     "deres egne decks og bruge taktik kan spillere skabe uendelige kombinationer."),
    ("Draft",
     "Draft er en spilform, hvor spillerne åbner boosterpakker én ad gangen og på skift vælger ét kort, "
     "før resten af pakken sendes videre. Til sidst bygger hver spiller et deck ud fra de valgte kort. "
     "Alle, der kender spillets grundlæggende regler, kan være med."),
    ("Commander",
     "En spilform, hvor man typisk spiller 4 spillere mod hinanden med 100 kort og en særlig Commander, "
     "der bestemmer deckets farver og strategi. Formatet har mere liv og fokus på sjove kombinationer "
     "og store plays end almindelige 1-mod-1-spil."),
    ("Blood Bowl",
     "Blood Bowl er fantasy-udgaven af amerikansk fodbold eller rugby. Orker og elvere, dværge og "
     "zombier slår, sparker, hopper og danser deres vej mod modstanderens målfelt. Spillet er baseret "
     "på Games Workshops Warhammer-verden. I 7s (Sevens) spiller man med mindre erfarne hold, kortere "
     "kampe og flere ulykker."),
    ("Trench Crusade",
     "Trench Crusade er et nyt og spændende figurspil. Spillet foregår i en alternativ version af "
     "Første Verdenskrig og kombinerer elementer af skærmydsler, horror og en dyb, religiøs alternativ "
     "historie. Forskellige faktioner sender krigsenheder ud på farlige missioner i skyttegravene for "
     "at finde værdifulde genstande og bekæmpe modstandere."),
    ("Pirate Borg",
     "Et regel-let rollespil i en mørk og vanvittig udgave af Caribien, som vi kender det fra tiden "
     "med kapere og evige kampe for kontrol mellem englændere, spaniere og franskmænd. Rul en pirat, "
     "gør dig klar til kamp (og skørbug), og forvent et humoristisk og drabeligt eventyr til søs!"),
]


def build_explanations():
    """Returns the newcomers' section: the ram mascot next to a fold-out explanation per game."""
    # The first explanation starts unfolded, so visitors see what the list is.
    items = ""
    for index, (title, text) in enumerate(EXPLANATIONS):
        opened = " open" if index == 0 else ""
        items += f"<details{opened}><summary>{title}</summary><p>{text}</p></details>"
    return f"""
    <div class="newcomers">
      <div class="mascot-panel">
        <img class="mascot" src="vaedder.png" alt="Woolbully-vædderen med kaffekop og terninger" width="420" height="782">
      </div>
      <div class="explanations">{items}</div>
    </div>
"""


def build_games():
    """Returns the game cards: two large ones with their events, then the small ones."""
    out = ""
    for label, title, text, events in FEATURED_GAMES:
        rows = "".join(f"<li><b>{when}</b><span>{what}</span></li>" for when, what in events)
        out += (
            f'<article class="game game-feature"><span class="tag">{label}</span><h3>{title}</h3>'
            f'<p>{text}</p><ul class="events">{rows}</ul></article>'
        )
    for label, title, text in SMALL_GAMES:
        out += (
            f'<article class="game"><span class="tag">{label}</span><h3>{title}</h3>'
            f"<p>{text}</p></article>"
        )
    return f'<div class="games">{out}</div>'


def build_programme():
    """Returns one framed card per day with a coloured time pill per activity."""
    days = ""
    for name, date, items in DAYS:
        rows = ""
        for category, time, title, detail in items:
            pill_class = "pill" if time[0].isdigit() else "pill pill-open"
            small = f"<small>{detail}</small>" if detail else ""
            rows += (
                f'<li class="cat-{category}"><span class="{pill_class}">{time}</span>'
                f"<div><strong>{title}</strong>{small}</div></li>"
            )
        days += f'<div class="day"><h3>{name}</h3><p class="day-date">{date}</p><ul>{rows}</ul></div>'
    return f'<div class="days">{days}</div>'


def build_prices():
    """Returns the ticket cards, the add-ons and a button to the ticket page."""
    tickets = ""
    for name, subtitle, price, includes, label in TICKETS:
        tag = f'<span class="tag">{label}</span>' if label else ""
        ticket_class = "ticket ticket-best" if label else "ticket"
        items = "".join(f"<li>{item}</li>" for item in includes)
        tickets += (
            f'<article class="{ticket_class}">{tag}<h3>{name}</h3><p class="ticket-sub">{subtitle}</p>'
            f'<p class="amount">{price}<small>kr.</small></p><ul>{items}</ul></article>'
        )
    addons = "".join(
        f'<li class="cat-{category}"><strong>{name}</strong><small>{detail}</small><b>{price}</b></li>'
        for category, name, detail, price in ADDONS
    )
    return f"""
    <div class="ticket-cards">{tickets}</div>
    <h3 class="addons-title">Tilkøb</h3>
    <p class="price-note">Lægges oven i en adgangsbillet</p>
    <ul class="addons">{addons}</ul>
    <p class="price-note">Sidste tilmelding er 12. februar 2027.</p>
    <p class="buttons price-cta"><a class="btn btn-primary" href="{TICKET_PAGE}">Køb billet</a></p>
"""


def build_nav(home=""):
    """Returns the top menu. `home` is the path back to the front page ("" on the front page itself)."""
    tickets = TICKET_PAGE if home == "" else "index.html"
    return f"""
<header class="nav">
  <a class="brand" href="{home}#top">Woolbully Wintergames <b>27</b></a>
  <nav>
    <a href="{home}#spil">Spil</a>
    <a href="{home}#program">Program</a>
    <a href="{home}#priser">Priser</a>
    <a href="{home}#praktisk">Praktisk</a>
    <a class="nav-cta" href="{tickets}">Billetter</a>
  </nav>
</header>
"""


FOOTER = """
<footer>
  <p>Woolbully Wintergames 27 · Ulbølle Forsamlingshus · 26.–28. februar 2027</p>
  <p class="disclaimer">Vi er ikke tilknyttet spillenes udgivere; alle spilnavne tilhører deres
    respektive ejere.</p>
</footer>
"""


def build_ticket_body():
    """Returns the body of the ticket page: the Billetfix shop in a frame.

    The ticket page loads the "iframe-resizer" helper (version 4), so the same version on our
    side lets the frame grow to fit its content.
    """
    return f"""
{build_nav(home="../index.html")}
<main>
  <section class="block tickets">
    <h1 class="heading">Billetter</h1>
    <p class="tickets-intro">Billetter og tilkøb til turneringerne købes hos Billetfix.
      Sidste tilmelding er 12. februar 2027.</p>
    <p class="tickets-intro">Virker det ikke her på siden?
      <a href="{TICKET_URL}" target="_blank" rel="noopener">Åbn Billetfix i en ny fane</a>.</p>
    <div class="ticket-frame">
      <iframe id="billetfix" src="{TICKET_URL}" title="Køb billet på Billetfix"></iframe>
    </div>
    <p class="contact">Spørgsmål? Skriv til <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></p>
  </section>
</main>
<script src="https://unpkg.com/iframe-resizer@4.3.2/js/iframeResizer.min.js"></script>
<script>iFrameResize({{ checkOrigin: false }}, '#billetfix');</script>
{FOOTER}
"""


# One design per divider, so no two look alike. A design is a list of bands; a band is a curve and
# the number of parallel lines drawn along it. Curves are drawn in a box 1200 wide and 130 high.
DIVIDERS = [
    # a long S: starts high, sinks, and rises again
    [("M 0 12 C 260 8 380 78 640 72 S 1000 10 1200 40", 6)],
    # one arch over the middle
    [("M 0 70 C 300 78 420 8 600 8 S 900 78 1200 66", 6)],
    # quick, even ripples
    [("M 0 40 C 60 14 140 14 200 40 S 340 66 400 40 S 540 14 600 40 S 740 66 800 40 "
      "S 940 14 1000 40 S 1140 66 1200 40", 6)],
    # two short bands that pass each other, each ending in the open
    [("M 0 50 C 220 62 420 26 720 12", 3), ("M 480 92 C 700 64 960 74 1200 44", 3)],
]

# Gives the lines a slightly uneven edge, as if drawn by hand with a thick pen.
ROUGH_PEN_FILTER = (
    '<filter id="rough-pen" x="-2%" y="-25%" width="104%" height="150%">'
    '<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="7" result="noise"/>'
    '<feDisplacementMap in="SourceGraphic" in2="noise" scale="5"/>'
    "</filter>"
)


def build_divider(number):
    """Returns divider `number` (0-3) for the top edge of a section: bands of parallel, waving lines
    from edge to edge, inspired by the red line ornaments on the assembly hall's own website.

    The lines of a band are the same curve, each moved 9 units further down. The drawing is
    stretched to the page width; "non-scaling-stroke" keeps the lines equally thick at every width.
    """
    lines = ""
    for curve, line_count in DIVIDERS[number]:
        for index in range(line_count):
            lines += (
                f'<path vector-effect="non-scaling-stroke" d="{curve}" '
                f'transform="translate(0 {index * 9})"/>'
            )
    # The filter is defined once, in the first divider, and used by all of them.
    definition = f"<defs>{ROUGH_PEN_FILTER}</defs>" if number == 0 else ""
    return (
        '<svg class="divider" viewBox="0 0 1200 130" preserveAspectRatio="none" aria-hidden="true">'
        f'{definition}<g filter="url(#rough-pen)">{lines}</g></svg>'
    )


def build_body(note=None):
    """Returns the page body. `note` is the yellow draft banner; the published site has none."""
    banner = f'<p class="draftnote">{note}</p>' if note else ""

    return f"""
{banner}

{build_nav()}

<main id="top">
  <section class="hero">
    <div class="hero-text">
      <p class="kicker">Landsby-CON i Ulbølle Forsamlingshus · 26.–28. februar 2027</p>
      <h1><span class="t1">Woolbully</span> <span class="t2">Wintergames</span> <span class="t3">27</span></h1>
      <p class="lead">Woolbully er tilbage! Fra fredag til søndag bliver Ulbølle Forsamlingshus fyldt med
        kort, terninger, figurer og brætspil. Vi spiller Magic, Blood Bowl, rollespil og figurspil, og der er
        brætspilscafé, hjemmelavet mad og masser af hygge. Alle kan være med – store som små, nye som
        garvede spillere.</p>
      <p class="buttons">
        <a class="btn btn-primary" href="{TICKET_PAGE}">Køb billet</a>
        <a class="btn btn-secondary" href="#program">Se programmet</a>
      </p>
    </div>
    {build_scene()}
  </section>

  <section class="facts">
    <div><h2>Hvornår</h2><p>Fredag 26. – søndag 28. februar 2027</p></div>
    <div><h2>Hvor</h2><p>Ulbølle Forsamlingshus</p></div>
    <div><h2>Pris</h2><p>Partout 255 kr. · én dag 155 kr.</p></div>
  </section>

  <section class="block" id="spil">
    <h2 class="heading">Hvad kan du spille?</h2>
    {build_games()}
  </section>

  <section class="block alt" id="om-spillene">
    {build_divider(0)}
    <h2 class="heading">Ny til spillene?</h2>
    {build_explanations()}
  </section>

  <section class="block" id="program">
    {build_divider(1)}
    <h2 class="heading">Program</h2>
    {build_programme()}
  </section>

  <section class="block alt" id="priser">
    {build_divider(2)}
    <h2 class="heading">Priser</h2>
    {build_prices()}
  </section>

  <section class="block" id="praktisk">
    {build_divider(3)}
    <h2 class="heading">Praktisk info</h2>
    {build_practical()}
  </section>

  <section class="block cta" id="billetter">
    <h2 class="heading">Vil du med?</h2>
    <p>Billetter og tilkøb til turneringerne købes på Billetfix. Sidste tilmelding er 12. februar 2027.</p>
    <p class="see-you">Vi ses i varmen!</p>
    <p class="buttons"><a class="btn btn-primary" href="{TICKET_PAGE}">Køb billet</a></p>
    <p class="contact">Spørgsmål? Skriv til <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></p>
  </section>
</main>

{FOOTER}
"""


# ---------------------------------------------------------------- styles

BASE_CSS = """
*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: 3rem; }
body { margin: 0; background: var(--bg); color: var(--fg); font-family: var(--font-body);
  font-size: 1.0625rem; line-height: 1.6; }
a { color: inherit; }
h1, h2, h3 { font-family: var(--font-display); margin: 0; line-height: 1.1; }
p { margin: 0; }

.draftnote { background: #fff3b0; color: #3a2f00; font: 0.85rem/1.4 system-ui, sans-serif;
  padding: 6px 16px; text-align: center; }

.nav { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;
  gap: 8px 24px; padding: 14px clamp(16px, 5vw, 64px); background: var(--nav-bg); color: var(--nav-fg);
  position: sticky; top: 0; z-index: 10; box-shadow: 0 2px 10px rgba(0, 0, 0, 0.35); }
.brand { font-family: var(--font-display); font-size: 1.35rem; text-decoration: none; }
.brand b { color: var(--accent); }
.nav nav { display: flex; flex-wrap: wrap; gap: 6px 22px; align-items: center; }
.nav nav a { text-decoration: none; font-family: var(--font-ui); font-size: 0.95rem; }
.nav nav a:hover { text-decoration: underline; }

.hero { overflow: hidden; display: flex; flex-direction: column;
  background: var(--sky); color: var(--hero-fg); }
.scene { display: block; width: 100%; height: clamp(220px, 34vw, 500px); margin-top: -24px; }
.hero-text { position: relative; z-index: 1; width: 100%; padding: clamp(40px, 7vw, 88px) clamp(16px, 5vw, 64px) 0; }
.kicker { font-family: var(--font-ui); letter-spacing: 0.12em; text-transform: uppercase; font-size: 0.9rem; }
h1 { font-size: clamp(2.9rem, 9vw, 7rem); margin: 0.15em 0 0.2em; }
h1 .t1 { display: block; }
.lead { max-width: 34em; font-size: clamp(1.05rem, 2vw, 1.3rem); }
.buttons { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 1.4em; }
.btn { display: inline-block; padding: 0.7em 1.4em; text-decoration: none; font-family: var(--font-ui);
  font-weight: 700; border: 2px solid var(--accent); }
.btn-primary { background: var(--accent); color: var(--accent-fg); }
.btn-secondary { background: var(--btn2-bg); color: var(--btn2-fg); border-color: var(--btn2-fg); }

.s-flake { fill: var(--flake); }
.s-moon { fill: var(--moon); }
.s-hill { fill: var(--hill); }
.s-tree { fill: var(--tree); }
.s-house { fill: var(--house); }
.s-window { fill: var(--window); }
.s-ground { fill: var(--ground); }
.s-snow { fill: none; stroke: var(--roof-snow); stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }

.facts { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 20px;
  padding: 28px clamp(16px, 5vw, 64px); background: var(--facts-bg); color: var(--facts-fg); }
.facts h2 { font-family: var(--font-ui); font-size: 0.8rem; letter-spacing: 0.14em;
  text-transform: uppercase; color: var(--facts-label); margin-bottom: 4px; }
.facts p { font-family: var(--font-display); font-size: 1.3rem; line-height: 1.25; }

.block { padding: clamp(48px, 8vw, 88px) clamp(16px, 5vw, 64px); }
:root { --line: color-mix(in srgb, currentColor 25%, transparent);
  --frame: color-mix(in srgb, var(--accent) 55%, transparent);
  --divider: #b8482f;
  --panel: var(--alt-bg); --panel-fg: var(--alt-fg);
  --inset: rgba(0, 0, 0, 0.18); --inset-strong: rgba(0, 0, 0, 0.25);
  --c-magic: #e3a23c; --c-bb: #d2674a; --c-table: #86b3a4; --c-shared: #c9b78f; --pill-fg: #2a1b10; }
.cat-magic { --c: var(--c-magic); } .cat-bb { --c: var(--c-bb); }
.cat-table { --c: var(--c-table); } .cat-shared { --c: var(--c-shared); }
.block ul { margin-top: 0; margin-bottom: 0; padding: 0; list-style: none; }
.block { position: relative; }
.block > .divider { position: absolute; left: 0; top: -65px; width: 100%; height: 130px; max-width: none; margin: 0;
  fill: none; stroke: var(--divider); stroke-width: 4.5; stroke-linecap: round; pointer-events: none; z-index: 1; }
.block:has(> .divider) { padding-top: clamp(96px, 11vw, 128px); }
/* The upper half of a divider lies over the end of the section before it, so that section needs room below its last element. */
.block:has(+ .block > .divider) { padding-bottom: clamp(100px, 11vw, 128px); }
.block > * { max-width: 1180px; margin-left: auto; margin-right: auto; }
.heading { font-size: clamp(2rem, 4.5vw, 3rem); margin-bottom: 0.8em; text-align: center; }
.alt { background: var(--alt-bg); color: var(--alt-fg); }

.tag { display: inline-block; background: var(--tag-bg); color: var(--tag-fg);
  font-family: var(--font-ui); font-size: 0.75rem; font-weight: 700; letter-spacing: 0.16em;
  text-transform: uppercase; padding: 3px 10px; }

.games { display: grid; grid-template-columns: repeat(6, 1fr); gap: 22px; }
.game { grid-column: span 2; background: var(--panel); color: var(--panel-fg); border: 1px solid var(--frame);
  border-radius: 12px; padding: 24px 26px; }
.game-feature { grid-column: span 3; padding: 30px 32px; }
.game h3 { font-size: 1.6rem; margin: 10px 0 8px; }
.game-feature h3 { font-size: 2.3rem; }
.events { border-top: 1px solid var(--line); }
.game .events { margin-top: 16px; }
.events li { display: grid; grid-template-columns: 9.5em 1fr; gap: 10px; padding: 8px 0;
  border-bottom: 1px solid var(--line); }
.events b { font-family: var(--font-ui); font-size: 0.95rem; letter-spacing: 0.04em; color: var(--accent); }
@media (max-width: 900px) {
  .game, .game-feature { grid-column: span 6; }
}
@media (max-width: 480px) {
  .events li { grid-template-columns: 1fr; gap: 0; }
}

.pill { display: inline-block; text-align: center; border-radius: 999px; padding: 1px 10px; white-space: nowrap;
  font-family: var(--font-ui); font-size: 0.92rem; font-weight: 700; letter-spacing: 0.03em;
  background: var(--c); color: var(--pill-fg); }
.pill-open { background: transparent; color: inherit; opacity: 0.75; border: 1px dashed var(--line); }

.days { display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 24px; }
.day { border: 1px solid var(--frame); border-radius: 14px; padding: 26px 26px 18px; background: var(--inset); }
.day h3 { font-size: 2.1rem; text-align: center; }
.day-date { text-align: center; font-family: var(--font-ui); font-size: 0.95rem; letter-spacing: 0.12em;
  text-transform: uppercase; color: var(--accent); padding-bottom: 16px; margin-bottom: 6px;
  border-bottom: 1px solid var(--line); }
.day li { display: grid; grid-template-columns: 7.2em 1fr; gap: 14px; align-items: start; padding: 11px 0;
  border-bottom: 1px solid var(--line); }
.day li:last-child { border-bottom: 0; }
.day strong { display: block; line-height: 1.35; }
.day small { display: block; opacity: 0.75; font-size: 0.95rem; line-height: 1.4; }

.ticket-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 24px; }
.ticket { position: relative; display: flex; flex-direction: column; text-align: center;
  border: 1px solid var(--frame); border-radius: 14px; padding: 28px 26px; background: var(--inset); }
.ticket-best { background: var(--card-bg); color: var(--card-fg); border-color: var(--card-bg); }
.ticket .tag { position: absolute; top: 0; left: 50%; transform: translate(-50%, -50%); white-space: nowrap; }
.ticket h3 { font-size: 1.9rem; }
.ticket-sub { font-family: var(--font-ui); font-size: 0.95rem; letter-spacing: 0.1em; text-transform: uppercase;
  opacity: 0.8; }
.amount { font-family: var(--font-display); font-weight: 800; font-size: 4rem; line-height: 1;
  margin: 14px 0 2px; color: var(--accent); }
.ticket-best .amount { color: var(--tag-bg); }
.amount small { font-family: var(--font-ui); font-size: 1.1rem; margin-left: 4px; }
.ticket ul { flex: 1; margin-top: 16px; padding-top: 14px; border-top: 1px solid var(--line); text-align: left; }
.ticket li { position: relative; padding: 3px 0 3px 1.3em; line-height: 1.4; }
.ticket li::before { content: '✦'; position: absolute; left: 0; top: 0.45em; font-size: 0.8em; color: var(--accent); }
.ticket-best li::before { color: var(--tag-bg); }

.addons-title { text-align: center; font-size: 1.9rem; margin-top: 44px; margin-bottom: 6px; }
.addons { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; }
.addons li { display: grid; grid-template-columns: 1fr auto; gap: 2px 12px; align-items: center;
  border-left: 5px solid var(--c); border-radius: 0 10px 10px 0; background: var(--inset-strong); padding: 14px 16px; }
.addons strong { line-height: 1.3; }
.addons small { grid-column: 1; opacity: 0.75; font-size: 0.95rem; line-height: 1.3; }
.addons b { grid-row: 1 / span 2; grid-column: 2; font-family: var(--font-display); font-weight: 800;
  font-size: 1.7rem; line-height: 1; color: var(--accent); white-space: nowrap; }
.price-note { text-align: center; opacity: 0.8; margin-bottom: 20px; }
.addons + .price-note { margin-top: 22px; margin-bottom: 0; }
.price-cta { justify-content: center; }

.newcomers { display: grid; grid-template-columns: minmax(170px, 290px) 1fr; gap: clamp(24px, 5vw, 64px);
  align-items: center; }
.mascot-panel { background: var(--card-bg); border-radius: 14px; padding: 18px; }
.mascot { display: block; width: 100%; height: auto; max-height: 560px; object-fit: contain; }
.explanations details { border-bottom: 1px solid var(--line); }
.explanations details:first-child { border-top: 1px solid var(--line); }
.explanations summary { display: flex; justify-content: space-between; align-items: center; gap: 16px;
  padding: 14px 0; cursor: pointer; list-style: none; font-family: var(--font-display); font-size: 1.6rem; }
.explanations summary::-webkit-details-marker { display: none; }
.explanations summary::after { content: '+'; font-family: var(--font-ui); font-size: 1.5rem; color: var(--accent); }
.explanations details[open] summary::after { content: '–'; }
.explanations p { padding: 0 2.5em 18px 0; }
@media (max-width: 700px) {
  .newcomers { grid-template-columns: 1fr; }
  .mascot { max-height: 300px; }
}

.practical { display: grid; grid-template-columns: minmax(260px, 1fr) 2fr; gap: 24px; align-items: stretch; }
.place { display: flex; flex-direction: column; justify-content: center; align-items: flex-start;
  background: var(--card-bg); color: var(--card-fg); border-radius: 14px; padding: 32px 30px; }
.place h3 { font-size: 2.3rem; margin: 12px 0 6px; }
.btn-place { background: transparent; color: inherit; border-color: currentColor; }
.facts-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 24px; }
.fact { border: 1px solid var(--frame); border-radius: 14px; padding: 22px 26px; background: var(--inset); }
.fact-label { font-family: var(--font-ui); font-size: 0.95rem; letter-spacing: 0.12em; text-transform: uppercase;
  color: var(--accent); }
.fact h3 { font-size: 1.6rem; margin: 4px 0 8px; }
.fact p:last-child { font-size: 1.05rem; opacity: 0.85; }
@media (max-width: 900px) {
  .practical { grid-template-columns: 1fr; }
}
@media (max-width: 560px) {
  .facts-grid { grid-template-columns: 1fr; }
}

.cta { text-align: center; background: var(--cta-bg); color: var(--cta-fg); }
.cta .buttons { justify-content: center; }
.contact { margin-top: 1.2em; }
.see-you { font-family: var(--font-display); font-size: 1.8rem; margin-top: 0.5em; }
.tickets { padding-top: clamp(32px, 5vw, 56px); }
.tickets h1.heading { margin-top: 0; text-shadow: none; font-weight: 500; line-height: 1.1; }
.tickets-intro { text-align: center; margin-bottom: 0.5em; }
.tickets .contact { text-align: center; }
.ticket-frame { margin-top: 28px; background: #ffffff; border-radius: 6px; overflow: hidden; }
.ticket-frame iframe { display: block; width: 100%; min-height: 900px; border: 0; }
footer { padding: 26px 16px; text-align: center; font-family: var(--font-ui); font-size: 0.9rem;
  background: var(--nav-bg); color: var(--nav-fg); }
.disclaimer { margin-top: 6px; opacity: 0.7; font-size: 0.8rem; }
"""

THEMES = {
    "a-frost": {
        "label": "Udkast A – Frost",
        "summary": "Tættest på dine eksempler: sort menu, isblå forside, sorte kort med orange mærkater.",
        "fonts": "family=Barlow+Condensed:wght@600;800&family=Open+Sans:wght@400;700",
        "css": """
:root { --font-display: 'Barlow Condensed', sans-serif; --font-body: 'Open Sans', sans-serif;
  --font-ui: 'Open Sans', sans-serif;
  --bg: #ffffff; --fg: #14161c; --accent: #e2531f; --accent-fg: #ffffff;
  --nav-bg: #0c0e13; --nav-fg: #ffffff;
  --sky: linear-gradient(#0d1f4a 0%, #2a5fa8 62%, #86bde6 100%); --hero-fg: #ffffff;
  --btn2-bg: #ffffff; --btn2-fg: #14161c;
  --flake: rgba(255,255,255,0.8); --moon: #e9f4ff; --hill: #214b8c; --tree: #0d2350;
  --house: #0a1a3d; --window: #ffd27a; --ground: #ffffff; --roof-snow: #e9f4ff;
  --facts-bg: #0c0e13; --facts-fg: #ffffff; --facts-label: #ff8a5c;
  --alt-bg: #eef2f7; --alt-fg: #14161c;
  --card-bg: #000000; --card-fg: #ffffff; --art-bg: linear-gradient(135deg, #17366f, #3f7fc4); --art-fg: #e9f4ff;
  --tag-bg: #e2531f; --tag-fg: #ffffff; --cta-bg: #0d1f4a; --cta-fg: #ffffff; }
h1, .heading, .card h3, .day h3, .brand { text-transform: uppercase; font-weight: 800; }
.hero { text-align: center; }
h1 { line-height: 0.92; background: linear-gradient(#ffffff 35%, #9bd0ff); -webkit-background-clip: text;
  background-clip: text; color: transparent;
  filter: drop-shadow(0 3px 0 #123a80) drop-shadow(0 0 14px rgba(120,190,255,0.7)); }
.lead { margin: 0 auto; font-weight: 700; }
.hero .buttons { justify-content: center; }
.btn { border-radius: 4px; text-transform: uppercase; letter-spacing: 0.04em; }
.card { border-radius: 14px; }
""",
    },
    "b-kroen": {
        "label": "Udkast B – Kroen",
        "summary": "Varm landsbykro: mørkt træ, pergamentkort, rav og vinrød, gotisk skrift i overskrifterne.",
        "fonts": "family=Grenze+Gotisch:wght@500;800&family=Alegreya:ital,wght@0,400;0,700;1,400&family=Alegreya+Sans+SC:wght@500;700",
        "css": """
:root { --font-display: 'Grenze Gotisch', serif; --font-body: 'Alegreya', serif;
  --font-ui: 'Alegreya Sans SC', sans-serif;
  --bg: #20150d; --fg: #f1e3c4; --accent: #e3a23c; --accent-fg: #22150b;
  --nav-bg: #140c07; --nav-fg: #f1e3c4;
  --sky: linear-gradient(#1a1430 0%, #4a2a45 50%, #c96f35 86%, #f0b25a 100%); --hero-fg: #fff3d9;
  --btn2-bg: transparent; --btn2-fg: #fff3d9;
  --flake: rgba(255,243,217,0.75); --moon: #ffe7b0; --hill: #3a2340; --tree: #1b1020;
  --house: #170d12; --window: #ffbf4d; --ground: #20150d; --roof-snow: #f3e6cf;
  --facts-bg: #2c1d12; --facts-fg: #f1e3c4; --facts-label: #e3a23c;
  --alt-bg: #2c1d12; --alt-fg: #f1e3c4;
  --card-bg: #ecdcb6; --card-fg: #2a1b10; --art-bg: #d9c391; --art-fg: #5a2416;
  --tag-bg: #8a2c1a; --tag-fg: #fbeed2; --cta-bg: #8a2c1a; --cta-fg: #fbeed2; }
body { font-size: 1.15rem; }
h1 { font-weight: 800; line-height: 0.9; text-shadow: 0 4px 0 #1a0f14, 0 0 30px rgba(240,178,90,0.45); }
h1 .t3 { color: var(--accent); }
.heading, h3, .brand, .facts p { font-weight: 500; }
.btn { border-radius: 2px; font-size: 1.1rem; letter-spacing: 0.06em; }
.heading::after { content: ''; display: block; width: 120px; height: 3px; margin: 14px auto 0;
  background: var(--accent); }
.cta .btn-primary { background: #fbeed2; border-color: #fbeed2; }
""",
    },
    "b-kroen-lys": {
        "label": "Udkast B – Kroen, lys",
        "summary": "Kroen med lyse pergamentsider: mørk top og bund, vinrøde detaljer, vædderen tegnet direkte på siden.",
        "fonts": "family=Grenze+Gotisch:wght@500;800&family=Alegreya:ital,wght@0,400;0,700;1,400&family=Alegreya+Sans+SC:wght@500;700",
        "css": """
:root { --font-display: 'Grenze Gotisch', serif; --font-body: 'Alegreya', serif;
  --font-ui: 'Alegreya Sans SC', sans-serif;
  --bg: #dfcb9d; --fg: #2a1b10; --accent: #e3a23c; --accent-fg: #22150b;
  --nav-bg: #140c07; --nav-fg: #f1e3c4;
  --sky: linear-gradient(#1a1430 0%, #4a2a45 50%, #c96f35 86%, #f0b25a 100%); --hero-fg: #fff3d9;
  --btn2-bg: transparent; --btn2-fg: #fff3d9;
  --flake: rgba(255,243,217,0.75); --moon: #ffe7b0; --hill: #3a2340; --tree: #1b1020;
  --house: #170d12; --window: #ffbf4d; --ground: #20150d; --roof-snow: #f3e6cf;
  --facts-bg: #2c1d12; --facts-fg: #f1e3c4; --facts-label: #e3a23c;
  --alt-bg: #dfcb9d; --alt-fg: #2a1b10;
  --card-bg: #2c1d12; --card-fg: #f1e3c4; --art-bg: #d9c391; --art-fg: #5a2416;
  --tag-bg: #8a2c1a; --tag-fg: #fbeed2; --cta-bg: #8a2c1a; --cta-fg: #fbeed2; }
body { font-size: 1.15rem; }
h1 { font-weight: 800; line-height: 0.9; text-shadow: 0 4px 0 #1a0f14, 0 0 30px rgba(240,178,90,0.45); }
h1 .t3 { color: var(--accent); }
.heading, h3, .brand, .facts p { font-weight: 500; }
.btn { border-radius: 2px; font-size: 1.1rem; letter-spacing: 0.06em; }
.heading::after { content: ''; display: block; width: 120px; height: 3px; margin: 14px auto 0;
  background: var(--accent); }
.cta .btn-primary { background: #fbeed2; border-color: #fbeed2; }
/* Light pages: every section shares one parchment colour, panels are a shade lighter. */
:root { --panel: #ecdcb6; --panel-fg: #2a1b10; --inset: #ecdcb6; --inset-strong: #ecdcb6; --c-shared: #b39764; }
/* On parchment the accent is wine red; amber stays for the dark top, the facts bar and the closing section. */
.block:not(.cta) { --accent: #8a2c1a; --accent-fg: #fbeed2; }
/* The two highlighted cards are dark wood here, so their accents are amber again. */
.ticket-best .amount, .ticket-best li::before { color: #e3a23c; }
/* The ram is drawn straight on the page; vaedder.png has its paper tinted to the page colour #dfcb9d. */
.mascot-panel { background: none; padding: 0; }
""",
    },
    "c-kroeniken": {
        "label": "Udkast C – Krøniken",
        "summary": "Lyst middelalderhåndskrift: pergament, blæk, rødt og blåt, store begyndelsesbogstaver.",
        "fonts": "family=Almendra:wght@400;700&family=Almendra+SC&family=IM+Fell+English:ital@0;1",
        "css": """
:root { --font-display: 'Almendra', serif; --font-body: 'IM Fell English', serif;
  --font-ui: 'Almendra SC', serif;
  --bg: #f2e7cd; --fg: #2a1f14; --accent: #a5301b; --accent-fg: #fbf3df;
  --nav-bg: #f2e7cd; --nav-fg: #2a1f14;
  --sky: linear-gradient(#f2e7cd 0%, #ead9b3 100%); --hero-fg: #2a1f14;
  --btn2-bg: transparent; --btn2-fg: #23457a;
  --flake: rgba(35,69,122,0.35); --moon: #c9992f; --hill: #d8c08c; --tree: #23457a;
  --house: #2a1f14; --window: #c9992f; --ground: #f2e7cd; --roof-snow: #fbf3df;
  --facts-bg: #23457a; --facts-fg: #fbf3df; --facts-label: #e6c56e;
  --alt-bg: #ead9b3; --alt-fg: #2a1f14;
  --card-bg: #fbf3df; --card-fg: #2a1f14; --art-bg: #fbf3df; --art-fg: #a5301b;
  --tag-bg: #23457a; --tag-fg: #fbf3df; --cta-bg: #2a1f14; --cta-fg: #f2e7cd; }
body { font-size: 1.2rem; }
.nav { border-bottom: 3px double #2a1f14; }
.hero { text-align: center; }
h1 { font-weight: 700; line-height: 0.95; }
h1 .t1 { color: var(--accent); }
h1 .t3 { color: #23457a; }
.kicker::before, .kicker::after { content: ' ✦ '; color: var(--accent); }
.lead { margin: 0 auto; font-style: italic; }
.hero .buttons { justify-content: center; }
.btn { border-radius: 0; font-size: 1.1rem; }
.card { border: 2px solid #2a1f14; box-shadow: 6px 6px 0 #c9992f; }
.card-art { border-bottom: 2px solid #2a1f14; }
.card p::first-letter { font-family: var(--font-display); font-size: 2.6em; line-height: 0.8; float: left;
  padding: 4px 6px 0 0; color: var(--accent); }
.heading { font-weight: 700; }
.heading::before, .heading::after { content: ' ❧ '; color: var(--accent); font-size: 0.7em; }
.day { border-top: 3px double #2a1f14; }
.cta .btn-primary { border-color: var(--accent); }
""",
    },
}


MISSING_NOTE = "Indholdet er ved at blive bekræftet af arrangørerne."

# The draft that is published as the demo site.
SITE_THEME = "b-kroen-lys"


def page(title, fonts, css, body, robots="", icon_root=None):
    """Returns a full HTML page. `icon_root` is the path from the page to the folder with the
    favicon files ("" for the front page, "../" for a sub-page); None leaves the icons out."""
    icons = ""
    if icon_root is not None:
        icons = (
            f'\n<link rel="icon" type="image/png" href="{icon_root}favicon.png">'
            f'\n<link rel="apple-touch-icon" href="{icon_root}apple-touch-icon.png">'
        )
    return f"""<!doctype html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>{robots}{icons}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<style>{css}</style>
</head>
<body>{body}</body>
</html>
"""


def main():
    out_dir = Path(sys.argv[1])
    out_dir.mkdir(parents=True, exist_ok=True)

    links = []
    for slug, theme in THEMES.items():
        html = page(
            f"Woolbully Wintergames 27 – {theme['label']}",
            theme["fonts"],
            BASE_CSS + theme["css"],
            build_body(
                f'{theme["label"]} · {MISSING_NOTE} <a href="index.html">Se alle udkast</a>'
            ),
        )
        (out_dir / f"{slug}.html").write_text(html, encoding="utf-8")
        links.append(
            f'<li><a href="{slug}.html"><strong>{theme["label"]}</strong></a><br>{theme["summary"]}</li>'
        )

    index_css = (
        "body{font:1.1rem/1.6 system-ui,sans-serif;max-width:640px;margin:48px auto;padding:0 16px;}"
        "li{margin-bottom:1em;}"
    )
    index_body = "<h1>Woolbully Wintergames 27 – udkast</h1><ul>" + "".join(links) + "</ul>"
    index = page("Woolbully Wintergames 27 – udkast", "family=Open+Sans", index_css, index_body)
    (out_dir / "index.html").write_text(index, encoding="utf-8")
    print("wrote", sorted(p.name for p in out_dir.glob("*.html")))

    # Published site: the chosen draft as index.html, without the draft banner.
    site_dir = out_dir.parent / "site"
    site_dir.mkdir(exist_ok=True)
    theme = THEMES[SITE_THEME]
    site = page(
        "Woolbully Wintergames 27",
        theme["fonts"],
        BASE_CSS + theme["css"],
        build_body(),
        icon_root="",
    )
    (site_dir / "index.html").write_text(site, encoding="utf-8")

    ticket_dir = site_dir / "billetter"
    ticket_dir.mkdir(exist_ok=True)
    tickets = page(
        "Billetter – Woolbully Wintergames 27",
        theme["fonts"],
        BASE_CSS + theme["css"],
        build_ticket_body(),
        icon_root="../",
    )
    (ticket_dir / "index.html").write_text(tickets, encoding="utf-8")
    print("wrote site/index.html and site/billetter/index.html")


if __name__ == "__main__":
    main()

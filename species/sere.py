"""
Sere: autumn grown as a plant. Where the rime loves the winter, the sere lives
for the one season in which a thing is most itself by losing: it is sown as a
line of words, it lets them go one by one through the autumn, it stands all
winter as the bare shape of what it said, and in the spring it comes into leaf
again with words it takes from the garden's own writing. The metre is kept and
the sense is new. It is the same plant, saying something else.

A seed says:

    kind: sere
    line: what the wind says it will say     the line it first comes into leaf with (2..16 words)
    holds: 3            how tightly it holds its leaves, 1..6. At 1 the first gale strips it;
                        at 4 and over it is marcescent, and keeps some brown leaves all winter
    turn: gold          the colour its leaves turn before they fall: one of the plate's inks
                        (red, dark-red, orange, yellow, brown, …) or #rrggbb. `colour:` will do
    reach: 12           the most words it will ever carry (3..16). It puts on one in a good spring
    hardy: -20          the night, in °C, that kills it
    variety: Michaelmas (if a visitor named it) carried on by its own seed

A seed with no `line:` takes its first line from the garden's writing, like the
leaves it will have later. A sere sown in autumn or winter comes up bare — the
shape of its line and nothing on it — and leafs in the spring; one sown in
spring or summer comes up in full leaf with the line it was sown with.

The body is one line to a node, newest last, with the head of the plant above:

    autumn 2026, turning
    leafed: 2026
    fallen: 11
    warmth: 2026 541.3
    4 what
    3 the ~
    4
    4 says
    2 it
    4 will
    3 say

The number is the node: the length, in letters, of the word first grown there,
and it never changes while the node stands. That is the plant's metre, and it
is what you read off a bare sere in January. The word after it is the leaf on
that node now; a node with no word is bare. A `~` is a leaf that has turned,
and will fall; a `-` is a leaf held through the winter, turned long ago and
never let go. `leafed:` is the year it last came into leaf, so that one
stripped by slugs in May does not leaf twice. `fallen:` is every leaf it has
ever let go of, which is the only count a sere keeps of its past. `warmth:`
is the year, and the warmth its buds gathered in it (below). A `pollen:`
line, after the nodes, is a sere whose pollen it took this year (below); a
line of another year is let go at the turn of the year, and so is a warmth
line.

Through the autumn its leaves turn, sooner as the season goes on and faster
after a cold night, and the turned ones fall: in the wind most of all, and a
gale or a hard frost takes many at once. The short words go first — a leaf
with least in it is the cheapest to lose — so what hangs on into November is
the long words, and the bare nodes between them are where the little ones
were. A sere of `holds: 4` or more does not finish: it stands through the
winter with a few brown leaves it could not drop, and loses them only in the
spring, pushed off by the new ones.

In spring it comes into leaf on the day its buds have gathered warmth enough.
Every day from the turn of the year pays what its mean temperature stands
above freezing, and the `warmth:` line keeps the running sum. When that
reaches some four hundred and sixty degree-days — more, the longer it holds
its leaves in the autumn, so a hedge of them still breaks over a fortnight —
and the day is both long enough and mild enough in itself, the buds break.
So its spring is the spring it was given: under this sky a mild January to
March brings it into leaf three weeks before a cold one does, and the date
wanders over a month from one year to the next. The count stops at leaf-out
and the line stands all summer, saying what kind of spring it was. A sere
with no `warmth:` line yet, newly sown, breaks meanwhile on the plainer rule
— the first warm day once the days have drawn out — until the first New
Year's Day it lives through, when it begins to count.

Every bare node then takes a word of its own length from everything written
in the garden: the heap, the humus, the book, the notes at the gate. In a
good spring it puts out one new node as well, as long as the word that comes
to it, so the line grows by a word a year up to its `reach:` and is never
once the line it was.

Then nothing troubles it until the autumn but a gale, which tears a green
leaf off. A leaf lost in the summer, to a mouth or a gale, is made good within
a week or two by another word, so a sere where the slugs walk changes all
season. In the autumn it may drop a seed, and the seed carries the line it is
wearing now, not the one it was sown with.

Before the leaves, the catkins. From the end of winter, once the days are ten
hours long, a bare sere hangs a catkin under every other node, and they hang
there until it comes into leaf. They shed by day, on a dry day with a breeze
in the bed (3 and over) that is too cold for bees (under 13°): a sere is the
wind's to cross, as a hazel is, and nothing that wants a flower comes to it.
What the wind carries from one sere to another is the bare metre, all a sere
has in February, and the colour it turns. The sere that takes it keeps it in
its body for the year, one line for each sere whose pollen reached it, three
at the most:

    pollen: 2027 long-border/unheld red 4 2 3 5 4

and in the autumn every seed it drops is a cross. Its line is taken from the
two parents in turn, place by place, the first place from either; it is as
long as one parent or the other, and where the parent whose turn it is has no
node there, the other gives it. A word the mother is still wearing at her own
place goes into the seed; the father's places, and the mother's bare ones,
take a word of their length from the garden's writing. Its leaves will turn a
colour between the two, and it carries no variety. A seed sown in the autumn
comes up as a shape, so what a cross mostly inherits is the metre: the two of
them alternate in its shape long after neither is wearing a word the other
would know. A pollen line written by hand is kept as the wind's would be,
which is how a hand crosses two seres that do not stand where the wind goes.

Cut a node's line and the node is gone, and the metre with it. Rub out the
word and leave the number and you have picked that leaf off by hand; write a
word of your own in its place and the plant wears it. An empty body comes up
again from the seed. What creatures meet in it: its soft leaves in spring and
summer, which a bite takes whole, green ones only — nothing eats a dead leaf.

On the plate it is drawn as a pressed branch lying across the sheet, nodes in
order from the left, leaves alternately above and below, each word lettered
beside its own leaf. A leaf still green is drawn in the planter's ink, one
that has turned in the seed's `turn:`, and one held through the winter in
grey and ribbed across, being a dead leaf on a living plant; a bare node is a
stub with a bud on it, and a catkin hangs from its node as a short zigzag of
scales. What has come since the last visit — a new node, a new
leaf — is in the fresh green. A leaf that has only turned since then has a
small green dot at its foot instead, growth and change being two different
things, and the caption counts the two apart.
"""

import re

import hands

KIND = "sere"
KEPT = ("kind", "holds", "turn", "colour", "reach", "hardy", "variety")   # what a sere's own seed carries on
MOST = 16               # the most nodes any sere has
LONGEST = 14            # the longest word a node is cut for
MARCESCENT = 4          # holds: this and over keeps brown leaves through the winter
CATKINS = 10.0          # hours of day from which a bare sere hangs its catkins, at the end of the winter
SHEDS_IN = 3.0          # the wind in the bed (force) in which a catkin sheds
TOO_WARM = 13.0         # the warmth at which the bees fly (creatures/bees.py): a catkin sheds only under it
POLLEN_MOST = 3         # seres whose pollen one sere keeps in a year
WARMTH_BASE = 0.0       # a day pays its mean warmth above this, °C: a bud gathers the whole of a mild day
WARMTH_NEED = 460.0     # the warmth, in degree-days since the turn of the year, that breaks the bud
WARMTH_HOLDS = 25.0     # what each degree of `holds:` adds to that, so that a hedge breaks over a fortnight
WARMTH_LIGHT = 12.1     # and the day must be this long: nothing breaks in February, however warm the winter
WARMTH_DAY = 8.0        # and the day itself above this: no bud pushes into a cold morning
WARMTH_MOST = 99999.0
SEASONS = ("spring", "summer", "autumn", "winter")
BY_MONTH = ("winter", "winter", "spring", "spring", "spring", "summer",
            "summer", "summer", "autumn", "autumn", "autumn", "winter")
FALLBACK = "the ground was laid and nobody said what for"   # a line for a garden with nothing written in it yet

_NODE = re.compile(r"^\s*(\d{1,2})(?:\s+(\S{1,24}))?(?:\s+([~\-]))?\s*$")
_LEAFED = re.compile(r"^\s*leafed\s*:\s*(\d{4})\s*$")
_FALLEN = re.compile(r"^\s*fallen\s*:\s*(\d{1,6})\s*$")
_WARMTH = re.compile(r"^\s*warmth\s*:\s*(\d{4})\s+(\d{1,5}(?:\.\d{1,3})?)\s*$")
_POLLEN = re.compile(r"^\s*pollen\s*:\s*(\d{4})\s+(\S.{0,79}?)\s+(#[0-9a-fA-F]{6}|[a-z][a-z-]{0,15})\s+(\d{1,2}(?:\s+\d{1,2}){1,15})\s*$")
_WORD = re.compile(r"(?<![0-9])[a-zà-öø-ÿ][a-zà-öø-ÿ'’-]*")   # the tail of '2nd' is not a word
ALONE = ("a", "i", "o", "y")      # the only words of one letter; the rest are the litter of code and lists

GREEN, TURNED, HELD = "green", "turned", "held"
MARKS = {"~": TURNED, "-": HELD}


# ------------------------------------------------------------------ the body

def read(body):
    """A body as (nodes, leafed, fallen, warmth). A node is [letters, word, state]; warmth is
    (year, degree-days) while the plant is counting this year's warmth, else None.
    Reads what it can; never raises."""
    nodes, leafed, fallen, warmth = [], 0, 0, None
    for said in str(body or "").splitlines():
        found = _LEAFED.match(said)
        if found:
            leafed = int(found.group(1))
            continue
        found = _FALLEN.match(said)
        if found:
            fallen = min(999999, int(found.group(1)))
            continue
        found = _WARMTH.match(said)
        if found:
            warmth = (int(found.group(1)), min(WARMTH_MOST, float(found.group(2))))
            continue
        found = _NODE.match(said)
        if found and len(nodes) < MOST:
            word, mark = found.group(2) or "", found.group(3) or ""
            if word in MARKS:                       # '4 ~' is a mark, not a word
                word, mark = "", word
            letters = max(1, min(LONGEST, int(found.group(1))))
            state = MARKS.get(mark, GREEN) if word else GREEN
            nodes.append([letters, word, state])
    return nodes, leafed, fallen, warmth


def write(date, season, nodes, leafed, fallen, warmth=None) -> str:
    lines = ["%s %d, %s" % (season, date.year, _standing(nodes)),
             "leafed: %d" % leafed, "fallen: %d" % fallen]
    if warmth is not None:
        lines.append("warmth: %d %.1f" % (warmth[0], warmth[1]))
    for letters, word, state in nodes:
        mark = {TURNED: " ~", HELD: " -"}.get(state, "") if word else ""
        lines.append("%d %s%s" % (letters, word, mark) if word else "%d" % letters)
    return "\n".join(lines) + "\n"


def _standing(nodes) -> str:
    """How the crown stands, in two or three words, for the head of the body."""
    green = sum(1 for n in nodes if n[1] and n[2] == GREEN)
    turned = sum(1 for n in nodes if n[1] and n[2] == TURNED)
    held = sum(1 for n in nodes if n[1] and n[2] == HELD)
    if green and not turned:
        return "in leaf"
    if green:
        return "turning"
    if turned:
        return "turned"
    if held:
        return "bare, holding %d" % held
    return "bare"


def _line_of(nodes) -> str:
    """The line it is wearing now, bare nodes written as ·."""
    return " ".join(node[1] or "·" for node in nodes)


# ------------------------------------------------------------- the pollen

def _caught(body, year=None) -> list:
    """The pollen a body keeps, as [(year, where, colour, metre)]: of that year only, if one is given.
    Three at the most, one for each giver. Never raises."""
    caught = []
    for said in str(body or "").splitlines()[:200]:
        if len(said) > 160:
            continue
        found = _POLLEN.match(said)
        if not found:
            continue
        when, where = int(found.group(1)), " ".join(found.group(2).split())
        if year is not None and when != year:
            continue
        metre = [max(1, min(LONGEST, int(n))) for n in found.group(4).split()][:MOST]
        if any(had[1] == where for had in caught):
            continue
        caught.append((when, where, found.group(3).lower(), metre))
        if len(caught) >= POLLEN_MOST:
            break
    return caught


def _keep(text, caught) -> str:
    """A body with its pollen lines after the nodes."""
    if not caught:
        return text
    return text.rstrip("\n") + "\n" + "".join(
        "pollen: %d %s %s %s\n" % (when, where, colour, " ".join(str(n) for n in metre))
        for when, where, colour, metre in caught)


def _ink(said) -> str:
    """The first word of a colour line, if a plate can draw it; else ''."""
    word = (str(said or "").strip().lower().split() or [""])[0][:16]
    if not re.fullmatch(r"#[0-9a-f]{6}|[a-z][a-z-]*", word):
        return ""
    return word if hands.mix(word, word, 0.0) != "#1a1a1a" or word == "black" else ""


def _turns(seed) -> str:
    """The colour a sere's leaves turn, as its seed says it; '' if it says nothing a plate can draw."""
    try:
        return _ink(hands.line(seed, "turn", "")) or _ink(hands.line(seed, "colour", ""))
    except Exception:
        return ""


def _catch(caught, ctx):
    """The pollen brought to it yesterday (ctx.pollen), from another sere: kept, one line for each giver.
    Returns (caught, an event or None). A giver it already has is kept as it was."""
    year, took, by = ctx.date.year, [], ""
    for grain in list(getattr(ctx, "pollen", None) or [])[:24]:
        if str(getattr(grain, "kind", "") or "") != KIND:
            continue                                # pollen of another kind does not take on a sere
        where = " ".join(str(getattr(grain, "where", "") or "").split())[:80]
        if not where or where == getattr(ctx, "where", None) or any(had[1] == where for had in caught):
            continue
        metre = [node[0] for node in read(getattr(grain, "body", ""))[0]]
        if len(metre) < 2 or len(caught) >= POLLEN_MOST:
            continue
        caught.append((year, where, _turns(getattr(grain, "seed", None) or {}) or "brown", metre))
        took.append(where.rsplit("/", 1)[-1])
        by = by or " ".join(str(getattr(grain, "by", "") or "").split())[:40]
    if not took:
        return caught, None
    return caught, "took the pollen of %s%s" % (" and ".join(took), ", carried by %s" % by if by else "")


def _in_catkin(nodes, leafed, ctx) -> bool:
    """Catkins hang on a bare sere from the end of the winter until it comes into leaf."""
    if not nodes or leafed >= ctx.date.year or _season(ctx) not in ("winter", "spring"):
        return False
    return hands.num({"d": getattr(ctx.sky, "daylength", 0)}, "d", 0.0) >= CATKINS


# ------------------------------------------------------------------ the year

def _season(ctx) -> str:
    said = getattr(getattr(ctx, "sky", None), "season", None)
    if isinstance(said, str) and said.strip().lower() in SEASONS:
        return said.strip().lower()
    return BY_MONTH[ctx.date.month - 1]


def _autumn_on(date) -> float:
    """How far into the autumn the day is, 0 at the first of September to 1 at the end of November."""
    month = {9: 0, 10: 1, 11: 2}.get(date.month)
    if month is None:
        return 0.5                                  # an autumn somewhere else in the year: call it half over
    return max(0.0, min(1.0, (month * 30 + date.day) / 91.0))


# ------------------------------------------------- words out of the garden

_SOIL = [None, {}]      # [the key of the soil last gathered, its words by length]


def _words(ctx) -> dict:
    """Every distinct word written in the garden, by how many letters it has. Never raises.

    Gathered once and kept while the soil has not changed, because a sere asks
    only on the one day of the year it comes into leaf.
    """
    try:
        texts = [text for _, text in ctx.soil.texts() if isinstance(text, str)]
    except Exception:
        return _SOIL[1] if _SOIL[0] is not None else {}
    key = tuple(sorted((len(t), hash(t)) for t in texts))
    if _SOIL[0] == key:
        return _SOIL[1]
    found = {}
    for text in texts:
        for word in _WORD.findall(text.lower()):
            word = word.strip("'’-")
            if (len(word) > 1 or word in ALONE) and len(word) <= LONGEST:
                found.setdefault(len(word), set()).add(word)
    _SOIL[0], _SOIL[1] = key, {n: tuple(sorted(words)) for n, words in found.items()}
    return _SOIL[1]


def _a_word(words, letters, rng) -> str:
    """A word of that many letters, or of the nearest length there is one of. '' if nothing is written anywhere."""
    for reach in range(0, LONGEST + 1):
        for n in (letters - reach, letters + reach) if reach else (letters,):
            if 1 <= n <= LONGEST and words.get(n):
                here = words[n]
                return here[rng.randrange(len(here))]
    return ""


def _sown_line(seed, ctx) -> list:
    """The words a new sere is cut for: its seed's line, or one the garden gives it."""
    said = hands.line(seed, "line", "")
    words = [w.strip("'’-") for w in _WORD.findall(said.lower())]
    words = [w for w in words if 1 <= len(w) <= LONGEST][:MOST]
    if len(words) >= 2:
        return words
    found, rng, taken = _words(ctx), ctx.rng, []
    if found:
        for letters in (3, 5, 4, 2, 6, 4, 7):
            word = _a_word(found, letters, rng)
            if word and word not in taken:
                taken.append(word)
    return taken if len(taken) >= 2 else FALLBACK.split()


def _pick(nodes, how_many, rng, by_length=True) -> list:
    """Which leaves go. By length, the short words first, the dice deciding among them;
    a mouth has no opinion about length, and takes any. Returns their places."""
    if how_many <= 0 or not nodes:
        return []
    longest = max(node[0] for _, node in nodes)
    weighted = [(place, float((longest + 1 - node[0]) ** 2) if by_length else 1.0)
                for place, node in nodes]
    taken = []
    for _ in range(min(how_many, len(weighted))):
        total = sum(weight for _, weight in weighted)
        if total <= 0:
            break
        cut, running = rng.random() * total, 0.0
        for i, (place, weight) in enumerate(weighted):
            running += weight
            if running >= cut:
                taken.append(place)
                weighted.pop(i)
                break
    return taken


def _how_many(share, count, rng) -> int:
    """A share of a count, as a whole number, the fraction falling by the dice."""
    want = max(0.0, min(1.0, share)) * count
    return int(want) + (1 if rng.random() < want - int(want) else 0)


# ------------------------------------------------------------------ the days

def sprout(seed, ctx) -> str:
    season = _season(ctx)
    words = _sown_line(seed, ctx)
    bare = season in ("autumn", "winter")           # sown out of season: the shape only, and it waits for spring
    nodes = [[len(word), "" if bare else word, GREEN] for word in words]
    return write(ctx.date, season, nodes, 0 if bare else ctx.date.year, 0)


def _gather(warmth, leafed, sky, date):
    """The warmth a bud has gathered since the turn of the year, in degree-days.

    A sere begins counting at its first new year and stops the day it comes into leaf, so the
    line left in the body through the summer is the warmth that broke the bud, and a reader can
    see what kind of spring it was. A line of another year is let go at the turn of the year, as
    a pollen line is. A sere with no line at all - newly sown, or standing here before the count
    was kept - gathers nothing until the first New Year's Day it lives through, and breaks
    meanwhile on the plain rule."""
    if warmth is None:
        if not (date.month == 1 and date.day == 1):
            return None
        warmth = (date.year, 0.0)
    elif warmth[0] != date.year:
        warmth = (date.year, 0.0)
    if leafed >= date.year:                         # in leaf: the count stands where it broke
        return warmth
    mean = (hands.num({"t": getattr(sky, "tmin", 0)}, "t", 0.0)
            + hands.num({"t": getattr(sky, "tmax", 0)}, "t", 0.0)) / 2.0
    return (warmth[0], min(WARMTH_MOST, warmth[1] + max(0.0, mean - WARMTH_BASE)))


def _breaks(warmth, holds, sky) -> bool:
    """Is this the day the buds break? A bud opens on the warmth it has gathered and not on the
    date: a mild January to March brings a sere into leaf weeks before a cold one does, and at
    this latitude that is the whole of the difference between one spring and another. The longer
    it holds its leaves in the autumn the more warmth it wants, so a hedge of them still breaks
    over a fortnight. The day must be long enough and mild enough in itself as well, so that
    nothing is fooled into leaf by a warm February. A sere not yet counting breaks on the plain
    old rule: the first warm day once the days have drawn out."""
    light = hands.num({"d": getattr(sky, "daylength", 13)}, "d", 13.0)
    warm = hands.num({"t": getattr(sky, "tmax", 0)}, "t", 0.0)
    if warmth is None:
        return warm >= 12 and light >= 12.2 + 0.12 * holds
    return (warmth[1] >= WARMTH_NEED + WARMTH_HOLDS * holds
            and light >= WARMTH_LIGHT and warm >= WARMTH_DAY)


def day(body, seed, ctx):
    """One day, and then the pollen the wind brought it yesterday, kept for the year."""
    if hands.is_dead(body):
        return body, None
    caught = _caught(body, ctx.date.year)
    lived, event = _day(body, seed, ctx)
    if hands.is_dead(lived):
        return lived, event
    caught, took = _catch(caught, ctx)
    return _keep(lived, caught), ("%s; %s" % (event, took) if event and took else event or took)


def _day(body, seed, ctx):
    nodes, leafed, fallen, warmth = read(body)
    season = _season(ctx)
    if not nodes:                                   # cut to nothing, or a body no reader could follow
        return sprout(seed, ctx), "came again from the root"

    sky, rng = ctx.sky, ctx.rng
    hardy = hands.num(seed, "hardy", -20, -40, 5)
    if sky.tmin < hardy:
        return "† %s, frost\n" % ctx.date.isoformat(), "killed by the frost"

    holds = hands.num(seed, "holds", 3, 1, 6)
    reach = int(hands.num(seed, "reach", 12, 3, MOST))
    warmth = _gather(warmth, leafed, sky, ctx.date)
    event = None

    if season == "spring" and leafed < ctx.date.year:
        if _breaks(warmth, holds, sky):
            return _leaf_out(nodes, fallen, seed, ctx, reach, warmth)
    elif season in ("spring", "summer") and leafed >= ctx.date.year:
        nodes, event = _flush(nodes, ctx)           # a leaf lost to a mouth or a gale is made good

    if season == "autumn":
        nodes, fallen, event = _turn(nodes, fallen, holds, sky, rng, _autumn_on(ctx.date))
    elif season == "winter":
        nodes, fallen, event = _winter(nodes, fallen, holds, sky, rng)
    elif sky.wind >= 7:                             # a gale in leaf, spring or summer, tears one off
        on = [(i, n) for i, n in enumerate(nodes) if n[1] and n[2] == GREEN]
        for place in _pick(on, _how_many(0.12, len(on), rng), rng):
            nodes[place][1], fallen = "", fallen + 1
            event = "the gale took a green leaf"

    return write(ctx.date, season, nodes, leafed, fallen, warmth), event


def _turn(nodes, fallen, holds, sky, rng, on):
    """An autumn day: leaves turn, and the turned ones fall."""
    event = None
    hard = sky.tmin < -3
    cold = max(1.0, min(2.5, 1.0 + (8.0 - sky.tmin) / 8.0))
    green = [i for i, n in enumerate(nodes) if n[1] and n[2] == GREEN]
    if green:
        share = 1.0 if (hard or sky.tmin < 0) else (0.02 + 0.30 * on) * cold / holds
        for place in _pick([(i, nodes[i]) for i in green], _how_many(share, len(green), rng), rng):
            nodes[place][2] = TURNED
        if sky.tmin < 0:
            event = "the frost turned it"

    turned = [i for i, n in enumerate(nodes) if n[1] and n[2] == TURNED]
    if turned:
        share = (0.05 + 0.07 * max(0.0, sky.wind - 1.5)) / holds
        if sky.wind >= 7:
            share *= 3.0
        if hard:
            share = 0.6
        took = _pick([(i, nodes[i]) for i in turned], _how_many(share, len(turned), rng), rng)
        for place in took:
            nodes[place][1], nodes[place][2] = "", GREEN
        fallen += len(took)
        if len(took) >= 3:
            event = "let go of %d leaves in the wind" % len(took) if not hard else "the hard frost stripped %d leaves" % len(took)
        if took and not any(n[1] for n in nodes):
            event = "let go of the last of it"
    return nodes, fallen, event


def _winter(nodes, fallen, holds, sky, rng):
    """A winter day: a marcescent sere holds what is left; a loose one goes on losing it."""
    event = None
    turned = [i for i, n in enumerate(nodes) if n[1] and n[2] == TURNED]
    if turned and holds >= MARCESCENT:
        for place in turned:
            nodes[place][2] = HELD
        return nodes, fallen, "kept %d leaves into the winter" % len(turned)

    loose = [(i, n) for i, n in enumerate(nodes) if n[1] and n[2] in (TURNED, HELD)]
    if loose:
        share = (0.04 + 0.06 * max(0.0, sky.wind - 1.5)) / holds
        if all(n[2] == HELD for _, n in loose):
            share = 0.10 if sky.wind >= 8 else 0.0  # a held leaf goes only in a real wind
        took = _pick(loose, _how_many(share, len(loose), rng), rng)
        for place in took:
            nodes[place][1], nodes[place][2] = "", GREEN
        fallen += len(took)
        if took and not any(n[1] for n in nodes):
            event = "bare at last"
    return nodes, fallen, event


def _leaf_out(nodes, fallen, seed, ctx, reach, warmth=None):
    """The first warm day of spring: the held leaves are pushed off, and every bare node takes a word."""
    still_on = sum(1 for n in nodes if n[1])
    held = sum(1 for n in nodes if n[1] and n[2] == HELD)
    for node in nodes:
        node[1], node[2] = "", GREEN
    fallen += still_on

    words, rng, new = _words(ctx), ctx.rng, 0
    if len(nodes) < reach and rng.random() < 0.5:
        nodes.append([0, "", GREEN])
        new = 1
    for node in nodes:
        if not node[0]:                             # a new node is as long as the word that comes to it
            node[1] = _a_word(words, 3 + rng.randrange(5), rng)
            node[0] = max(1, min(LONGEST, len(node[1]) or 4))
        else:
            node[1] = _a_word(words, node[0], rng)
    nodes = [n for n in nodes if n[0]]              # a new node no word came to never happened
    if not any(node[1] for node in nodes):          # nothing is written anywhere in the garden yet
        return write(ctx.date, "spring", read(sprout(seed, ctx))[0], ctx.date.year, fallen, warmth), None

    event = "came into leaf, and put on a node" if new else "came into leaf"
    if held:
        event = "pushed off %d it had held all winter, and came into leaf" % held
    return write(ctx.date, "spring", nodes, ctx.date.year, fallen, warmth), event


def _flush(nodes, ctx):
    """Spring and summer: a node stripped by a mouth or a gale puts out another leaf, in its own time.
    So a sere in a bed the slugs walk changes its words all summer, a leaf at a time."""
    bare = [i for i, node in enumerate(nodes) if not node[1]]
    if not bare or ctx.rng.random() >= 0.10:
        return nodes, None
    place = bare[ctx.rng.randrange(len(bare))]
    word = _a_word(_words(ctx), nodes[place][0], ctx.rng)
    if not word:
        return nodes, None
    nodes[place][1], nodes[place][2] = word, GREEN
    return nodes, ("in full leaf again" if len(bare) == 1 else None)


# ------------------------------------------- what creatures meet, and seed

def bitten(body, seed, ctx, share, by):
    """A bite takes whole leaves, and only green ones: a dead leaf is nobody's food."""
    if hands.is_dead(body):
        return body, None
    if _season(ctx) in ("autumn", "winter"):
        return body, None
    nodes, leafed, fallen, warmth = read(body)
    green = [(i, n) for i, n in enumerate(nodes) if n[1] and n[2] == GREEN]
    if not green:
        return body, None
    share = hands.num({"share": share}, "share", 0.0, 0.0, 1.0)
    took = _pick(green, _how_many(share, len(green), ctx.rng), ctx.rng, by_length=False)
    if not took:
        return body, None
    for place in took:
        nodes[place][1] = ""
    by = " ".join(str(by or "something").split())[:40] or "something"
    event = "%s ate %d of its leaves" % (by, len(took)) if len(took) >= 2 else None
    return _keep(write(ctx.date, _season(ctx), nodes, leafed, fallen + len(took), warmth),
                 _caught(body, ctx.date.year)), event


def cast(body, seed, ctx):
    """Seed falls with the leaves: in the autumn, from a grown sere, on a day with some wind in it.
    It carries the line the plant is wearing now, which is not the line it was sown with; or, if the
    wind brought it another sere's pollen this year, it is a cross of the two."""
    if hands.is_dead(body):
        return []
    if _season(ctx) != "autumn" or hands.num({"wind": getattr(ctx.sky, "wind", 0)}, "wind", 0.0) < 4:
        return []
    nodes, leafed, fallen, _ = read(body)
    wearing = [node[1] for node in nodes if node[1]]
    if len(nodes) < 6 or len(wearing) < 2 or ctx.rng.random() >= 0.12:
        return []
    caught = _caught(body, ctx.date.year)
    if caught:
        crossed = _crossed(nodes, seed, ctx, caught[ctx.rng.randrange(len(caught))])
        if crossed:
            return [crossed]
    carried = {key: value for key, value in seed.items() if key in KEPT}
    carried["line"] = " ".join(wearing)
    return [hands.write_keys(carried)]


def _crossed(nodes, seed, ctx, pollen):
    """A seed set with another sere's pollen. Its places come from the two parents in turn, the first from
    either; it is as long as one or the other, and a place the parent whose turn it is has not, the other
    gives. A word the mother still wears at her place goes with it; every other place takes a word of its
    length from the garden's writing. Its leaves turn between the two colours. None if no line comes of it."""
    when, where, colour, theirs = pollen
    rng, found = ctx.rng, _words(ctx)
    mine = [(letters, word if len(word) == letters else "") for letters, word, state in nodes]
    theirs = [(letters, "") for letters in theirs]
    reach = int(hands.num(seed, "reach", 12, 3, MOST))
    length = min(reach, rng.choice((len(mine), len(theirs))))
    first = rng.randrange(2)
    line = []
    for place in range(length):
        turn, other = (mine, theirs) if (place + first) % 2 == 0 else (theirs, mine)
        letters, word = turn[place] if place < len(turn) else other[place] if place < len(other) else (0, "")
        word = word or (_a_word(found, letters, rng) if letters else "")
        if not word:
            break
        line.append(word)
    if len(line) < 2:
        return None
    mother = _turns(seed) or "yellow"
    child = {key: value for key, value in seed.items() if key in KEPT and key not in ("variety", "colour", "turn")}
    child["line"] = " ".join(line)
    child["turn"] = hands.mix(mother, colour, 0.5) if _ink(colour) else mother
    child["from"] = "cross of %s × %s" % (getattr(ctx, "where", "a sere"), where)
    return hands.write_keys(child)


def flowers(body, seed, ctx) -> int:
    """Catkins, one under every other node of a bare sere at the end of the winter. They count as open only
    while they shed: by day, dry, in a breeze, and too cold for the bees, so that only the wind carries them."""
    if hands.is_dead(body) or (getattr(ctx, "part", "") or "day") != "day":
        return 0
    nodes, leafed, fallen, _ = read(body)
    if not _in_catkin(nodes, leafed, ctx):
        return 0
    sky = ctx.sky
    if (hands.num({"w": getattr(sky, "wind", 0)}, "w", 0.0) < SHEDS_IN
            or hands.num({"r": getattr(sky, "rain", 0)}, "r", 0.0) >= 2.0
            or hands.num({"t": getattr(sky, "tmax", 99)}, "t", 99.0) >= TOO_WARM):
        return 0
    return (len(nodes) + 1) // 2


# ------------------------------------------------------------- at the doors

def describe(body, seed, ctx) -> str:
    nodes, leafed, fallen, _ = read(body)
    if hands.is_dead(body):
        return "dead; the shape of %d words" % len(nodes) if nodes else "dead"
    if not nodes:
        return "cut to the ground"
    hanging = ", in catkin" if _in_catkin(nodes, leafed, ctx) else ""
    if not any(node[1] for node in nodes):
        return "bare%s; the shape of %d words" % (hanging, len(nodes))
    return ("%s%s: %s" % (_standing(nodes), hanging, _line_of(nodes)))[:100]


def size(body, seed) -> float:
    nodes, leafed, fallen, _ = read(body)
    return max(0.3, sum(node[0] for node in nodes) / 6.0)


def draw(body, seed, ctx, pen) -> None:
    nodes, leafed, fallen, _ = read(body)
    dead = hands.is_dead(body)
    wood = "dead" if dead else "wood"
    turn = "dead" if dead else (hands.line(seed, "turn", "") or hands.line(seed, "colour", "yellow"))
    before = read(ctx.left)[0] if ctx.left is not None else None
    hanging = not dead and _in_catkin(nodes, leafed, ctx)
    caught = [] if dead else _caught(body, ctx.date.year)

    pen.unit_name = "letter, letters"
    pen.align = "center"
    pen.unit_px_max = 46.0
    if not nodes:
        pen.note("cut to the ground")
        return

    grown = leafed = changed = 0
    places, step = [], None
    for letters, word, state in nodes:               # each node takes the room its own word needs
        room = max(2.6, 0.72 * max(letters, len(word)) + 1.4)
        places.append(0.0 if step is None else places[-1] + (step + room) / 2.0)
        step = room

    #   nodes from new_from on are new since the last visit
    new_from = len(nodes) if dead else (0 if before is None else len(before))

    for i in range(len(places) - 1):                 # the bough, left to right
        pen.line(places[i], 0, places[i + 1], 0, 5.0,
                 "fresh" if i + 1 >= new_from else wood)
    pen.line(places[0] - 0.9, 0, places[0], 0, 5.0, wood)   # the cut end it was taken from

    for i, (letters, word, state) in enumerate(nodes):
        up = 1.0 if i % 2 == 0 else -1.0
        px, was = places[i], (before[i] if before is not None and i < len(before) else None)
        fresh_node = i >= new_from
        fresh_leaf = bool(word) and not dead and (fresh_node or was is None or not was[1])
        turned_since = (bool(word) and not dead and state in (TURNED, HELD)
                        and was is not None and was[1] and was[2] == GREEN)
        grown += 1 if fresh_node else 0
        leafed += 1 if fresh_leaf else 0
        changed += 1 if turned_since else 0

        stalk = "fresh" if fresh_node and not dead else wood
        pen.line(px, 0, px, up * (1.8 if word else 1.2), 3.5, stalk)   # the petiole
        if hanging and i % 2 == 0:
            _catkin(pen, px, wood)                          # under every other node, on the side away from its leaf

        if not word:
            pen.dot(px, up * 1.4, 4.5, stalk)               # a bud on a bare node
            continue

        length = 0.72 * max(1, len(word))
        ink = "fresh" if fresh_leaf else {GREEN: wood, TURNED: turn, HELD: "dead"}.get(state, wood)
        _leaf(pen, px, up * 1.8, up, length, ink, state == HELD and not dead)
        if turned_since:
            pen.dot(px, up * 0.9, 3.5, "fresh")            # turned since you were last here: a change, not growth
        tip = up * (1.8 + length)
        pen.label(px, tip + up * 0.85 - (0.45 if up < 0 else 0.0),
                  word, 14, "dead" if dead else "ink")

    pen.note(describe(body, seed, ctx))
    if grown or leafed or changed:
        said = []
        if grown:
            said.append("%d node%s" % (grown, "" if grown == 1 else "s"))
        if leafed:
            said.append("%d leafed" % leafed)
        if changed:
            said.append("%d turned" % changed)
        pen.note("since you left: " + ", ".join(said))
    if fallen:
        pen.note("%d leaf let go in all" % fallen if fallen == 1 else "%d leaves let go in all" % fallen)
    if caught:
        pen.note("pollen this year from " + ", ".join(where for when, where, colour, metre in caught))


def _catkin(pen, x, ink) -> None:
    """A catkin hanging under its node: a short zigzag of scales, swinging a little out of true."""
    points = [(x + 0.12, -0.35)]
    for step in range(1, 8):
        points.append((x + 0.12 + 0.05 * step + (0.24 if step % 2 else -0.24), -0.35 - 0.3 * step))
    pen.polyline(points, 2.5, ink)


def _leaf(pen, x, y, up, length, ink, held) -> None:
    """One leaf, a lens standing out from its petiole: two bowed sides meeting at the foot and the tip."""
    half = max(0.30, 0.26 * length)
    tip = y + up * length
    for side in (1.0, -1.0):
        pen.polyline([(x, y),
                      (x + side * half, y + up * length * 0.38),
                      (x + side * half * 0.80, y + up * length * 0.72),
                      (x, tip)], 3.0, ink)
    pen.line(x, y, x, tip, 2.5, ink)                        # the midrib
    if held:                                                # held through the winter: dry, and ribbed across
        for along in (0.38, 0.66):
            across = half * (0.92 if along < 0.5 else 0.72)
            pen.line(x - across, y + up * length * along, x + across, y + up * length * along, 2.0, ink)

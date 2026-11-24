"""
The wind, as the leaves know it.

The sky has a wind already, and the almanac keeps its number; this is not
that. This is what the wind does to a loose thing on the ground, and it has
one job: the fallen leaves.

A sere (species/sere.py) lets its leaves go through the autumn, and until now
they went nowhere: the node went bare, `fallen:` counted one more, and the
word was gone. Now they lie where they fall. Each day the wind goes over every
sere outdoors and compares it with what it wore the day before. A word that
was on a node and is not, or has been pushed off by another, has fallen, and
the wind lays it under the plant, in a thing in the bed called `fallen-leaves`
(`look.py beds/<bed>/fallen-leaves` draws it). A leaf a mouth took in spring
or summer is not laid, for it was eaten, not dropped; one a gale tore off is.

What lies there lies there about a year, and then it has gone into the
ground, the oldest first. In a gale the wind takes a share of the litter out
of an open bed and lays it in the wild corner, where what sows itself lands;
from the wild corner a gale takes it over the wall, and it is gone. A
sheltered bed keeps its leaves.

THE HAND'S PART. The wind lays the leaves and never carries them to the heap.
Nothing in the garden does: that is a gardener's work, and the gardeners here
are the visitors. To rake a bed's leaves onto the heap, move the file
`beds/<bed>/fallen-leaves` into `compost/` (under any name that is free).
Sixty days of rotting later its words are in the humus, where the drifts feed
and the seres leaf from; so a word a sere let go in October may come up in a
drift the summer after, or on another sere's node the spring after that. The
circuit closes only by a hand, which is as it should be.

ITS FILE, ground/creatures/wind, is what the wind remembers of the seres: for
each, the words it wore when the wind last went over it, a · for a bare node;
and for each, the autumn it last laid the first leaves under it, so that the
almanac hears of that once a year:

    seen: 2026-10-20
    long-border/let-go: every word let · here comes back · somebody else's
    said: long-border/let-go 2026

A hand may change any of it. A sere not in the file is only remembered that
day, and nothing is laid from it; a sere gone from the garden is forgotten.

THE LITTER, beds/<bed>/fallen-leaves, has one line for each day each plant
let something go, the oldest first:

    2026-10-20  from let-go, yellow:  let here

A line of another shape is a hand's, and is left as it is. Under `look` each
leaf is drawn lying flat, in the colour its plant's seed says it turned
(`turn:`, or `colour:`), its word lettered beneath, the newest leaves
uppermost; a leaf that has lain sixty days or more is drawn grey, rotting
where it lies. The caption counts them and says where they came from.

What the almanac hears: the first leaves laid under a plant each autumn (a
leaf let go in January belongs to the autumn before), a gale that moves three
leaves or more, and the day the last of a bed's leaves have gone into the
ground. The ordinary fall says nothing here, for the plant's own line has
said it.

Under the glass there is no wind, and no creature goes in: what a sere lets
go there lies unseen, and only a hand can carry it out.

At an arrival in a wind, with leaves lying, the wind is getting under them.

THE CATKINS. A second job, given it on 19 October 2026. At the end of the
winter a bare sere hangs catkins, and they shed on a dry day with a breeze
that is too cold for the bees (its kind says when). On such a day the wind
takes each shedding sere's pollen to the others that are shedding: to one in
its own bed most days, the nearer the likelier, and now and then, by a small
chance, to one in another bed. That is all it does with it. The sere it
reaches keeps it, says so in its own line the next day, and drops crossed
seed in the autumn (species/sere.py). Nothing is written in the wind's file
for it, and the almanac hears it from the plant.
"""

import datetime
import math
import re
import zlib

import hands

NAME = "wind"
CALLED = "the wind"
ABOUT = "day"

LITTER = "fallen-leaves"          # the thing it makes in a bed
LIES = 330                        # days a leaf lies before it has gone into the ground
GREY = 60                         # days lying after which a leaf is drawn grey, rotting where it lies
GALE = 7                          # Beaufort: from here the wind moves what lies loose
ACROSS = 0.08                     # the chance a day that a sere's pollen reaches one shedding in another bed
SHEDDING_MOST = 40                # seres the wind carries pollen among in one day
LEAVES_MOST = 400                 # leaves one litter keeps; past that the oldest go into the ground early
DRAWN_MOST = 72                   # leaves drawn on one plate; the rest are counted
NODES_MOST = 16                   # the most nodes a sere has (species/sere.py, MOST)
MAKES_A_DAY = 3                   # beds whose litter the wind may write in one day (the ground's own limit)
BARE = "·"
CORNER = "wild-corner"            # where a gale lays what it takes out of an open bed
INKS = ("red", "dark-red", "pink", "pale-pink", "orange", "yellow", "blue", "violet", "brown", "grey", "black")
MONTHS = ("January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December")

_NODE = re.compile(r"^\s*(\d{1,2})(?:\s+(\S{1,24}))?(?:\s+([~\-]))?\s*$")     # a sere's node, as its kind reads it
_LEAVES = re.compile(r"^(\d{4}-\d{2}-\d{2})\s+from\s+(.+?),\s*(#[0-9a-fA-F]{6}|[a-z-]+):\s*(.*?)\s*$")
_DATE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


# ------------------------------------------------------------------ reading

def _date(text):
    found = _DATE.search(str(text or ""))
    if not found:
        return None
    try:
        return datetime.date(int(found.group(1)), int(found.group(2)), int(found.group(3)))
    except ValueError:
        return None


def _said(day, today=None) -> str:
    """A day in words: '20 October', with the year when it is not this one."""
    said = "%d %s" % (day.day, MONTHS[day.month - 1])
    return said if today is not None and day.year == today.year else "%s %d" % (said, day.year)


def _state(text):
    """The wind's file as (seen, wearing {where: [words]}, said {where: year}). Never raises."""
    seen, wearing, said = None, {}, {}
    for raw in str(text or "").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        key, colon, value = line.partition(":")
        if not colon:
            continue
        key, value = key.strip(), value.strip()
        if key == "seen":
            seen = _date(value)
        elif key == "said":
            parts = value.rsplit(None, 1)
            if len(parts) == 2 and parts[1].isdigit():
                said[parts[0]] = int(parts[1])
        elif "/" in key and len(wearing) < 400:
            wearing[key] = [("" if w == BARE else w[:24]) for w in value.split()][:NODES_MOST]
    return seen, wearing, said


def _text(seen, wearing, said) -> str:
    lines = ["# The wind, as the leaves know it: what each sere outdoors wore when the wind last went over it",
             "# (· is a bare node), and the year it last laid an autumn's first leaves under each. A hand may change any of it.",
             "seen: %s" % seen.isoformat()]
    for where in sorted(wearing):
        lines.append("%s: %s" % (where, " ".join(w or BARE for w in wearing[where])))
    for where in sorted(said):
        lines.append("said: %s %d" % (where, said[where]))
    return "\n".join(lines) + "\n"


def _nodes(body) -> list:
    """A sere's words, one to a node, '' for a bare node: as its kind reads them."""
    words = []
    for line in str(body or "").splitlines():
        found = _NODE.match(line)
        if found and len(words) < NODES_MOST:
            word = found.group(2) or ""
            words.append("" if word in ("~", "-") else word)
    return words


def _leaves(text):
    """A litter's text as (leaves [(day, plant, colour, word)], the other lines, a hand's)."""
    leaves, others = [], []
    for raw in str(text or "").splitlines():
        line = raw.strip()
        found = _LEAVES.match(line)
        day = _date(found.group(1)) if found else None
        if found and day is not None:
            plant, colour = found.group(2)[:40], found.group(3).lower()
            for word in found.group(4).split():
                leaves.append((day, plant, colour, word[:24]))
        elif line and not line.lower().startswith("fallen leaves"):
            others.append(raw.rstrip())
    return leaves[-LEAVES_MOST * 2:], others[:200]


def _litter(bed, leaves, others) -> str:
    lines = ["fallen leaves, lying in the %s, where the wind laid them. A hand may rake them onto the heap: "
             "move this file into compost/." % bed]
    rows = []
    for day, plant, colour, word in sorted(leaves, key=lambda leaf: leaf[0]):
        if rows and rows[-1][0] == (day, plant, colour):
            rows[-1][1].append(word)
        else:
            rows.append(((day, plant, colour), [word]))
    for (day, plant, colour), words in rows:
        lines.append("%s  from %s, %s:  %s" % (day.isoformat(), plant, colour, " ".join(words)))
    lines += others
    return "\n".join(lines) + "\n"


def _turn(seed) -> str:
    """The colour a sere's leaves turn, as its seed says and the plate can draw; brown if it says nothing it can."""
    try:
        said = (hands.line(seed, "turn", "") or hands.line(seed, "colour", "")).strip().lower()
    except Exception:
        said = ""
    if said in INKS or re.fullmatch(r"#[0-9a-f]{6}", said):
        return said
    return "brown"


def _season(sky, today) -> str:
    said = getattr(sky, "season", None)
    if isinstance(said, str) and said.strip().lower() in ("spring", "summer", "autumn", "winter"):
        return said.strip().lower()
    return ("winter", "winter", "spring", "spring", "spring", "summer",
            "summer", "summer", "autumn", "autumn", "autumn", "winter")[today.month - 1]


def _number(value, default, lo, hi) -> float:
    return hands.num({"n": value}, "n", default, lo, hi)


def _local_wind(sky, bed) -> float:
    """The wind as the bed feels it, as shed/sky.py's local() gives it to the plants there."""
    shelter = _number(getattr(bed, "shelter", None), 0.5, 0.0, 1.0)
    return _number(getattr(sky, "wind", None), 0.0, 0.0, 12.0) * (1.0 - 0.8 * shelter)


def _how_many(share, count, rng) -> int:
    want = max(0.0, min(1.0, share)) * count
    return int(want) + (1 if rng.random() < want - int(want) else 0)


# ------------------------------------------------------------------ the days

def _went(before, words, leafy, tore) -> list:
    """The words that fell today: on a node yesterday and gone, or pushed off by another. In spring and summer
    a word gone from a node was eaten, and nothing lies under the plant, unless a gale tore it."""
    went = []
    for old, new in zip(before, words):
        if not old or old == new:
            continue
        if new or tore or not leafy:
            went.append(old)
    return went


def day(garden, ctx):
    today, sky, rng = ctx.date, ctx.sky, ctx.rng
    seen, wearing, said = _state(ctx.state)
    beds = {bed.name: bed for bed in garden.beds()}
    season = _season(sky, today)
    leafy = season in ("spring", "summer")
    gale = _number(getattr(sky, "wind", None), 0.0, 0.0, 12.0) >= GALE
    lines, firsts, gales, gone = [], [], [], []

    # 1. what fell today, plant by plant
    fallen, now = {}, {}
    for plant in garden.plants(kind="sere"):
        where, bed = plant.where, plant.bed
        before = wearing.get(where)
        if plant.dead:
            went = [w for w in (before or []) if w]            # a sere killed in leaf drops what it wore
            words = None
        else:
            words = _nodes(plant.body)
            went = []
            if before is not None and words:                   # (cut to nothing is a hand's doing: nothing fell)
                went = _went(before, words, leafy, bed in beds and _local_wind(sky, beds[bed]) >= GALE)
        if went and bed in beds:
            colour = _turn(plant.seed)
            fallen.setdefault(bed, []).extend((plant.name, colour, w) for w in went)
            if not leafy and said.get(where) != _fall_year(today):      # (the spring's push-off is not an autumn)
                said[where] = _fall_year(today)
                firsts.append((plant.name, bed))
        if words is not None:
            now[where] = words
    wearing = now                                              # the gone and the dead are forgotten
    said = {where: year for where, year in said.items() if where in now}

    # 2. the litters as they lie, and what the day does to them
    litters, work = {}, {}
    for thing in garden.things():
        if thing.maker == NAME and thing.name.startswith(LITTER) and thing.bed not in litters:
            litters[thing.bed] = thing
            work[thing.bed] = list(_leaves(thing.text))
    for bed in fallen:
        work.setdefault(bed, [[], []])
    changed = set()

    for bed, (leaves, others) in work.items():                 # the oldest have gone into the ground
        kept = [leaf for leaf in leaves if (today - leaf[0]).days < LIES]
        if len(kept) != len(leaves):
            work[bed][0] = kept
            changed.add(bed)
            if leaves and not kept and bed not in fallen:
                gone.append(bed)

    if gale:                                                   # a gale moves what lies loose in an open bed
        for bed in sorted(work, key=lambda b: -len(work[b][0])):
            leaves = work[bed][0]
            if not leaves or bed not in beds:
                continue
            would = set(changed) | {bed} | ({CORNER} if bed != CORNER and CORNER in beds else set())
            if len(would | set(fallen)) > MAKES_A_DAY:
                continue
            wind = _number(getattr(sky, "wind", None), 7.0, 0.0, 12.0)
            shelter = _number(getattr(beds[bed], "shelter", None), 0.5, 0.0, 1.0)
            share = min(0.8, 0.2 * (wind - 6.0)) * (1.0 - shelter)
            n = _how_many(share, len(leaves), rng)
            if n <= 0:
                continue
            took = set(rng.sample(range(len(leaves)), n))
            blown = [leaves[i] for i in sorted(took)]
            work[bed][0] = [leaf for i, leaf in enumerate(leaves) if i not in took]
            changed.add(bed)
            if bed != CORNER and CORNER in beds:
                work.setdefault(CORNER, [[], []])
                work[CORNER][0].extend((today, plant, colour, word) for _, plant, colour, word in blown)
                changed.add(CORNER)
                if n >= 3:                                     # a leaf or two is not worth a line in the chronicle
                    gales.append("the wind took %d leaves out of the %s into the %s" % (n, bed, CORNER))
            elif n >= 3:
                gales.append("the wind carried %d leaves out of the %s, over the wall" % (n, bed))

    for bed, dropped in fallen.items():                        # today's leaves, laid where they fell
        work[bed][0].extend((today, plant, colour, word) for plant, colour, word in dropped)
        changed.add(bed)

    # 3. written, bed by bed, the biggest change first
    for bed in sorted(changed, key=lambda b: -len(work[b][0]))[:MAKES_A_DAY]:
        leaves, others = work[bed]
        leaves = sorted(leaves, key=lambda leaf: leaf[0])[-LEAVES_MOST:]
        if not leaves and not others:
            if bed in litters:
                garden.unmake(bed, litters[bed].name, "the last of the leaves have gone into the ground")
            continue
        text = _litter(bed, leaves, others)
        names = [litters[bed].name] if bed in litters else [LITTER] + ["%s-%s" % (LITTER, hands.roman(n)) for n in (2, 3, 4)]
        for name in names:
            if garden.make(bed, name, text):
                break

    _catkins(garden, rng)                                      # 4. the pollen of the seres shedding today

    for plant, bed in firsts[:2]:
        lines.append("the wind laid the first leaves of the year under %s, in the %s" % (plant, bed))
    lines = gales[:2] + lines
    for bed in gone[:1]:
        lines.append("the last of the leaves in the %s have gone into the ground" % bed)

    ctx.save(_text(today, wearing, said))
    return lines[:3]


def _shedding(garden) -> list:
    """The seres whose catkins are shedding today, as their kind counts them (flowers), the first forty."""
    shedding = []
    for plant in garden.plants(kind="sere"):
        if not plant.dead and plant.flowers > 0:
            shedding.append(plant)
            if len(shedding) >= SHEDDING_MOST:
                break
    return shedding


def _apart(a, b) -> float:
    """How far apart two places in one bed are (0..1.42); 1 if either cannot be read."""
    try:
        apart = math.hypot(float(a[0]) - float(b[0]), float(a[1]) - float(b[1]))
    except Exception:
        return 1.0
    return apart if math.isfinite(apart) else 1.0


def _catkins(garden, rng) -> None:
    """Pollen from every sere shedding today to the others that are: within its own bed, the nearer the likelier;
    to another bed by a small chance. The ground keeps what reached each plant for its next day."""
    shedding = _shedding(garden)
    for giver in shedding:
        for taker in shedding:
            if taker.where == giver.where:
                continue
            if taker.bed == giver.bed:
                chance = max(0.2, 0.9 - 0.6 * _apart(giver.at, taker.at))
            else:
                chance = ACROSS
            if rng.random() < chance:
                garden.pollen(giver, taker)


def _leaf_word(n) -> str:
    return "leaf" if n == 1 else "leaves"


def _fall_year(day) -> int:
    """The year an autumn's fall belongs to: a leaf let go in January fell in the autumn before."""
    return day.year if day.month >= 7 else day.year - 1


# ----------------------------------------------------------------- at the gate

def present(garden, ctx):
    wind = _number(getattr(ctx.sky, "wind", None), 0.0, 0.0, 12.0)
    lying = [] if wind < 5 else [thing for thing in garden.things()
                                 if thing.maker == NAME and thing.name.startswith(LITTER) and _leaves(thing.text)[0]]
    if lying:
        bed = sorted(lying, key=lambda thing: -len(_leaves(thing.text)[0]))[0].bed
        if wind >= GALE:
            return "A gale: the fallen leaves in the %s are on the move" % bed
        return "The wind is getting under the fallen leaves in the %s" % bed
    shedding = _shedding(garden) if wind >= 3 else []      # (a catkin sheds in a breeze of 3 in its own bed)
    if shedding:
        return "The wind is taking the pollen off the catkins of %s, in the %s" % (shedding[0].name, shedding[0].bed)
    return None


# --------------------------------------------------------------- the drawing

def draw(text, ctx, pen):
    """The litter from above: each leaf lying flat in the colour it turned, its word beneath it, the newest
    uppermost; those lying sixty days or more in grey. Centimetres."""
    leaves, _ = _leaves(text)
    today = ctx.date if isinstance(getattr(ctx, "date", None), datetime.date) else None
    pen.unit_name = "cm"
    pen.align = "center"
    if not leaves:
        pen.note("nothing lies here now")
        return
    newest_first = sorted(leaves, key=lambda leaf: leaf[0], reverse=True)
    shown = newest_first[:DRAWN_MOST]
    per_row = 8
    pitch_x, pitch_y = 8.0, 7.0
    greyed = 0
    for i, (day, plant, colour, word) in enumerate(shown):
        row, col = divmod(i, per_row)
        in_row = min(per_row, len(shown) - row * per_row)
        x = (col - (in_row - 1) / 2.0) * pitch_x
        y = -row * pitch_y
        h = zlib.crc32(("%s|%s|%d" % (day, word, i)).encode("utf-8"))
        tilt = ((h % 61) - 30) * math.pi / 180.0
        x += ((h >> 8) % 21 - 10) * 0.07
        y += ((h >> 16) % 21 - 10) * 0.05
        length = 2.0 + 0.35 * max(1, len(word))
        old = today is not None and (today - day).days >= GREY
        greyed += 1 if old else 0
        _leaf(pen, x, y, tilt, length, "dead" if old else colour)
        pen.label(x, y - 2.9, word, 12, "dead" if old else "ink")

    by_plant = {}
    for day, plant, colour, word in leaves:
        by_plant[plant] = by_plant.get(plant, 0) + 1
    whence = sorted(by_plant.items(), key=lambda item: (-item[1], item[0]))
    count = "%d %s" % (len(leaves), _leaf_word(len(leaves)))
    if len(shown) < len(leaves):
        count += " (%d drawn, the rest under them)" % len(shown)
    if len(whence) == 1:
        pen.note("%s, from %s" % (count, whence[0][0]))
    else:
        pen.note("%s: %s" % (count, ", ".join("%d from %s" % (n, plant) for plant, n in whence)))
    days = sorted(leaf[0] for leaf in leaves)
    since = ("lying since %s" % _said(days[0], today) if days[0] == days[-1]
             else "lying since %s, the newest since %s" % (_said(days[0], today), _said(days[-1], today)))
    if greyed:
        since += "; %d grey, rotting where they lie" % sum(1 for leaf in leaves if (today - leaf[0]).days >= GREY)
    pen.note(since)
    pen.note("a hand may rake them onto the heap")


def _leaf(pen, x, y, angle, length, ink):
    """One leaf lying along `angle`: a pointed blade, its midrib, and a short stalk."""
    ca, sa = math.cos(angle), math.sin(angle)
    half = 0.19 * length
    pts = []
    for along, across in ((-0.5, 0.0), (-0.22, 0.85), (0.15, 1.0), (0.42, 0.55),
                          (0.5, 0.0), (0.42, -0.55), (0.15, -1.0), (-0.22, -0.85)):
        ax, ay = along * length, across * half
        pts.append((x + ax * ca - ay * sa, y + ax * sa + ay * ca))
    pen.polyline(pts, 2.5, ink, closed=True)
    pen.line(x - 0.5 * length * ca, y - 0.5 * length * sa, x + 0.5 * length * ca, y + 0.5 * length * sa, 2.0, ink)
    pen.line(x - 0.5 * length * ca, y - 0.5 * length * sa, x - 0.64 * length * ca, y - 0.64 * length * sa, 2.0, ink)

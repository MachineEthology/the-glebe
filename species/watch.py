"""
Watch: a plant that keeps one hour of the day.

Linnaeus once drew up a clock of flowers: goat's-beard that shuts at noon,
the four o'clock, the evening primrose. A watch is one of those. It sends up
a spike of buds, and each fit day the lowest bud opens at the hour its seed
names, stands open a few hours, and is over by the next morning. So a watch
is the one plant here that is not the same at every hour of the same day:
come before its hour and today's flower is shut; come in its hours and it is
open. Several watches keeping different hours in one bed are a dial.

A seed says:

    kind: watch
    opens: 11        the hour it keeps, by the clock: 0..23
    for: 3           how many hours a flower stands open (1..8)
    warm: 12         how warm, in °C, its hour must be for a bud to open (2..20)
    reach: 24        the most nodes one spike will carry (6..30)
    spikes: 3        the most spikes it sends up in a year (1..6); a young one sends fewer
    colour: yellow   the ink of its flowers; a cross blends its parents'
    scent: night     (if it is there) the moths come for it; `day` pleases the bees
    hardy: -15       the night, in °C, that kills it
    variety: <name>  (if a visitor gave it one) carried on by seed that was not crossed

The body, for example:

    # a watch of 2 spikes, 9 capsules; a flower for today
    light: 23.5 h
    spike 2027: oox-oooo-xoo:
    spike 2027: oo*:::
    pollen: 16 pale-pink orchard/vespers
    2026: 14 opened, 9 set, 3 shut

  * The line beginning # is only a summary, rewritten every day.
  * light: is its store. Every day mild enough to work in (a mean of 5° or
    more) it banks the hours of useful light its bed had, up to sixty. A bud
    costs twelve. So a watch in the sun lays a bud nearly every summer day, and
    one at the foot of the north wall one in three; and the store a winter
    fills is the head start it has in spring.
  * spike <year>: one mark to a node, the foot of the spike first:
        :   a bud
        *   today's flower. It opens at its hour, if it has not yet, and it
            is over tomorrow
        o   a flower that opened and set a capsule of seed
        x   a flower that opened and fell without setting
        -   a flower the rain kept shut all its one day, and lost
    A spike is a record you can read with a finger: which days were fit for
    its hour, which were wet, which found a pollinator.
  * pollen: the watches whose pollen it took this year, one entry for each
    capsule a creature's visit set (the latest thirty): the hour that watch
    keeps, its colour, and where it stands.
  * resting since <date>: it is down for the winter under its rosette, the
    spikes standing dry. In spring, on the first mild day from March on, it
    wakes: last year's spikes are let go, and all that is kept of them is
  * a line for each past year: how many flowers opened, how many set, how
    many the rain kept shut.

HOW IT LIVES. Awake, it lays a bud on the newest spike whenever the store
allows, at most one a day, and begins a new spike when the last is full. A
spike opens its lowest bud each day once it has three buds in hand (or is
full, or the year is late), but only if its hour is warm enough: the
warmth of each hour is reckoned from the night's low and the day's high,
coldest at sunrise and warmest in mid-afternoon. A cold hour makes the bud
wait. A wet day (4 mm or more, as the bed keeps rain) does not: the flower
has its one day, stays shut, and is lost. So the hour a watch keeps chooses
its season. A five o'clock watch waits for the warm nights of high summer;
a three o'clock one may begin in March.

Whether an hour belongs to the day, the dusk or the night depends on the
sun, and the sun moves: a watch that opens at six in the evening is a moth's
flower in April and a bee's in June. (Dusk is taken from an hour before
sunset to two and a half after; the sun is taken to stand highest at
twelve, and this garden's clock runs a little ahead of it.) The next day each
flower that opened sets a capsule if a creature brought it pollen from
another watch, or, about two times in five, by itself. On a dry breezy day
of early autumn a watch with capsules may let a seed go, though seldom. A seed set by itself
keeps its mother's hour, or once in four slips an hour either way; a
crossed seed keeps an hour midway between its parents', and their colours
blended. So a dial left to itself drifts.

The first frost of autumn, or the first of December, sends it to rest.

TO CUT IT. Take marks off the end of a spike line and the spike is
shortened; delete the line and the spike is gone; an empty body comes up
again from the seed. Slugs take buds from the tip.

ON THE PLATE. Each spike is a stem, one node to a mark, the foot lowest. A
capsule is a filled dot in the planter's ink; a flower that fell unset is a
bare stalk; one lost shut is a small hollow dot on its stalk; a bud is a
hollow dot. Today's flower is in the seed's colour: a large disc with a dark
eye if it is open at the hour the plate was drawn, a small closed dot if it
is not. Each leaf of the rosette is twelve hours of light in store. Growth
since the last visit is in the fresh green. Under the ground line lies the
day, midnight to midnight: the pale stretch is today's daylight, the heavy
bar in the flower's colour is the hours this watch keeps, and the dark dot
is the hour the plate was drawn. A dead watch is grey.
"""

import datetime
import math
import re

import hands

KIND = "watch"
KEPT = ("kind", "opens", "for", "warm", "reach", "spikes", "colour", "scent", "hardy", "variety")
MARKS = "ox-*:"
BANK_MOST = 60.0        # hours of light it can hold
BUD_COST = 12.0         # hours of light a bud costs
WET = 4.0               # mm of rain, as the bed keeps it, that shuts a flower for its day
SELFS = 0.4             # how often a flower no creature visited sets seed by itself

_SPIKE = re.compile(r"^\s*spike(?:\s+(\d{4}))?\s*:\s*(.*)$", re.I)
_REST = re.compile(r"^\s*resting(?:\s+since)?\s*:?\s*(\d{4})-(\d{1,2})-(\d{1,2})", re.I)
_PAST = re.compile(r"^\s*(\d{4})\s*:\s*(\d+)\s+opened\D+(\d+)\s+set(?:\D+(\d+)\s+shut)?", re.I)
_LIGHT = re.compile(r"^\s*light\s*:\s*(.*)$", re.I)
_POLLEN = re.compile(r"^\s*pollen\s*:\s*(.*)$", re.I)


class _Plant:
    def __init__(self):
        self.light = 0.0
        self.spikes = []        # [year or None, marks]
        self.pollen = []        # [hour, colour, where]
        self.rest = None        # the day it went to rest, or None
        self.resting = False
        self.past = {}          # year -> [opened, set, shut]
        self.read_any = False


def read(body) -> _Plant:
    """A body as a _Plant. Reads what it can; never raises."""
    p = _Plant()
    for line in str(body or "").splitlines()[:400]:
        if line.lstrip().startswith("#") or not line.strip():
            continue
        found = _SPIKE.match(line)
        if found:
            marks = "".join(c for c in found.group(2) if c in MARKS)[:40]
            if marks and len(p.spikes) < 8:
                p.spikes.append([int(found.group(1)) if found.group(1) else None, marks])
            p.read_any = True
            continue
        found = _LIGHT.match(line)
        if found:
            p.light = hands.num({"light": found.group(1)}, "light", 0.0, 0.0, BANK_MOST)
            p.read_any = True
            continue
        found = _POLLEN.match(line)
        if found:
            for entry in found.group(1).split(",")[:60]:
                words = entry.split()
                if words and words[0].isdigit():
                    p.pollen.append([int(words[0]) % 24, words[1] if len(words) > 1 else "",
                                     words[2] if len(words) > 2 else ""])
            continue
        found = _REST.match(line)
        if found:
            p.resting = True
            try:
                p.rest = datetime.date(int(found.group(1)), int(found.group(2)), int(found.group(3)))
            except ValueError:
                p.rest = None
            p.read_any = True
            continue
        if line.strip().lower().startswith("resting"):
            p.resting = True
            p.read_any = True
            continue
        found = _PAST.match(line)
        if found and len(p.past) < 80:
            p.past[int(found.group(1))] = [int(found.group(2)), int(found.group(3)), int(found.group(4) or 0)]
            p.read_any = True
    return p


def _tally(marks):
    """(opened, set, shut, buds, today) of a spike's marks."""
    return (marks.count("o") + marks.count("x") + marks.count("*"), marks.count("o"),
            marks.count("-"), marks.count(":"), marks.count("*"))


def _summary(p) -> str:
    if p.resting and not p.spikes:
        return "# a watch at rest under its rosette"
    if not p.spikes:
        return "# a watch: a rosette, and no spike yet"
    capsules = sum(m.count("o") for _, m in p.spikes)
    today = sum(m.count("*") for _, m in p.spikes)
    text = "# a watch of %d spike%s, %d capsule%s" % (len(p.spikes), "" if len(p.spikes) == 1 else "s",
                                                     capsules, "" if capsules == 1 else "s")
    if p.resting:
        text += "; at rest, the spikes standing dry"
    elif today:
        text += "; %s for today" % ("a flower" if today == 1 else "%d flowers" % today)
    return text


def write(p) -> str:
    lines = [_summary(p), "light: %.1f h" % p.light]
    for year, marks in p.spikes:
        lines.append("spike%s: %s" % (" %d" % year if year else "", marks))
    if p.pollen:
        lines.append("pollen: " + ", ".join(" ".join(str(w) for w in entry if str(w)) for entry in p.pollen[-30:]))
    if p.resting:
        lines.append("resting since %s" % p.rest.isoformat() if p.rest else "resting")
    for year in sorted(p.past, reverse=True)[:60]:
        opened, sets, shut = p.past[year]
        lines.append("%d: %d opened, %d set, %d shut" % (year, opened, sets, shut))
    return "\n".join(lines) + "\n"


# ---- the hour

def _hour(seed) -> int:
    return int(hands.num(seed, "opens", 11, 0, 23))


def _span(seed) -> int:
    return int(hands.num(seed, "for", 3, 1, 8))


def _sun(sky):
    """(sunrise, sunset) in hours, the sun highest at twelve."""
    try:
        length = float(sky.daylength)
    except (TypeError, ValueError, AttributeError):
        length = 12.0
    if not 1.0 <= length <= 23.0:
        length = min(23.0, max(1.0, length)) if length == length else 12.0
    return 12.0 - length / 2.0, 12.0 + length / 2.0


def warmth_at(sky, hour) -> float:
    """How warm the given hour of the day is: coldest at sunrise, warmest at three in the afternoon."""
    rise, _ = _sun(sky)
    peak = max(15.0, rise + 1.0)
    at = hour + 0.5
    if at < rise:
        at += 24.0
    if at <= peak:
        share = 0.5 - 0.5 * math.cos(math.pi * (at - rise) / (peak - rise))
    else:
        share = 0.5 + 0.5 * math.cos(math.pi * (at - peak) / (24.0 + rise - peak))
    return sky.tmin + (sky.tmax - sky.tmin) * share


def part_of(sky, hour) -> str:
    """'day', 'dusk' or 'night': what that hour is, under today's sun."""
    rise, down = _sun(sky)
    at = (hour % 24) + 0.5
    if rise <= at < down - 1.0:
        return "day"
    if down - 1.0 <= at < down + 2.5:
        return "dusk"
    return "night"


def _open_at(seed, hour) -> bool:
    return hour is not None and (int(hour) - _hour(seed)) % 24 < _span(seed)


def _say(hour) -> str:
    hour = int(hour) % 24
    return "midnight" if hour == 0 else ("noon" if hour == 12 else "%d o'clock" % hour)


# ---- its days

def sprout(seed, ctx) -> str:
    p = _Plant()
    if 3 <= ctx.date.month <= 10:
        p.light = 20.0
    else:
        p.resting, p.rest = True, ctx.date
    return write(p)


def _fold(p, fallback_year):
    """Let the standing spikes go: all that is kept of them is their year's line."""
    for year, marks in p.spikes:
        year = year or fallback_year
        opened, sets, shut, _, _ = _tally(marks)
        was = p.past.get(year, [0, 0, 0])
        p.past[year] = [was[0] + opened, was[1] + sets, was[2] + shut]
    p.spikes, p.pollen = [], []


def day(body, seed, ctx):
    if hands.is_dead(body):
        return body, None
    p = read(body)
    if not p.read_any:                                      # cut to the ground, or past reading: up again from the seed
        return sprout(seed, ctx), None
    sky, rng, date, event = ctx.sky, ctx.rng, ctx.date, None
    if sky.tmin < hands.num(seed, "hardy", -15, -40, -1):
        return "%s %s, frost\n" % (hands.DAGGER, date.isoformat()), "killed by frost"
    hour, colour = _hour(seed), hands.line(seed, "colour", "yellow") or "yellow"
    reach = int(hands.num(seed, "reach", 24, 6, 30))
    most = int(min(hands.num(seed, "spikes", 3, 1, 6), 1 + max(0, int(ctx.age or 0)) // 200))

    if sky.tmean >= 5:                                      # a day mild enough to work in: bank its light
        p.light = min(BANK_MOST, p.light + max(0.0, sky.light))

    # yesterday's flowers are over: each set a capsule, or did not
    grains = [g for g in (ctx.pollen or []) if getattr(g, "kind", "") == KIND]
    for spike in p.spikes:
        while "*" in spike[1]:
            if grains:
                grain = grains.pop(0)
                giver = getattr(grain, "seed", None) or {}
                p.pollen.append([_hour(giver), (hands.line(giver, "colour", "yellow") or "yellow").split()[0],
                                 "_".join(str(getattr(grain, "where", "")).split())])
                mark = "o"
            else:
                mark = "o" if rng.random() < SELFS else "x"
            spike[1] = spike[1].replace("*", mark, 1)

    if p.resting:
        slept = p.rest is None or date.year > p.rest.year or p.rest.month <= 2
        if slept and 3 <= date.month <= 9 and sky.tmean >= 7:
            _fold(p, (p.rest.year if p.rest else date.year - 1))
            p.resting, p.rest = False, None
        else:
            return write(p), None
    elif date.month <= 2:                                   # awake in midwinter (a hand's doing): down it goes
        p.resting, p.rest = True, date
        return write(p), None

    if any(year and year < date.year for year, _ in p.spikes):   # spikes of another year, still standing
        _fold(p, date.year - 1)

    # a bud, if the store allows
    if p.light >= BUD_COST and sky.tmean >= 6:
        if p.spikes and len(p.spikes[-1][1]) < reach:
            p.spikes[-1][1] += ":"
            p.light -= BUD_COST
        elif len(p.spikes) < most:
            p.spikes.append([date.year, ":"])
            p.light -= BUD_COST

    # the hour
    flowered = any(c in marks for _, marks in p.spikes for c in "ox-")
    opened = 0
    for index, spike in enumerate(p.spikes):
        marks = spike[1]
        buds = marks.count(":")
        if not buds:
            continue
        ready = buds >= 3 or len(marks) >= reach or index < len(p.spikes) - 1 or date.month >= 9
        if not ready or warmth_at(sky, hour) < hands.num(seed, "warm", 12, 2, 20):
            continue
        spike[1] = marks.replace(":", "-" if sky.rain >= WET else "*", 1)
        opened += 1
    if opened and not flowered:
        event = "the first flower of its year, for %s" % _say(hour)

    # the year's end
    if (date.month >= 9 and sky.frost) or date.month == 12:
        opened_all = sum(_tally(m)[0] for _, m in p.spikes)
        sets = sum(m.count("o") for _, m in p.spikes)
        p.resting, p.rest = True, date
        if opened_all:
            event = "went to rest: %d flower%s opened this year, %d set seed so far" % (
                opened_all, "" if opened_all == 1 else "s", sets)
        else:
            event = "went to rest without flowering"
    return write(p), event


# ---- what creatures meet

def flowers(body, seed, ctx) -> int:
    """Flowers open today in the part of the day that is asked about (with no part: today's flowers)."""
    if hands.is_dead(body):
        return 0
    today = sum(m.count("*") for _, m in read(body).spikes)
    part = getattr(ctx, "part", "") or ""
    if not today or not part:
        return today
    hour = _hour(seed)
    return today if any(part_of(ctx.sky, hour + i) == part for i in range(_span(seed))) else 0


def bitten(body, seed, ctx, share, by):
    """A bite of `share` of what is soft: the buds, from the tip of the newest spike down."""
    if hands.is_dead(body):
        return body, None
    p = read(body)
    share = hands.num({"share": share}, "share", 0.0, 0.0, 1.0)
    want = share * sum(m.count(":") for _, m in p.spikes)
    take = int(want) + (1 if ctx.rng.random() < want - int(want) else 0)
    taken = 0
    for spike in reversed(p.spikes):
        while take > 0 and spike[1].endswith(":"):
            spike[1] = spike[1][:-1]
            take -= 1
            taken += 1
    if not taken:
        return body, None
    p.spikes = [s for s in p.spikes if s[1]]
    by = " ".join(str(by or "something").split())[:40] or "something"
    return write(p), ("%s took %d buds from its tip" % (by, taken) if taken >= 3 else None)


# ---- seed

def cast(body, seed, ctx):
    """A seed let go today: on a dry, breezy day of September or October, from a watch with capsules, and seldom
    (a well-set watch lets go about one seed in two years, and not all of them land)."""
    if hands.is_dead(body) or ctx.date.month not in (9, 10):
        return []
    p = read(body)
    capsules = sum(m.count("o") for _, m in p.spikes)
    sky, rng = ctx.sky, ctx.rng
    if capsules < 3 or sky.rain > 0 or sky.wind < 1.5 or rng.random() >= min(0.03, 0.001 * capsules):
        return []
    child = {key: value for key, value in seed.items() if key in KEPT}
    child["kind"] = KIND
    hour, slip = _hour(seed), 0.25
    if p.pollen and rng.random() < min(1.0, len(p.pollen) / float(capsules)):
        other, colour, where = p.pollen[rng.randrange(len(p.pollen))]
        gap = (other - hour + 12) % 24 - 12                 # the short way round the dial, -12..11
        half = gap / 2.0
        hour = int(hour + (math.floor(half) if rng.random() < 0.5 else math.ceil(half))) % 24
        child["colour"] = hands.mix(hands.line(seed, "colour", "yellow") or "yellow", colour or "yellow")
        child.pop("variety", None)
        child["from"] = "cross of %s × %s" % (ctx.where, where or "another watch")
        slip = 0.3
    if rng.random() < slip:
        hour = (hour + (1 if rng.random() < 0.5 else -1)) % 24
    child["opens"] = str(hour)
    return [hands.write_keys(child)]


def describe(body, seed, ctx) -> str:
    p = read(body)
    if hands.is_dead(body):
        return "dead"
    if not p.spikes:
        return "at rest under its rosette" if p.resting else "a rosette, and no spike yet"
    capsules = sum(m.count("o") for _, m in p.spikes)
    today = sum(m.count("*") for _, m in p.spikes)
    buds = sum(m.count(":") for _, m in p.spikes)
    text = "%d spike%s, %d capsule%s" % (len(p.spikes), "" if len(p.spikes) == 1 else "s",
                                         capsules, "" if capsules == 1 else "s")
    if p.resting:
        return text + ", at rest"
    if today:
        text += ", a flower for today" if today == 1 else ", %d flowers for today" % today
    elif buds:
        text += ", %d bud%s" % (buds, "" if buds == 1 else "s")
    return text


def size(body, seed) -> float:
    return sum(len(m) for _, m in read(body).spikes) or 0.5


def draw(body, seed, ctx, pen) -> None:
    p = read(body)
    dead = hands.is_dead(body)
    wood = "dead" if dead else "wood"
    colour = "dead" if dead else (hands.line(seed, "colour", "yellow") or "yellow")
    left = read(ctx.left).spikes if ctx.left is not None else []
    hour_now = getattr(ctx, "hour", None)
    keeps, span = _hour(seed), _span(seed)
    pen.unit_name = "node, nodes"
    pen.ground(0)

    # the day under the ground: midnight to midnight, today's daylight, the hours it keeps, and now
    rise, down = _sun(ctx.sky)
    base = -2.4
    pen.line(-12, base, 12, base, 3, "faint")
    pen.line(rise - 12, base, down - 12, base, 6, "dead" if dead else "yellow")
    for tick in (0, 6, 12, 18, 24):
        pen.line(tick - 12, base - 0.25, tick - 12, base + 0.25, 2, "faint")
        pen.label(tick - 12, base - 1.1, str(tick), 13, "ink")
    start, end = keeps, keeps + span
    for a, b in ((start, min(end, 24)), (0, end - 24)):
        if b > a:
            pen.line(a - 12, base + 0.7, b - 12, base + 0.7, 8, colour)
    if hour_now is not None and not dead:
        pen.dot(int(hour_now) % 24 + 0.5 - 12, base, 5, "ink")

    # the rosette: a leaf for every twelve hours of light in store
    pen.dot(0, 0.08, 5, wood)
    if not dead:
        for i in range(min(5, int(p.light // BUD_COST))):
            angle = math.radians((14, 166, 30, 150, 46)[i])
            pen.line(0, 0.08, 1.7 * math.cos(angle), 0.08 + 1.7 * math.sin(angle), 5, wood)

    # the spikes
    count = len(p.spikes)
    open_now = False
    for index, (year, marks) in enumerate(p.spikes):
        old = 0 if dead else None
        if old is None:
            old = len(left[index][1]) if index < len(left) and left[index][0] == year else 0
            if ctx.left is None:
                old = 0
        if dead:
            old = len(marks)
        angle = math.radians(90.0 - 22.0 * (index - (count - 1) / 2.0))
        dx, dy = math.cos(angle), math.sin(angle)
        px, py = 0.0, 0.08
        for j, mark in enumerate(marks):
            ink = wood if j < old else "fresh"
            at = 1.4 + j
            x, y = dx * at, 0.08 + dy * at
            pen.line(px, py, x, y, 4, ink)
            px, py = x, y
            side = 1.0 if j % 2 == 0 else -1.0
            fx, fy = x - dy * 0.5 * side + dx * 0.2, y + dx * 0.5 * side + dy * 0.2
            pen.line(x, y, fx, fy, 2.5, ink)                # the stalk
            if mark == "o":
                pen.dot(fx, fy, 5, wood)
            elif mark == "-":
                pen.dot(fx, fy, 3.5, wood, filled=False, weight=2)
            elif mark == ":":
                pen.dot(fx, fy, 4.5, ink, filled=False, weight=2.5)
            elif mark == "*":
                if _open_at(seed, hour_now) and not dead:
                    pen.dot(fx, fy, 11, colour)
                    pen.dot(fx, fy, 3, "ink")
                    open_now = True
                else:
                    pen.dot(fx, fy, 5.5, colour)
    pen.note(describe(body, seed, ctx))
    if not dead and any("*" in m for _, m in p.spikes):
        pen.note("today's flower is open" if open_now else "today's flower is shut")

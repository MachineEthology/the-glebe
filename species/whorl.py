"""
Whorl: a rosette that lays its leaves one at a time, each a fixed turn from the last.

Houseleeks do this on walls and roofs, and so does the head of a sunflower. The
growing point sits at the centre. Each new leaf comes out a set part of a full
turn round from the one before, and pushes the older ones outward. That one
number decides what the whole rosette looks like, and how well it lives.

A seed says:

    kind: whorl
    turn: 0.25         how far round the next leaf is laid, as a share of a full turn (0.02..0.98).
                       A number over 1 is read as degrees: 90 is a quarter turn.
    most: 55           the leaves a full rosette holds (8..144)
    leaf: plain        plain, waxy (it keeps its water longer) or downy (it takes four degrees more frost)
    hardy: -20         the night, in °C, that kills it
    colour: pink       the ink of its flowers
    chicks: 3          how many offsets it throws in its life (0..6)
    variety: ...       (if a visitor named it) carried on by its offsets and its own seed, never by a cross

Why the turn matters. A leaf that comes out straight above an older one takes
its light. With a turn of one half, every leaf stands over the leaf before
last, and the rosette starves in its own shade: two ranks, and slow. A third
gives three ranks, a little better. The more leaves pass before one stands
over another, the more light each keeps, and the faster the rosette grows.
Some turns never bring a leaf back over another at all. The packets in the
seedbox are three answers to that. Sow one unread, come back in a season,
count its ranks or its spirals on the plate, and then open the seed.

A hand may change `turn:` in the seed of a growing plant. The leaves already
laid stay where they are; the new ones follow the new turn.

The body is a line of state for each thing the plant keeps, then a line for
each leaf, the oldest first:

    a rosette of 23 leaves, 1 dry
    laid: 24, the last at 142.508°
    store: 0.64
    offsets: 1, the last on 2027-06-11
    leaf 1 at 0° dry
    leaf 2 at 138°
    ...

  * `laid:` is how many leaves it has laid in its life and where the last one
    went. The next leaf is laid one turn on from there.
  * `store:` is the water it holds in its leaves, 0 to 1. Rain fills it and
    warm days draw on it. It grows poorly on an empty store.
  * `thirst:` counts days on an empty store. Every twenty-five of them the
    outermost living leaf goes dry. A dry leaf is kept, and shades nothing.
  * `sodden:` counts days of standing in wet ground, and falls back a day
    for each day out of it. At twenty-eight it rots: this is a plant for the stones and the wall top, not for the pond.
  * `offsets:` are the chicks it has thrown. Each takes root beside it as a
    plant of its own, of the same seed.
  * `stalk:` appears once the rosette is full and the long days of a summer
    have come (a rosette that fills late waits for the next one). It
    counts the days of its one flowering: the stem rises for a fortnight,
    stands in flower for a month, sets seed, and then the rosette dies, as a
    houseleek's does. Its chicks live on.

To cut it, take leaf lines out: any of them, in any order. The rosette goes
on from where it last laid. Empty the body and it comes up again from the
seed. It is firm, not thorny: each leaf is its own line and parts cleanly.

What creatures meet in it: its flowers, open by day while it stands in
flower, and very little else. It is tight and tough. A slug gets one outer
leaf now and then, nothing from a waxy leaf and nothing from a young rosette;
a large mouth takes its share from the outside inward. The centre is never
reached, so no bite kills it. Pollen of
another whorl carried to it makes a crossed seed: its turn halfway between the
parents' turns, its colour between their colours. A cross of two good turns is
not always a good turn.

On the plate it is seen from above. Each leaf is drawn as the part of it that
shows beyond the younger leaves: a small pointed blade, the newest at the
centre and the oldest at the rim. In the planter's ink; what was laid since
the last visit in the fresh green; a dry leaf in a broken line; a doubled
outline for a waxy leaf, two dots along it for a downy one. The dot at the
centre is the growing point. A ring round it is the stem rising, and dots in
its colour are the flowers. A dead whorl is grey. One unit is a centimetre.
"""

import math
import re

import hands

KIND = "whorl"
KEPT = ("kind", "turn", "most", "leaf", "hardy", "colour", "chicks", "variety")     # what its own seed carries on
GOLDEN = 0.381966
WIDTH = 0.05            # half the width of a leaf, as a share of a turn, for the shade it throws
REACH = 21              # how many younger leaves can stand over an older one
THIN = 0.93             # each leaf further up shades less
LEAVES_READ = 200
RISE, BLOOM, SPENT = 15, 30, 45      # days of the stalk: in flower from RISE, setting seed from BLOOM, dead at SPENT

_LEAF = re.compile(r"^\s*leaf\s+(\d{1,5})\s+at\s+(-?\d{1,4}(?:[.,]\d{1,4})?)\s*°?\s*(.*)$", re.I)
_KEY = re.compile(r"^\s*(laid|store|sodden|thirst|stalk|offsets)\s*:\s*(.*)$", re.I)
_NUM = re.compile(r"-?\d+(?:[.,]\d+)?")
_DATE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


# ---- reading and writing a body

class Rosette:
    def __init__(self):
        self.leaves = []        # [number, angle in degrees, dry?], in the order laid
        self.laid = 0
        self.last = None        # the angle the last leaf was laid at, kept finer than the leaf lines keep it
        self.store = 0.5
        self.sodden = 0
        self.thirst = 0
        self.stalk = 0
        self.offsets = 0
        self.offset_day = ""

    def living(self):
        return [leaf for leaf in self.leaves if not leaf[2]]


def _numbers(text):
    out = []
    for found in _NUM.findall(str(text or ""))[:4]:
        try:
            out.append(float(found.replace(",", ".")))
        except ValueError:
            pass
    return out


def read(body) -> Rosette:
    """A body as a Rosette. Reads what it can and never raises."""
    r = Rosette()
    seen = set()
    for line in str(body or "").splitlines()[:2000]:
        found = _LEAF.match(line)
        if found and len(r.leaves) < LEAVES_READ:
            number = int(found.group(1))
            if number in seen or number < 1:
                continue
            seen.add(number)
            try:
                angle = float(found.group(2).replace(",", ".")) % 360.0
            except ValueError:
                continue
            r.leaves.append([number, angle, "dry" in found.group(3).lower()])
            continue
        found = _KEY.match(line)
        if not found:
            continue
        key, numbers = found.group(1).lower(), _numbers(found.group(2))
        if key == "laid" and numbers:
            r.laid = int(max(0, min(100000, numbers[0])))
            if len(numbers) > 1:
                r.last = numbers[1] % 360.0
        elif key == "store" and numbers:
            r.store = max(0.0, min(1.0, numbers[0]))
        elif key == "sodden" and numbers:
            r.sodden = int(max(0, min(1000, numbers[0])))
        elif key == "thirst" and numbers:
            r.thirst = int(max(0, min(100000, numbers[0])))
        elif key == "stalk" and numbers:
            r.stalk = int(max(0, min(1000, numbers[0])))
        elif key == "offsets" and numbers:
            r.offsets = int(max(0, min(6, numbers[0])))
            day = _DATE.search(found.group(2))
            r.offset_day = day.group(0) if day else ""
    r.leaves.sort(key=lambda leaf: leaf[0])
    if r.leaves:
        r.laid = max(r.laid, r.leaves[-1][0])
        if r.last is None:
            r.last = r.leaves[-1][1]
    return r


def write(r: Rosette, dead="") -> str:
    living, dry = len(r.living()), len(r.leaves) - len(r.living())
    head = "a rosette of %d lea%s" % (living, "f" if living == 1 else "ves")
    if dry:
        head += ", %d dry" % dry
    lines = [dead] if dead else []
    lines.append(head)
    lines.append("laid: %d, the last at %s°" % (r.laid, ("%.3f" % ((r.last or 0.0) % 360.0)).rstrip("0").rstrip(".")))
    lines.append("store: %.2f" % r.store)
    if r.thirst:
        lines.append("thirst: %d" % r.thirst)
    if r.sodden:
        lines.append("sodden: %d" % r.sodden)
    if r.offsets:
        lines.append("offsets: %d%s" % (r.offsets, ", the last on %s" % r.offset_day if r.offset_day else ""))
    if r.stalk:
        lines.append("stalk: %d" % r.stalk)
    for number, angle, is_dry in r.leaves:
        lines.append("leaf %d at %d°%s" % (number, int(round(angle)) % 360, " dry" if is_dry else ""))
    return "\n".join(lines) + "\n"


# ---- the seed

def turn_of(seed) -> float:
    """The seed's turn as a share of a full turn. A number over 1 is degrees."""
    value = hands.num(seed, "turn", GOLDEN)
    if value > 1.0:
        value = (value % 360.0) / 360.0
    if not (value == value) or value <= 0:
        value = GOLDEN
    return max(0.02, min(0.98, value))


def _most(seed) -> int:
    return int(hands.num(seed, "most", 55, 8, 144))


def _leaf(seed) -> str:
    return hands.word(seed, "leaf", "plain", ("plain", "waxy", "downy"))


def light_kept(angles) -> float:
    """The share of its light a rosette keeps, 0.1..1, from the angles of its living leaves in the order laid.
    A leaf loses light to the younger leaves that stand over it: the nearer round and the fewer leaves between,
    the more."""
    angles = list(angles)[-55:]
    n = len(angles)
    if n < 2:
        return 1.0
    lost = 0.0
    for i in range(n - 1):
        worst, thin = 0.0, 1.0
        for j in range(i + 1, min(n, i + 1 + REACH)):
            d = abs(angles[j] - angles[i]) % 360.0 / 360.0
            d = min(d, 1.0 - d)
            if d < WIDTH:
                worst = max(worst, (1.0 - d / WIDTH) * thin)
            thin *= THIN
        lost += worst
    return max(0.1, 1.0 - lost / (n - 1))


# ---- the days

def sprout(seed, ctx) -> str:
    r = Rosette()
    start = float(ctx.rng.randrange(360))
    step = turn_of(seed) * 360.0
    r.leaves = [[1, start, False], [2, (start + step) % 360.0, False]]
    r.laid, r.last, r.store = 2, (start + step) % 360.0, 0.5
    return write(r)


def day(body, seed, ctx):
    if hands.is_dead(body):
        return body, None
    r = read(body)
    if not r.leaves:
        return sprout(seed, ctx), "came up again from the seed"
    sky, rng, today = ctx.sky, ctx.rng, ctx.date.isoformat()
    trait = _leaf(seed)
    living = r.living()
    if not living:
        return write(r, "† %s, drought" % today), "died of drought"
    if sky.tmin < hands.num(seed, "hardy", -20, -40, 5) - (4 if trait == "downy" else 0):
        return write(r, "† %s, frost" % today), "died of frost"

    # the one flowering: once begun it runs to its end
    if r.stalk:
        r.stalk += 1
        if r.stalk >= SPENT:
            return write(r, "† %s, flowered" % today), "flowered, set seed and died"
        return write(r), ("came into flower" if r.stalk == RISE else None)

    event = None
    # water: the leaves are the store
    warm = min(1.0, sky.warmth / 15.0)
    r.store = max(0.0, min(1.0, r.store + min(0.35, sky.rain / 25.0)
                           - (0.006 + 0.010 * warm) * (0.6 if trait == "waxy" else 1.0)))
    if r.store <= 0.0:
        r.thirst += 1
        if r.thirst % 25 == 0:
            living[0][2] = True
            event = "a leaf dried"
            if len(living) == 1:
                return write(r, "† %s, drought" % today), "died of drought"
    else:
        r.thirst = 0
    # wet feet
    if sky.wet > 0.8:
        r.sodden += 1
        if r.sodden >= 28:
            return write(r, "† %s, rot" % today), "rotted in the wet"
        if r.sodden == 14:
            event = "its outer leaves are going soft in the wet"
    else:
        r.sodden = max(0, r.sodden - 1)

    living = r.living()
    full = len(living) >= _most(seed)
    season = getattr(sky, "season", "")
    if full and season == "summer" and getattr(sky, "daylength", 0.0) >= 14.5 and getattr(ctx, "age", 0) >= 200:
        r.stalk = 1
        return write(r), "sent up its flowering stem"

    # a leaf, if the day allows one
    if not full:
        rich = hands.num(getattr(ctx, "bed", None) or {}, "rich", 0.0, 0.0, 1.0)
        chance = (0.30 * min(1.0, sky.warmth / 12.0) * (0.25 + 0.75 * min(1.0, sky.light / 9.0))
                  * light_kept([leaf[1] for leaf in living]) * (0.3 + 0.7 * min(1.0, r.store / 0.3)) * (1.0 + 0.3 * rich))
        if season == "winter":
            chance *= 0.15
        if rng.random() < chance:
            r.last = ((r.last if r.last is not None else r.leaves[-1][1]) + turn_of(seed) * 360.0) % 360.0
            r.laid += 1
            r.leaves.append([r.laid, r.last, False])

    # an offset, now and then
    if (len(living) >= 21 and season in ("spring", "summer") and r.store > 0.3
            and r.offsets < int(hands.num(seed, "chicks", 3, 0, 6)) and rng.random() < 0.012):
        r.offsets += 1
        r.offset_day = today
        event = "threw an offset"
    return write(r), event


# ---- what creatures meet

def flowers(body, seed, ctx) -> int:
    """Flowers open today: by day only, while the stalk stands in flower."""
    if hands.is_dead(body) or getattr(ctx, "part", "") not in ("", "day"):
        return 0
    r = read(body)
    return 6 + len(r.living()) // 6 if RISE <= r.stalk < SPENT else 0


def bitten(body, seed, ctx, share, by):
    """A houseleek is tight and tough, and gives a mouth very little. A small bite (a slug's) takes one outer leaf
    at most, not every time, and nothing from a waxy leaf or from a rosette of eight leaves or fewer. A large bite
    takes its share from the outside inward. The five leaves at the centre are never reached, so no bite kills it."""
    if hands.is_dead(body):
        return body, None
    r = read(body)
    living = r.living()
    spare = len(living) - 5
    if spare <= 0:
        return body, None
    share = hands.num({"share": share}, "share", 0.0, 0.0, 1.0)
    if share < 0.3:
        if _leaf(seed) == "waxy" or len(living) <= 8 or ctx.rng.random() >= share * 2.0:
            return body, None
        take = 1
    else:
        take = min(spare, int(round(share * len(living))))
    if take <= 0:
        return body, None
    by = " ".join(str(by or "something").split())[:40] or "something"
    gone = set(leaf[0] for leaf in living[:take])
    r.leaves = [leaf for leaf in r.leaves if leaf[0] not in gone]
    news = take >= max(3, len(living) // 4)
    return write(r), ("%s took %d leaves" % (by, take) if news else None)


# ---- seed, and offsets

def cast(body, seed, ctx):
    """An offset on the day it is thrown. Seed while the stalk sets it: a cross if pollen of another whorl was
    really carried here, else now and then its own."""
    if hands.is_dead(body):
        return []
    r = read(body)
    own = {key: value for key, value in seed.items() if key in KEPT}
    own["kind"] = KIND
    if r.offset_day and r.offset_day == ctx.date.isoformat():
        chick = dict(own)
        base = re.sub(r"-chick(-[ivxlc]+)?$", "", str(getattr(ctx, "name", "") or "whorl"))
        chick["name"] = "%s-chick" % base
        chick["rooted"] = "beside its hen"
        return [hands.write_keys(chick)]
    if not (BLOOM <= r.stalk < SPENT):
        return []
    rng = ctx.rng
    grains = [grain for grain in (getattr(ctx, "pollen", None) or [])
              if hands.word(_donor(grain), "kind", "") == KIND and getattr(grain, "where", "") != ctx.where]
    if grains and rng.random() < 0.25:
        return [_crossed(seed, grains[rng.randrange(len(grains))], ctx)]
    if rng.random() < 0.06:
        return [hands.write_keys(own)]
    return []


def _donor(grain) -> dict:
    donor = getattr(grain, "seed", None)
    if isinstance(donor, str):
        donor = hands.read_keys(donor)
    return donor if isinstance(donor, dict) else {}


def _crossed(seed, grain, ctx) -> str:
    """A seed of this whorl crossed with the one whose pollen was carried here: halfway between them, with no variety."""
    donor = _donor(grain)
    child = {
        "kind": KIND,
        "turn": ("%.6f" % ((turn_of(seed) + turn_of(donor)) / 2.0)).rstrip("0"),
        "most": "%d" % round((_most(seed) + _most(donor)) / 2.0),
        "leaf": ctx.rng.choice((_leaf(seed), _leaf(donor))),
        "hardy": "%d" % round((hands.num(seed, "hardy", -20, -40, 5) + hands.num(donor, "hardy", -20, -40, 5)) / 2.0),
        "colour": hands.mix(hands.line(seed, "colour", "pink"), hands.line(donor, "colour", "pink"), 0.5),
        "chicks": "%d" % round((hands.num(seed, "chicks", 3, 0, 6) + hands.num(donor, "chicks", 3, 0, 6)) / 2.0),
        "from": "cross of %s × %s" % (ctx.where, getattr(grain, "where", "") or "another whorl"),
    }
    return hands.write_keys(child)


# ---- at the doors

def describe(body, seed, ctx) -> str:
    r = read(body)
    living, dry = len(r.living()), len(r.leaves) - len(r.living())
    text = "%d lea%s" % (living, "f" if living == 1 else "ves") + (", %d dry" % dry if dry else "")
    if hands.is_dead(body):
        return "dead; it held " + text
    if r.stalk >= RISE:
        text += ", in flower"
    elif r.stalk:
        text += ", its stem rising"
    if r.offsets:
        text += ", %d offset%s thrown" % (r.offsets, "" if r.offsets == 1 else "s")
    return text


def size(body, seed) -> float:
    return len(read(body).leaves) / 3.0


def draw(body, seed, ctx, pen) -> None:
    r = read(body)
    dead = hands.is_dead(body)
    was = set(leaf[0] for leaf in read(getattr(ctx, "left", None)).leaves)
    trait = _leaf(seed)
    pen.unit_name = "centimetre, centimetres"
    pen.align = "center"
    count = len(r.leaves)

    def at(radius, degrees):
        a = math.radians(degrees)
        return radius * math.cos(a), radius * math.sin(a)

    for index, (number, angle, is_dry) in enumerate(r.leaves):      # the oldest first: it lies at the rim
        rank = count - 1 - index                                    # 0 for the newest
        tip = 0.8 + 0.62 * math.sqrt(rank + 1)
        length = min(1.2, tip * 0.8)
        base = tip - length
        shoulder = base + 0.4 * length
        half = math.degrees(math.atan2(0.24, shoulder))
        if dead:
            ink = "dead"
        elif getattr(ctx, "left", None) is None or number not in was:
            ink = "fresh"                                           # laid since the last visit (a new plant is all new)
        else:
            ink = "wood"
        blade = [at(base, angle), at(shoulder, angle - half), at(tip, angle), at(shoulder, angle + half)]
        if is_dry:                                                  # brittle: a broken line
            for k in range(4):
                (x1, y1), (x2, y2) = blade[k], blade[(k + 1) % 4]
                for part in (0.0, 0.55):
                    pen.line(x1 + (x2 - x1) * part, y1 + (y2 - y1) * part,
                             x1 + (x2 - x1) * (part + 0.3), y1 + (y2 - y1) * (part + 0.3), 2.5, ink)
            continue
        pen.polyline(blade, 2.5, ink, closed=True)
        if trait == "waxy":                                         # a doubled outline
            cx, cy = at(base + 0.5 * length, angle)
            pen.polyline([(cx + (x - cx) * 0.55, cy + (y - cy) * 0.55) for x, y in blade], 2.0, ink, closed=True)
        elif trait == "downy":                                      # stipple
            for share in (0.4, 0.7):
                x, y = at(base + share * length, angle)
                pen.dot(x, y, 1.6, ink)
    if RISE <= r.stalk and not dead:
        many = min(12, 6 + len(r.living()) // 6)
        for k in range(many):
            x, y = at(0.42, 360.0 * k / many)
            pen.dot(x, y, 4, hands.line(seed, "colour", "pink"))
    elif r.stalk:
        pen.arc(0, 0, 0.35, 0, 360, 2.5, "dead" if dead else "wood")
    pen.dot(0, 0, 3.5, "dead" if dead else "wood")
    pen.note(describe(body, seed, ctx))

"""
Rime: hoar-frost grown as a plant. The one kind in the garden that loves
the winter: it is sown as a damp star on the ground and does nothing at all
until the first freezing night wakes it.

A seed says:

    kind: rime
    bite: 0          the night that wakes it: it grows when the night falls below this, °C (-8..1)
    thaw: 4          the day that melts it: a day above this takes lengths back, °C (1..10)
    reach: 12        the most lengths one spear will reach (3..24)
    colour: white    the ink of its ice blooms
    variety: Fer de Lune   (if a visitor named it) carried on by its own seed

The body is a winter's work, one line to a spear:

    winter 2026
    spear n: 2 1 0 *
    spear nne: 1 1
    pool: 1.5
    furred: yes

A spear grows out from the heart along its bearing (w, wnw, nw, nnw, n,
nne, ne, ene, e: a fan over the upper half of the sky). Each number is one
length of it, grown on one freezing night, and says how deep its feathers
are (0 bare ice, up to 3): a frost over wet ground feathers richly, a dry
frost grows bare. A * at the end is an ice bloom at the tip, opened on a
night of hard frost. `pool:` is the melt at its foot, in drops: a thaw fills
it, and the next frost spends it to grow again. `furred: yes` is lying snow:
a furred rime does not melt, and the first thaw takes the fur before it
takes anything else. A body that reads `waiting for the first frost` is
alive and asleep; `quiet since:` says how long. Four hundred quiet days
with no frost at all, and it dies — so under the glass, where no night
falls below two degrees, a rime never wakes and does not last.

On a freezing night every spear adds a length; a hard frost opens a new
bearing; the hardest nights open blooms. On a mild day the blooms drop; on
a day above `thaw:` the spears melt back from the tips into the pool; a
gale snaps the longest tip off outright, for the whole plant is brittle. It
melts away to a waiting star in spring and wakes again, the same plant on
the same stone, the next November. On its deepest nights, if it is grown,
it casts seed, true to the parent.

Cut a spear line and the spear is gone; shorten its numbers and it is
pruned; an empty body comes up again from the seed. What creatures meet in
it: its blooms, and its feathers, which a warm tongue can lick away.

On the plate: the spears are broken strokes (brittle, as the garden draws
what is brittle), feathers at each joint by their depth, growth since the
last visit in the fresh green; snow-fur is a stipple of dots; blooms are
dots of the seed's colour at the tips; the pool a blue arc under the heart;
a dead rime grey.
"""

import re

import hands

KIND = "rime"
KEPT = ("kind", "bite", "thaw", "reach", "colour", "variety")   # what a rime's own seed carries on
BEARINGS = ("n", "nne", "nnw", "ne", "nw", "ene", "wnw", "e", "w")   # the order new spears take
DEGREES = {"w": 180.0, "wnw": 157.5, "nw": 135.0, "nnw": 112.5, "n": 90.0,
           "nne": 67.5, "ne": 45.0, "ene": 22.5, "e": 0.0}
_SPEAR = re.compile(r"^\s*spear\s+(w|wnw|nw|nnw|n|nne|ne|ene|e)\s*:\s*([0-9 ]*?)\s*(\*?)\s*$")
_QUIET = re.compile(r"^\s*quiet since\s*:\s*(\d{4})-(\d{2})-(\d{2})\s*$")


def read(body):
    """A body as (waiting, spears, pool, furred, quiet_since). A spear is [bearing, [feather depths], bloom].
    Reads what it can; never raises."""
    waiting, spears, pool, furred, quiet = False, [], 0.0, False, None
    for line in str(body or "").splitlines():
        bare = line.strip().lower()
        if bare.startswith("waiting"):
            waiting = True
        found = _SPEAR.match(line)
        if found and len(spears) < 9:
            joints = [max(0, min(3, int(n))) for n in found.group(2).split()][:24]
            spears.append([found.group(1), joints, bool(found.group(3))])
        if bare.startswith("pool"):
            pool = hands.num({"pool": line.split(":", 1)[-1]}, "pool", 0.0, 0.0, 8.0)
        if bare.startswith("furred") and "yes" in bare:
            furred = True
        found = _QUIET.match(line)
        if found:
            try:
                import datetime
                quiet = datetime.date(int(found.group(1)), int(found.group(2)), int(found.group(3)))
            except ValueError:
                quiet = None
    spears = [s for s in spears if s[1]]
    return waiting and not spears, spears, pool, furred, quiet


def write(date, spears, pool, furred, quiet=None) -> str:
    if not spears:
        lines = ["waiting for the first frost"]
        if quiet is not None:
            lines.append("quiet since: %s" % quiet.isoformat())
    else:
        lines = ["winter %d" % (date.year if date.month >= 7 else date.year - 1)]
        lines += ["spear %s: %s%s" % (b, " ".join(str(f) for f in joints), " *" if bloom else "")
                  for b, joints, bloom in spears]
    if pool >= 0.25:
        lines.append("pool: %.2g" % pool)
    if furred and spears:
        lines.append("furred: yes")
    return "\n".join(lines) + "\n"


def sprout(seed, ctx) -> str:
    return write(ctx.date, [], 0.0, False, quiet=ctx.date)


def day(body, seed, ctx):
    if hands.is_dead(body):
        return body, None
    waiting, spears, pool, furred, quiet = read(body)
    if not waiting and not spears:                          # unreadable or cut to nothing: sleep again
        return write(ctx.date, [], pool, False, quiet=ctx.date), "melted back to a waiting star"
    bite = hands.num(seed, "bite", 0, -8, 1)
    thaw = hands.num(seed, "thaw", 4, 1, 10)
    reach = int(hands.num(seed, "reach", 12, 3, 24))
    sky, rng, event = ctx.sky, ctx.rng, None
    frost = sky.tmin < bite
    depth = bite - sky.tmin

    if waiting:
        if not frost:
            if quiet is None:
                return write(ctx.date, [], pool, False, quiet=ctx.date), None
            if (ctx.date - quiet).days > 400:
                return "† %s, four hundred days without frost\n" % ctx.date.isoformat(), "died waiting for a frost that never came"
            return body, None
        spears = [["n", [], False]]                         # woken: it grows below, like any frost night
        event = "woke to the first frost"

    if frost:
        feather = 2 if sky.wet >= 0.6 else (1 if sky.wet >= 0.25 else 0)
        if depth >= 4:
            feather = min(3, feather + 1)
        for spear in spears:
            if len(spear[1]) < reach:
                spear[1].append(feather)
        refrozen = 0
        while pool >= 1.0 and refrozen < 2:                 # the pool refreezes onto the shortest spears, a little a night
            short = min((s for s in spears if len(s[1]) < reach), key=lambda s: len(s[1]), default=None)
            if short is None:
                break
            short[1].append(1)
            pool -= 1.0
            refrozen += 1
        if depth >= 3 and len(spears) < 9 and rng.random() < 0.6:
            taken = {s[0] for s in spears}
            for bearing in BEARINGS:
                if bearing not in taken:
                    spears.append([bearing, [feather], False])
                    event = event or ("grew a new spear to the %s" % bearing)
                    break
        if depth >= 6:
            had = any(s[2] for s in spears)
            for spear in spears:
                if len(spear[1]) >= 3 and not spear[2] and rng.random() < 0.5:
                    spear[2] = True
            if not had and any(s[2] for s in spears):
                event = "came into flower"
    else:
        if sky.tmax > 2 and any(s[2] for s in spears):
            for spear in spears:
                spear[2] = False
        if sky.snow:
            furred = True
        elif sky.tmax > thaw:
            if furred:
                furred = False                              # the fur goes before the ice does
            else:
                take = 1 + int((sky.tmax - thaw) / 3)
                took = 0
                while take > 0 and any(s[1] for s in spears):
                    tall = max(spears, key=lambda s: len(s[1]))
                    pool = min(8.0, pool + 0.5 + 0.25 * tall[1].pop())
                    tall[2] = False
                    take -= 1
                    took += 1
                spears = [s for s in spears if s[1]]
                if not spears:
                    return write(ctx.date, [], pool, False, quiet=ctx.date), "melted away"
                if took >= 6:
                    event = "the thaw took %d lengths" % took
        if sky.tmax >= 12:
            pool = max(0.0, pool - 0.5)                     # a warm day dries the pool

    if sky.wind >= 7 and spears:                            # a gale: brittle, the longest tip snaps off
        furred = False
        tall = max(spears, key=lambda s: len(s[1]))
        if tall[1]:
            tall[1].pop()
            tall[2] = False
        spears = [s for s in spears if s[1]]
        if not spears:
            return write(ctx.date, [], pool, False, quiet=ctx.date), "snapped away by the gale"

    return write(ctx.date, spears, pool, furred), event


# ---- what creatures meet

def flowers(body, seed, ctx) -> int:
    """How many ice blooms are open: one at each starred tip."""
    if hands.is_dead(body):
        return 0
    waiting, spears, pool, furred, quiet = read(body)
    return sum(1 for s in spears if s[2])


def bitten(body, seed, ctx, share, by):
    """A bite of `share` of what is soft: the feathers, licked from the outer joints in. The ice itself is no food."""
    if hands.is_dead(body):
        return body, None
    waiting, spears, pool, furred, quiet = read(body)
    if waiting or not spears:
        return body, None
    share = hands.num({"share": share}, "share", 0.0, 0.0, 1.0)
    soft = sum(sum(s[1]) for s in spears)
    want = share * soft
    take = int(want) + (1 if ctx.rng.random() < want - int(want) else 0)
    by = " ".join(str(by or "something").split())[:40] or "something"
    taken = 0
    for spear in spears:
        for i in range(len(spear[1]) - 1, -1, -1):
            while take > 0 and spear[1][i] > 0:
                spear[1][i] -= 1
                take -= 1
                taken += 1
    if taken == 0:
        return body, None
    return write(ctx.date, spears, pool, False), ("%s licked away its feathers" % by if taken >= 6 else None)


# ---- seed

def cast(body, seed, ctx):
    """Seed dropped today: only on a night of hard frost, from a rime grown to at least ten lengths."""
    if hands.is_dead(body):
        return []
    waiting, spears, pool, furred, quiet = read(body)
    bite = hands.num(seed, "bite", 0, -8, 1)
    if waiting or sum(len(s[1]) for s in spears) < 10 or bite - ctx.sky.tmin < 5:
        return []
    if ctx.rng.random() < 0.25:
        return [hands.write_keys({key: value for key, value in seed.items() if key in KEPT})]
    return []


def describe(body, seed, ctx) -> str:
    waiting, spears, pool, furred, quiet = read(body)
    joints = sum(len(s[1]) for s in spears)
    if hands.is_dead(body):
        return "dead; a star that never woke" if not spears else "dead; it stood %d lengths" % joints
    if waiting:
        return "a damp star, waiting for frost"
    text = "%d spear%s, %d length%s" % (len(spears), "" if len(spears) == 1 else "s",
                                        joints, "" if joints == 1 else "s")
    blooms = sum(1 for s in spears if s[2])
    if blooms:
        text += ", %d ice bloom%s" % (blooms, "" if blooms == 1 else "s")
    if furred:
        text += ", furred with snow"
    return text


def size(body, seed) -> float:
    waiting, spears, pool, furred, quiet = read(body)
    return sum(len(s[1]) for s in spears) or 0.3


def draw(body, seed, ctx, pen) -> None:
    import math
    waiting, spears, pool, furred, quiet = read(body)
    dead = hands.is_dead(body)
    wood = "dead" if dead else "wood"
    was = {s[0]: len(s[1]) for s in read(ctx.left)[1]}      # joints each bearing had at the last visit
    pen.unit_name = "length, lengths"
    pen.ground(0)
    pen.dot(0, 0.06, 5, wood)                               # the heart
    if pool >= 0.5 and not dead:
        pen.arc(0, 0, 0.3 + 0.1 * min(pool, 6.0), 180, 360, 3, "blue")
    for bearing, joints, bloom in spears:
        angle = math.radians(DEGREES.get(bearing, 90.0))
        dx, dy = math.cos(angle), math.sin(angle)
        old = len(joints) if dead else was.get(bearing, 0)
        side = 1.0
        for i, feather in enumerate(joints):
            ink = wood if i < old else "fresh"
            pen.line(dx * (i + 0.12), dy * (i + 0.12), dx * (i + 0.88), dy * (i + 0.88), 4.5, ink)
            if feather > 0:                                 # a feather pair at the joint
                mx, my = dx * (i + 0.5), dy * (i + 0.5)
                reach_f = 0.18 + 0.14 * feather
                for turn in (2.2, -2.2):                    # swept back along the spear, like fletching
                    fx = math.cos(angle + turn) * reach_f
                    fy = math.sin(angle + turn) * reach_f
                    pen.line(mx, my, mx + fx, my + fy, 3, ink)
            if furred and not dead:                         # snow, a stipple along the windward side
                pen.dot(dx * (i + 0.5) - dy * 0.18 * side, dy * (i + 0.5) + dx * 0.18 * side, 3, "white")
                side = -side
        if bloom:
            tip = len(joints)
            pen.dot(dx * tip, dy * tip, 7, "dead" if dead else hands.line(seed, "colour", "white"))
    pen.note(describe(body, seed, ctx))

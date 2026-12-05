"""
Spur: a fruit tree. An apple, a pear, a plum, a cherry, a medlar or a quince,
grown for what it bears.

A spur is the short knobbed shoot an apple or a pear fruits on, year after
year: the tree's working wood. This kind is grown for the fruit, and the fruit
is three things a bough's is not. It takes two trees to make it. It takes
years. And it keeps the summer it ripened in.


A SEED SAYS

    kind: spur
    fruit: apple          apple, pear, plum, cherry, medlar or quince. Only trees of
                          the same fruit set one another
    variety: Reinette     the tree's name. Two trees of one variety are one tree
                          grafted twice, and set each other no more than themselves
    rootstock: semi       what it was grafted on: dwarfing, semi or vigorous; or own,
                          a tree from a pip. It decides how soon it bears and how big
                          it grows (below)
    blossom: mid          when it blossoms: very early, early, mid, late or very late.
                          A tree is set only by one in blossom at the same time
    self: no              no: its own pollen sets nothing. partly: a little. yes: it
                          sets fruit alone
    pollen: none          (optional) its pollen sets no other tree, though it can be
                          set by theirs (as a triploid pear or apple)
    colour: #f5dde2       the blossom
    skin: #c9a33b         the ripe fruit
    cheek: #b8452f        (optional) the flush that cold nights bring up on its sunny side
    russet: yes           (optional) a rough brown skin, whatever the weather
    ripens: october       the month its fruit ripens; or after frost (a medlar)
    size: 7               how wide a fruit grows in a good year, cm
    keeps: 4              how many months a fruit keeps once it is picked
    taste: nutty, sharp   what the variety tastes of, in a few words
    hardy: -28            the coldest night it bears, °C
    nursery: 2            (optional) how many summers the nursery grew it before it came:
                          0 is a maiden whip. Left out, a tree comes as a nursery sells
                          it, old enough to blossom in its first spring here (below)

Lines left out take the fruit's own defaults; any line may be garbled.

    rootstock    first blossom        trunk      limbs     a limb from the trunk, up to
    dwarfing     its 2nd spring       1 metre    7         5 lengths
    semi         its 3rd spring       1.5 m      10        8 lengths
    vigorous     its 4th spring       2 m        13        11 lengths
    own (a pip)  its 8th spring       2 m        13        11 lengths

A limb from a limb grows to three fifths of that.

A length is half a metre. The springs in that table are the tree's own,
counted from the first spring it grew, at the nursery or here. A tree sown
from a packet comes up as a nursery tree: as many summers old as its root
needs to bear (two on a dwarfing root, three on a semi-vigorous, four on a
vigorous), its head trained, its first limbs out and spurs on its two-year
wood, so that it blossoms in its first spring in the garden. Its body says
`from the nursery:` and how old it was. `nursery: 0` in the seed brings a
maiden instead, a grafted whip with no limbs yet, for a hand that wants to
train it from the start and wait. A hand that deletes the body's nursery
line makes the tree that much younger in its own count. One sown as a pip (`rootstock: own`) lies in
the ground until the winter's cold has been in it, and in spring it comes up,
or rots.


THE BODY

    # a spur's body · = wood · - this year's wood · o a spur · * in blossom · , a fruitlet · @ a ripe fruit · > a growing tip · | a cut, healed
    an apple tree, 'Court-Pendu Plat', on a semi-vigorous root · ripe
    warmth 2031: 1884 · awake
    blossom 2031: 04-27 · over
    crop 2031: set 9 · 1 dropped in june · on the tree 170 days · sun 1474 h · rain 286 mm · 11 cold nights · ripe 4 from 10-10
    last crop: 2030, 5 fruit on 21 spurs
    pollen 2031: orchard/reinette · apple · skin #d9a441 · blossom #f6dbe1 · mid · size 7 · ripens 10 · keeps 2 · hardy -28 · cheek #c0452d
    trunk: 3
    1 west from trunk 3: =oo,o@o=>
      ,4 set 05-01 by orchard/reinette
      @6 ripe 10-18: 6 cm, sweet, a red cheek, tasting of a fruitiness that sweetens by Christmas · keeps till march · set 04-30 by orchard/reinette
    2 east from trunk 2: =o=oo=->
    3 west from 1 at 4: =o-->
    in the grass:
      2031-10-13 from 2: 6 cm, sweet, a red cheek, tasting of a fruitiness that sweetens by Christmas, pecked by a blackbird · keeps till march

The trunk is a number of lengths, with `>` while its leader still grows. Each
limb is a line: its number, the side it leans (west to the left of the plate,
east to the right), where it comes from (the trunk at a height, or another
limb at a length), and then one mark for each length of it, from its foot to
its tip. A spur stands on a length of its own; under each limb, one line for
each fruit on it, at the length its spur stands at. The lines above the trunk
are the tree's year: the warmth it has had since February, when it blossomed,
what this year's crop has lived through, how the last one went, and whose
pollen it has taken. `in the grass:` is the fallen fruit lying under it,
newest last. A `brushed:` line is a hand's (below). A line beginning `#` is a
remark, and a remark of yours is kept.

A FRUIT'S LINE IS THE FRUIT. When a fruit ripens its line is written out
whole: the day it ripened, how big it grew, what the summer made of it, what
the variety tastes of, how long it will keep, and when it set, and by whose
pollen. Sun and warmth make a crop sweet, a dull summer sharp; rain makes it
big, a dry one small; cold nights from mid-August bring up the cheek; rain on
the blossom russets the skin. So no two years' fruit are alike, and one picked
in a sunny year reads differently from one picked in a wet one.


HANDS

    To pick a fruit, take its line out of the body. Where you put it is
    yours: the gate, for the keeper; the book; the heap; or nowhere, and it
    is eaten. The mark on the limb goes back to a plain spur by itself.
    To pick up a windfall, take its line out of the grass.
    To thin a crop, take out fruitlets (`,`) in June: the rest grow bigger,
    and next year's blossom does not rest.
    To do the bees' work, while the tree is in blossom write a line
    `brushed: <tree>` in its body, naming a tree of the same fruit in the
    same bed (`brushed: reinette`, or `brushed: orchard/reinette`). The
    next day the brush is used: if that tree is in blossom, or blossomed
    earlier this spring (its pollen gathered then and kept dry, as gardeners
    keep it for a tree that flowers later), and its pollen can set this one,
    about half the flowers open here take it. If not, the rings say why. The
    line goes either way.
    To prune, shorten a limb's marks from the tip, or delete a limb's line
    (what grows from it goes too). A cut limb grows no longer, and next
    spring answers with a new shoot just below the cut, which the tree then
    marks `|`.
    To graft, copy the tree's seed into a new plant folder: the same variety
    comes up, on the rootstock its seed names. Change the rootstock line in
    the copy and it is grafted onto another.

A pip is never its parent. Every seed a spur casts is a pip or a stone from a
fallen fruit, and every one is a new tree: a cross of its mother and of the
tree whose pollen set the fruit (or of the mother with herself), smaller in
the fruit and sharper as wildings mostly are, now and then good, never named.
It bears in its eighth spring, for whoever is here then to taste, and to name
if they like it (`variety:`). That is how every named variety began.


A LIFE

From February the tree counts the warmth. When it has had enough it wakes:
it puts out new limbs (two at first, then one a spring) and answers last
year's cuts; through spring and early summer its tips lengthen, faster in
rich ground, in light and with water, slower as a limb nears its reach. In
August, fruit buds form: wood two summers old turns to spur. In its bearing
years the spurs blossom, when the warmth reaches what its `blossom:` line
asks. A flower lasts about eleven days. Bees that fly between it and another
tree of the same fruit in blossom on a warm, dry, still day carry pollen: a
bee come over from the other tree works this one a while, and the pollen it
brings may set a few flowers, each a fruitlet the next day. A self-fertile
tree sets some of its own flowers on any mild dry day, bees or none. A tree
that is not self-fertile, with no partner in blossom while it is, drops all
its blossom unset, and the almanac says so. The garden's bumblebees are few
in April, and some springs there are none at all; then a hand with a brush
is the only carrier there is. A frost below -2° takes open blossom; heavy
rain on it more than once marks the fruit's skin.

At the end of June the tree lets fall what it cannot carry: the June drop.
Then the crop swells, and keeps count of the sun, the rain and the cold
nights it lives through. It ripens in its month (a week early after a sunny
summer, a week late after a dull one) and falls over the next weeks: sooner
in a wind, most of it at once in a gale, and a gale shakes down some unripe
fruit as well. Birds peck the ripe fruit now and then, and a pecked fruit
falls sooner; cherries they strip outright. A medlar's fruit hangs hard until
a frost, then blets, soft and brown, on the tree. A heavy crop tires the
spurs, and the next spring many of them rest: an untended tree bears every
other year.

Windfalls lie in the grass and rot: within a fortnight unripe, in a few weeks
or two months ripe, the keepers slowest. While they lie, mouths come to them:
slugs get into them; and on its days at the wall, a pony (in a garden that
has one) eats the windfalls of a tree within its reach, and pulls a ripe fruit
or two off its low limbs. It leaves the bark alone. On a young tree it takes the tips of
the low shoots, which it answers the next spring. From a windfall, through
the autumn and winter, a pip now and then falls into the ground.

A night colder than `hardy` kills the young wood's tips; one eight degrees
colder kills the tree.


ON THE PLATE

    the trunk and limbs     a stroke for each length, in the planter's ink,
                            thick at the foot and thinner to the tip, and
                            heavier the more it carries; a limb arches out as
                            it goes, and bends lower under its crop; what grew
                            since the last visit in the fresh green
    a short stub and knob   a spur
    five petals round a     a flower open, one to a spur
      gold eye
    a pale ring             a fruitlet, swelling
    a dot in the skin's     a ripe fruit, as wide as it grew. A dot of the
      colour                cheek's colour in its middle is its flush; a ring
                            round it, its russet. A pear or a quince has a
                            neck above it; a medlar its open eye
    a bud at a tip          a growing tip
    two slanting strokes    a cut
    dots along the ground   windfalls: hollow if they fell unripe, browning
                            as they rot
    a dot in the earth      a pip, not yet up

The bar measures metres.


Written by the builder of spur, 23 October 2026, for the orchard, after a
quince was planted there and nothing was ready for it to stand among.
Nursery trees and the drawing of tapered, arching wood added on 4 December
2026, at the keeper's asking, by Claude Opus 5.5: the first trees took up to
seven years to fruit, and were drawn as sticks.
"""

import datetime
import math
import re

import hands

KIND = "spur"
LENGTH = 0.5            # metres in a length of wood, as the plate measures it
BLOOM = 11              # days a flower stays open
NORM_SUN = 8.2          # hours of useful light a day, in an ordinary summer of this garden's sky (measured over 2027-2038)
NORM_RAIN = 1.8         # mm a day, likewise (the median summer; the mean is wetter, for one drowned year in twelve)
LIMB_MOST = 16          # limbs a body is read for
LIMB_LONGEST = 30       # lengths a limb is read for
GRASS_MOST = 40         # windfalls lying at once
POLLEN_MOST = 3         # givers of pollen a tree keeps in a year
REMARKS_MOST = 12       # remarks of a hand's that are kept

FROST = 0               # `ripens:` after frost

#          skin       blossom    blossom      ripens  cm  falls  birds  keeps self      stone  takes
FRUITS = {
    "apple":  ("#b9b648", "#f5dde2", "mid",       9,   7.0, 0.035, 0.004, 2, "no",     False, 90),
    "pear":   ("#c4b75a", "white",   "early",     9,   7.0, 0.05,  0.004, 1, "no",     False, 90),
    "plum":   ("#6e3b6b", "white",   "early",     8,   4.0, 0.08,  0.01,  0, "partly", True,  70),
    "cherry": ("#8c1c26", "white",   "very early", 7,  2.0, 0.05,  0.10,  0, "no",     True,  45),
    "medlar": ("#8a5a2e", "white",   "very late", FROST, 4.0, 0.02, 0.002, 1, "yes",  False, 90),
    "quince": ("#dcb13c", "#f2cdd6", "very late", 10,  9.0, 0.025, 0.0,   3, "yes",    False, 90),
}
PLURAL = {"apple": "apples", "pear": "pears", "plum": "plums", "cherry": "cherries",
          "medlar": "medlars", "quince": "quinces"}
STRIPPED = ("cherry",)  # fruit the birds take outright, rather than peck

#             bears in its nth spring · trunk lengths · limbs · a limb's reach · vigour
ROOTS = {
    "dwarfing": (2, 2, 7, 5, 0.8),
    "semi":     (3, 3, 10, 8, 1.0),
    "vigorous": (4, 4, 13, 11, 1.2),
    "own":      (8, 4, 13, 11, 1.2),
}
ROOT_NAMES = {"dwarfing": "dwarfing", "semi": "semi-vigorous", "vigorous": "vigorous", "own": "own"}
GROUPS = (("very early", 120), ("early", 165), ("very late", 320), ("late", 265), ("mid", 215))   # warmth since February
MONTHS = {
    "jan": 1, "janv": 1, "feb": 2, "fev": 2, "fév": 2, "mar": 3, "apr": 4, "avr": 4, "may": 5, "mai": 5,
    "jun": 6, "juin": 6, "jul": 7, "juil": 7, "aug": 8, "aou": 8, "aoû": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12, "déc": 12,
}
MONTH_NAMES = ("january", "february", "march", "april", "may", "june", "july", "august", "september",
               "october", "november", "december")
WILD_TASTES = ("crab", "crab", "sourness", "sourness", "bitterness", "tannin", "little at all",
               "sharpness and spice", "honey", "nuts", "wine", "aniseed")     # a wilding is mostly a crab

KEY = ("# a spur's body · = wood · - this year's wood · o a spur · * in blossom · , a fruitlet · "
       "@ a ripe fruit · > a growing tip · | a cut, healed")

_TRUNK = re.compile(r"^\s*trunk\s*:\s*(\d{1,3})\s*(>)?", re.I)
_LIMB = re.compile(r"^\s*(\d{1,3})\s+(west|east|w|e)\s+from\s+(?:trunk\s+(\d{1,3})|(\d{1,3})\s+at\s+(\d{1,3}))\s*:(.*)$", re.I)
_FRUIT = re.compile(r"^\s*([,@])\s*(\d{1,3})\b(.*)$")
_SET = re.compile(r"\bset\s+(\d{2})-(\d{2})(?:\s+by\s+(\S{1,80}))?")
_RIPE = re.compile(r"^\s*(ripe|bletted)\s+(\d{2})-(\d{2})\s*:\s*(.*)$")
_WINDFALL = re.compile(r"^\s*(\d{4})-(\d{2})-(\d{2})\s+from\s+([^:]{1,40}?)\s*:\s*(.*)$")
_WARMTH = re.compile(r"^\s*warmth\s+(\d{4})\s*:\s*(\d{1,5})(.*)$", re.I)
_BLOSSOM = re.compile(r"^\s*blossom\s+(\d{4})\s*:\s*(\d{2})-(\d{2})(.*)$", re.I)
_CROP = re.compile(r"^\s*crop\s+(\d{4})\s*:(.*)$", re.I)
_LAST = re.compile(r"^\s*last crop\s*:\s*(\d{4})\D+?(\d{1,4})\s+fruit(?:\D+?(\d{1,4})\s+spurs?)?", re.I)
_POLLEN = re.compile(r"^\s*pollen\s+(\d{4})\s*:\s*(\S{1,80})(.*)$", re.I)
_BRUSHED = re.compile(r"^\s*brushed\s*(?:with|from|by)?\s*:\s*(\S.{0,80}?)\s*$", re.I)
_PIP = re.compile(r"^\s*an? (pip|stone) of an? ([a-z]+)\b.*?since (\d{4})-(\d{2})-(\d{2})", re.I)
_CHILL = re.compile(r"^\s*chill\s*:\s*(\d{1,4})", re.I)
_NURSERY = re.compile(r"^\s*from the nursery\s*:\s*(\d{1,2})", re.I)


# ------------------------------------------------------------------ the seed

class Temper:
    """What a seed says, read once, every line with a default and a bound."""

    def __init__(self, seed):
        seed = seed if isinstance(seed, dict) else {}
        fruit = hands.word(seed, "fruit", "apple", tuple(FRUITS))
        self.fruit = fruit if fruit in FRUITS else "apple"
        skin, colour, group, ripens, size, falls, birds, keeps, self_, stone, takes = FRUITS[self.fruit]
        self.stone, self.falls, self.birds, self.takes = stone, falls, birds, takes
        self.variety = " ".join(hands.line(seed, "variety", "").split())[:60]
        self.root = _root(hands.line(seed, "rootstock", ""))
        self.bears, self.head, self.limbs, self.reach, self.vigour = ROOTS[self.root]
        # how many summers the nursery grew it before it came: by default enough that it has spurs and blossoms in
        # its first spring here, as a tree bought from a nursery does. A pip has none; `nursery: 0` is a maiden whip.
        self.nursery = 0 if self.root == "own" else int(hands.num(seed, "nursery", self.bears, 0, 6))
        self.group, self.warmth = _group(hands.line(seed, "blossom", ""), group)
        said = hands.line(seed, "self", "").lower()
        self.self = ("partly" if re.search(r"\b(partly|partial|partially|partiellement|some)\b", said)
                     else "no" if re.search(r"\b(no|non|not|none|sterile|false)\b", said)
                     else "yes" if re.search(r"\b(yes|oui|fertile|true)\b", said) else self_)
        self.gives = not re.search(r"\b(none|no|non|sterile|poor)\b", hands.line(seed, "pollen", "").lower())
        self.colour = _ink(hands.line(seed, "colour", "")) or _ink(hands.line(seed, "color", "")) or colour
        self.skin = _ink(hands.line(seed, "skin", "")) or skin
        self.cheek = _ink(hands.line(seed, "cheek", ""))
        self.russet = bool(re.search(r"\b(yes|oui|true)\b", hands.line(seed, "russet", "").lower()))
        self.ripens = _ripens(hands.line(seed, "ripens", ""), ripens)
        self.size = hands.num(seed, "size", size, 1.0, 14.0)
        self.keeps = int(hands.num(seed, "keeps", keeps, 0, 9))
        taste = re.sub(r"[^\w ,'’-]", "", hands.line(seed, "taste", ""), flags=re.U)
        self.taste = " ".join(taste.split())[:48].strip(" ,")
        self.hardy = hands.num(seed, "hardy", -28, -45, 0)

    def identity(self, where):
        """Who it is, to the pollen: its variety, or (a tree no one named) itself."""
        return ("v:" + self.variety.lower()) if self.variety else ("w:" + str(where or ""))


def _root(said) -> str:
    said = str(said or "").lower()
    if "own" in said or "pip" in said or "seedling" in said or "franc" in said:
        return "own"
    if "semi" in said:
        return "semi"
    if "dwarf" in said or "nain" in said:
        return "dwarfing"
    if "vigor" in said or "vigour" in said or "standard" in said:
        return "vigorous"
    return "semi"


def _group(said, default):
    said = " ".join(str(said or "").lower().split())
    for name, warmth in GROUPS:
        if name in said:
            return name, warmth
    return default, dict(GROUPS)[default]


def _ripens(said, default):
    said = str(said or "").lower()
    if "frost" in said or "gel" in said or "blet" in said:
        return FROST
    for word in re.findall(r"[a-zéû]+", said):
        for name, month in MONTHS.items():
            if word.startswith(name):
                return max(6, min(11, month))
    number = hands.num({"n": said}, "n", 0)
    if 6 <= number <= 11:
        return int(number)
    return default


def _ink(said) -> str:
    """The first word of a colour line, if a plate can draw it; else ''."""
    word = (str(said or "").strip().lower().split() or [""])[0][:16]
    if not re.fullmatch(r"#[0-9a-f]{6}|[a-z][a-z-]*", word):
        return ""
    return word if hands.mix(word, word, 0.0) != "#1a1a1a" or word == "black" else ""


# ------------------------------------------------------------------ the body

class Tree:
    """A body, read. Reads what it can and never raises."""

    def __init__(self):
        self.pip = None             # (pip or stone, fruit, the day it fell) for a pip in the ground
        self.chill = 0
        self.trunk, self.leader = 0, False
        self.nursery = 0            # summers it grew at the nursery before it was planted here
        self.limbs = []             # dicts: id side on at wood tip fruit
        self.warmth = [0, 0, False]  # year, degree-days since 1 February, awake
        self.blossom = None         # [year, month, day, wet days, over]
        self.crop = None            # dict
        self.last = None            # (year, fruit, spurs)
        self.pollen = []            # [(year, where, traits)]
        self.grass = []             # [(date, from, said)]
        self.brushed = []           # trees a hand brought pollen from, not yet used
        self.remarks = []

    def limb(self, number):
        for limb in self.limbs:
            if limb["id"] == number:
                return limb
        return None

    def fruits(self):
        for limb in self.limbs:
            for pos in sorted(limb["fruit"]):
                yield limb, pos, limb["fruit"][pos]

    def spurs(self) -> int:
        return sum(1 for limb in self.limbs for mark in limb["wood"] if mark in "o*")

    def open(self):
        return [(limb, i + 1) for limb in self.limbs for i, mark in enumerate(limb["wood"]) if mark == "*"]

    def lengths(self) -> int:
        return self.trunk + sum(len(limb["wood"]) for limb in self.limbs)


def read(body) -> Tree:
    tree, limb, grass = Tree(), None, False
    for said in str(body or "").splitlines()[:600]:
        if len(said) > 400:
            continue
        stripped = said.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            if not stripped.startswith("# a spur's") and len(tree.remarks) < REMARKS_MOST:
                tree.remarks.append(stripped[:200])
            continue
        if stripped.startswith("†"):
            continue
        found = _PIP.match(said)
        if found:
            try:
                tree.pip = (found.group(1).lower(), found.group(2).lower(),
                            datetime.date(int(found.group(3)), int(found.group(4)), int(found.group(5))))
            except ValueError:
                tree.pip = (found.group(1).lower(), found.group(2).lower(), None)
            continue
        found = _CHILL.match(said)
        if found:
            tree.chill = min(999, int(found.group(1)))
            continue
        found = _NURSERY.match(said)
        if found:
            tree.nursery = min(6, int(found.group(1)))
            continue
        found = _BRUSHED.match(said)
        if found:
            if len(tree.brushed) < 3:
                tree.brushed.append(found.group(1).strip(" ·,.")[:80])
            continue
        if re.match(r"^\s*in the grass\s*:?\s*$", said, re.I):
            grass, limb = True, None
            continue
        found = _WINDFALL.match(said)
        if found:
            try:
                when = datetime.date(int(found.group(1)), int(found.group(2)), int(found.group(3)))
                tree.grass.append((when, " ".join(found.group(4).split())[:40], " ".join(found.group(5).split())[:200]))
            except ValueError:
                pass
            continue
        found = _TRUNK.match(said)
        if found:
            tree.trunk, tree.leader = max(0, min(12, int(found.group(1)))), bool(found.group(2))
            continue
        found = _LIMB.match(said)
        if found and len(tree.limbs) < LIMB_MOST:
            marks = found.group(6)
            wood = []
            for mark in marks:
                if mark in "=-":
                    wood.append(mark)
                elif mark in "oO0,@":
                    wood.append("o")
                elif mark == "*":
                    wood.append("*")
            tip = ">" if ">" in marks else "|" if "|" in marks else ""
            number = int(found.group(1))
            if tree.limb(number) is None:
                limb = {"id": number, "side": "west" if found.group(2).lower().startswith("w") else "east",
                        "on": 0 if found.group(3) else int(found.group(4)),
                        "at": int(found.group(3) or found.group(5)),
                        "wood": wood[:LIMB_LONGEST], "tip": tip, "fruit": {}}
                tree.limbs.append(limb)
            grass = False
            continue
        found = _FRUIT.match(said)
        if found and limb is not None and not grass:
            fruit = _fruit_of(found.group(1), found.group(3))
            pos = int(found.group(2))
            if fruit and 1 <= pos <= len(limb["wood"]) and pos not in limb["fruit"]:
                limb["fruit"][pos] = fruit
            continue
        found = _WARMTH.match(said)
        if found:
            tree.warmth = [int(found.group(1)), min(9999, int(found.group(2))), "awake" in found.group(3).lower()]
            continue
        found = _BLOSSOM.match(said)
        if found:
            rest = found.group(4).lower()
            wet = re.search(r"(\d{1,3})\s+wet", rest)
            tree.blossom = [int(found.group(1)), int(found.group(2)), int(found.group(3)),
                            int(wet.group(1)) if wet else 0, "over" in rest]
            continue
        found = _CROP.match(said)
        if found:
            tree.crop = _crop_of(int(found.group(1)), found.group(2))
            continue
        found = _LAST.match(said)
        if found:
            tree.last = (int(found.group(1)), int(found.group(2)), int(found.group(3) or 0))
            continue
        found = _POLLEN.match(said)
        if found and len(tree.pollen) < POLLEN_MOST:
            where = found.group(2).strip(" ·,")
            if where and all(had[1] != where for had in tree.pollen):
                tree.pollen.append((int(found.group(1)), where, _traits_of(found.group(3))))
            continue
    _settle(tree)
    return tree


def _settle(tree):
    """Keep only limbs that reach the trunk, at a place that is still there: a limb whose wood was cut away
    under it went with the cut. A fruit must hang from a spur."""
    by_id = {limb["id"]: limb for limb in tree.limbs}
    kept = []
    for limb in tree.limbs:
        seen, at, ok = set(), limb, True
        while at is not None and at["on"] != 0:
            if at["id"] in seen or len(seen) > 3:
                ok = False
                break
            seen.add(at["id"])
            parent = by_id.get(at["on"])
            if parent is None or not (1 <= at["at"] <= len(parent["wood"])):
                ok = False
                break
            at = parent
        if ok and limb["on"] == 0 and not (1 <= limb["at"] <= max(1, tree.trunk)):
            ok = False
        if ok:
            kept.append(limb)
    if len(kept) != len(tree.limbs):
        tree.limbs = kept
        _settle(tree)
        return
    for limb in tree.limbs:
        for pos in list(limb["fruit"]):
            if not (1 <= pos <= len(limb["wood"])) or limb["wood"][pos - 1] not in "o*":
                del limb["fruit"][pos]
            else:
                limb["wood"][pos - 1] = "o"


def _fruit_of(mark, rest):
    rest = " ".join(str(rest or "").split())[:300]
    found = _SET.search(rest)
    fruit = {"ripe": "", "said": "", "set": "", "by": "itself"}
    if found:
        fruit["set"] = "%s-%s" % (found.group(1), found.group(2))
        fruit["by"] = (found.group(3) or "itself").strip(" ·,")[:80]
    if mark == "@":
        ripe = _RIPE.match(rest)
        if ripe:
            fruit["ripe"] = "%s %s-%s" % (ripe.group(1).lower(), ripe.group(2), ripe.group(3))
            fruit["said"] = re.split(r"\s+·\s+set\s+\d{2}-\d{2}", ripe.group(4))[0].strip(" ·")[:200]
        else:
            fruit["ripe"] = "ripe"
            fruit["said"] = re.split(r"\s*·?\s*set\s+\d{2}-\d{2}", rest)[0].strip(" ·")[:200]
    return fruit


def _crop_of(year, rest):
    def number(pattern):
        found = re.search(pattern, rest)
        return min(99999, int(found.group(1))) if found else 0
    dropped = re.search(r"(\d{1,4}) dropped in june", rest)
    first = re.search(r"ripe \d{1,4} from (\d{2}-\d{2})", rest)
    blet = re.search(r"bletting from (\d{2}-\d{2})", rest)
    return {"year": year, "set": number(r"\bset (\d{1,4})"), "dropped": int(dropped.group(1)) if dropped else None,
            "days": number(r"on the tree (\d{1,4}) days?"), "sun": number(r"sun (\d{1,5}) h"),
            "rain": number(r"rain (\d{1,5}) mm"), "cold": number(r"(\d{1,4}) cold nights?"),
            "ripe": number(r"ripe (\d{1,4}) from"), "first": first.group(1) if first else "",
            "blet": blet.group(1) if blet else ""}


def _traits_of(rest) -> dict:
    rest = str(rest or "").lower()
    traits = {}
    for key, pattern in (("fruit", r"·\s*(apple|pear|plum|cherry|medlar|quince)\b"),
                         ("skin", r"skin\s+(#[0-9a-f]{6})"), ("colour", r"blossom\s+(#[0-9a-f]{6})"),
                         ("cheek", r"cheek\s+(#[0-9a-f]{6})"), ("size", r"size\s+(\d{1,2}(?:\.\d)?)"),
                         ("ripens", r"ripens\s+(\d{1,2}|frost)"), ("keeps", r"keeps\s+(\d)"),
                         ("hardy", r"hardy\s+(-?\d{1,2})")):
        found = re.search(pattern, rest)
        if found:
            traits[key] = found.group(1)
    for name, _ in GROUPS:
        if re.search(r"·\s*%s\s*(·|$)" % name, rest):
            traits["group"] = name
            break
    traits["russet"] = bool(re.search(r"·\s*russet\b", rest))
    return traits


def write(tree, temper, ctx) -> str:
    lines = [KEY, _head(tree, temper, ctx)]
    if tree.nursery:
        lines.append("from the nursery: %d summer%s old when it was planted"
                     % (tree.nursery, "" if tree.nursery == 1 else "s"))
    if tree.warmth[0]:
        lines.append("warmth %d: %d%s" % (tree.warmth[0], tree.warmth[1], " · awake" if tree.warmth[2] else ""))
    if tree.blossom:
        year, month, day_, wet, over = tree.blossom
        lines.append("blossom %d: %02d-%02d%s%s" % (year, month, day_,
                                                     " · %d wet day%s" % (wet, "" if wet == 1 else "s") if wet else "",
                                                     " · over" if over else ""))
    if tree.crop:
        lines.append(_crop_line(tree.crop))
    if tree.last:
        lines.append("last crop: %d, %d fruit on %d spurs" % tree.last)
    for year, where, traits in tree.pollen:
        lines.append("pollen %d: %s%s" % (year, where, _traits_line(traits)))
    if tree.trunk:
        lines.append("trunk: %d%s" % (tree.trunk, " >" if tree.leader else ""))
    for limb in _ordered(tree.limbs):
        marks = []
        for i, mark in enumerate(limb["wood"]):
            fruit = limb["fruit"].get(i + 1)
            marks.append(("@" if fruit["ripe"] else ",") if fruit else mark)
        base = "trunk %d" % limb["at"] if limb["on"] == 0 else "%d at %d" % (limb["on"], limb["at"])
        lines.append("%d %s from %s: %s%s" % (limb["id"], limb["side"], base, "".join(marks), limb["tip"]))
        for pos in sorted(limb["fruit"]):
            lines.append("  " + _fruit_line(pos, limb["fruit"][pos]))
    if tree.grass:
        lines.append("in the grass:")
        for when, whence, said in tree.grass:
            lines.append("  %s from %s: %s" % (when.isoformat(), whence, said))
    lines += ["brushed: %s" % where for where in tree.brushed]
    lines += tree.remarks
    return "\n".join(lines) + "\n"


def _ordered(limbs):
    """Limbs in the order they are written: by number."""
    return sorted(limbs, key=lambda limb: limb["id"])


def _fruit_line(pos, fruit) -> str:
    if fruit["ripe"]:
        set_ = " · set %s by %s" % (fruit["set"], fruit["by"]) if fruit["set"] else ""
        return "@%d %s: %s%s" % (pos, fruit["ripe"], fruit["said"] or "ripe", set_)
    return ",%d set %s by %s" % (pos, fruit["set"] or "--", fruit["by"])


def _crop_line(crop) -> str:
    parts = ["set %d" % crop["set"]]
    if crop["dropped"] is not None:
        parts.append("%d dropped in june" % crop["dropped"])
    parts += ["on the tree %d days" % crop["days"], "sun %d h" % crop["sun"], "rain %d mm" % crop["rain"],
              "%d cold night%s" % (crop["cold"], "" if crop["cold"] == 1 else "s")]
    if crop["first"]:
        parts.append("ripe %d from %s" % (crop["ripe"], crop["first"]))
    if crop["blet"]:
        parts.append("bletting from %s" % crop["blet"])
    return "crop %d: %s" % (crop["year"], " · ".join(parts))


def _traits_line(traits) -> str:
    parts = [traits.get("fruit", "")]
    for key, word in (("skin", "skin"), ("colour", "blossom")):
        if traits.get(key):
            parts.append("%s %s" % (word, traits[key]))
    if traits.get("group"):
        parts.append(traits["group"])
    for key in ("size", "ripens", "keeps", "hardy"):
        if traits.get(key) not in (None, ""):
            parts.append("%s %s" % (key, traits[key]))
    if traits.get("cheek"):
        parts.append("cheek %s" % traits["cheek"])
    if traits.get("russet"):
        parts.append("russet")
    return "".join(" · " + part for part in parts if part)


def _head(tree, temper, ctx) -> str:
    fruit = temper.fruit
    if tree.pip:
        return ""
    name = " '%s'," % temper.variety if temper.variety else ""
    article = "an" if fruit[0] in "aeiou" else "a"
    root = "its own roots" if temper.root == "own" else "a %s root" % ROOT_NAMES[temper.root]
    parts = ["%s %s tree,%s on %s" % (article, fruit, name, root)]
    bears = _bears_from(temper, ctx, tree)
    if bears and bears > ctx.date.year:
        parts.append("bears from %d" % bears)
    parts.append(_standing(tree, ctx))
    return " · ".join(parts)


def _standing(tree, ctx) -> str:
    if tree.open():
        return "in blossom"
    ripe = sum(1 for _, _, fruit in tree.fruits() if fruit["ripe"])
    swelling = sum(1 for _, _, fruit in tree.fruits() if not fruit["ripe"])
    if ripe:
        return "ripe"
    if swelling:
        return "fruit swelling"
    month = _month(ctx)
    if month in (12, 1, 2) or (month == 11 and ctx.date.day > 10) or (month == 3 and not tree.warmth[2]):
        return "bare"
    if month in (10, 11):
        return "turning"
    return "in leaf"


# ------------------------------------------------------------------ the year

def _month(ctx) -> int:
    """The month as the north has it: south of the equator the seasons are turned round, and so is this."""
    month = ctx.date.month
    said = str(getattr(getattr(ctx, "sky", None), "season", "") or "")
    north = ("winter", "winter", "spring", "spring", "spring", "summer",
             "summer", "summer", "autumn", "autumn", "autumn", "winter")[month - 1]
    turned = {"winter": "summer", "summer": "winter", "spring": "autumn", "autumn": "spring"}
    if said == turned[north]:
        return (month + 5) % 12 + 1
    return month


def _planted(ctx) -> datetime.date:
    said = hands.line(getattr(ctx, "tag", None) or {}, "planted", "")
    try:
        return datetime.date.fromisoformat(said.strip()[:10])
    except ValueError:
        age = int(hands.num({"a": getattr(ctx, "age", 0)}, "a", 0, 0, 100000))
        return ctx.date - datetime.timedelta(days=age)


def _first_spring(ctx, tree=None) -> int:
    """The first spring of the tree's life: its first here, or earlier by the summers the nursery grew it."""
    planted = _planted(ctx)
    return planted.year + (1 if planted.month >= 6 else 0) - (tree.nursery if tree is not None else 0)


def _bears_from(temper, ctx, tree=None) -> int:
    return _first_spring(ctx, tree) + temper.bears - 1


def _mmdd(date) -> str:
    return date.strftime("%m-%d")


def _on(year, mmdd):
    try:
        return datetime.date(year, int(mmdd[:2]), int(mmdd[3:5]))
    except (ValueError, TypeError):
        return None


def _p(rng, chance) -> bool:
    return rng.random() < chance


# ------------------------------------------------------------------ the days

def sprout(seed, ctx) -> str:
    temper = Temper(seed)
    tree = Tree()
    if temper.root == "own":
        tree.pip = ("stone" if temper.stone else "pip", temper.fruit, ctx.date)
        return _pip_body(tree, temper)
    if temper.nursery:
        return write(_nursery_tree(temper, temper.nursery, ctx.rng), temper, ctx)
    tree.trunk, tree.leader = 2, True
    return write(tree, temper, ctx)


def _nursery_tree(temper, summers, rng) -> Tree:
    """A tree as a nursery sells it, `summers` old: its head trained, its first limbs out, and spurs formed on the
    wood that has had two summers. Grown by the same rules a tree follows here, a summer at a time, without a sky."""
    tree = Tree()
    tree.nursery = summers
    tree.trunk, tree.leader = temper.head, False
    grew = {}                                       # limb id: the summer each of its lengths grew in
    for summer in range(1, summers + 1):
        want = min(temper.limbs, 1 + summer)
        for _ in range(2):
            if len(tree.limbs) >= want or not _put_out(tree, temper, rng):
                break
        for limb in tree.limbs:
            lengths = grew.setdefault(limb["id"], [summer] * len(limb["wood"]))
            reach = temper.reach if limb["on"] == 0 else max(2, round(temper.reach * 0.6))
            for _ in range(2 if limb["on"] == 0 else 1):
                if len(limb["wood"]) < min(reach, LIMB_LONGEST):
                    limb["wood"].append("-")
                    lengths.append(summer)
        for limb in tree.limbs:                     # August: fruit buds on wood two summers old
            lengths = grew[limb["id"]]
            spurs = sum(1 for mark in limb["wood"] if mark in "o*")
            for i, mark in enumerate(limb["wood"]):
                old = i >= 1 and lengths[i] < summer and mark in "=-"
                if old and spurs < 0.75 * len(limb["wood"]) and _p(rng, 0.45):
                    limb["wood"][i] = "o"
                    spurs += 1
        for limb in tree.limbs:                     # winter: this year's wood is old wood
            limb["wood"] = ["=" if mark == "-" else mark for mark in limb["wood"]]
    return tree                                     # every tip still `>`: an uncut limb (a bare end reads as a cut)


def _pip_body(tree, temper) -> str:
    what, fruit, since = tree.pip
    article = "an" if fruit[0] in "aeiou" else "a"
    return ("# a spur's %s: it comes up in the spring, once the winter's cold has been in it, or it rots\n"
            "a %s of %s %s, in the ground since %s\nchill: %d\n"
            % (what, what, article, fruit, since.isoformat() if since else "the autumn", tree.chill))


def day(body, seed, ctx):
    if hands.is_dead(body):
        return body, None
    temper = Temper(seed)
    tree = read(body)
    if tree.pip:
        return _pip_day(tree, temper, ctx)
    if not tree.trunk and not tree.limbs:
        return sprout(seed, ctx), "came up again from the root"
    tree.trunk = max(1, tree.trunk)
    sky, rng, date = ctx.sky, ctx.rng, ctx.date
    month = _month(ctx)
    said = []

    if sky.tmin < temper.hardy - 8:
        return "† %s, frost\n%s" % (date.isoformat(), write(tree, temper, ctx)), "killed by the frost"
    if sky.tmin < temper.hardy:
        lost = sum(1 for limb in tree.limbs if limb["tip"] == ">") + int(tree.leader)
        for limb in tree.limbs:
            if limb["tip"] == ">":
                limb["tip"] = ""
        tree.leader = False
        if lost:
            said.append("a hard frost killed the tips of its young wood")

    _turn_of_year(tree, temper, ctx, month)
    if month in (11, 12, 1):
        for limb in tree.limbs:
            limb["wood"] = ["=" if mark == "-" else mark for mark in limb["wood"]]
    if not (tree.blossom and tree.blossom[0] == date.year and not tree.blossom[4]):
        for limb in tree.limbs:                     # no flower stays open out of its time
            limb["wood"] = ["o" if mark == "*" else mark for mark in limb["wood"]]

    if 2 <= month <= 7:
        tree.warmth[1] = min(9999, tree.warmth[1] + int(round(max(0.0, sky.warmth))))
    if not tree.warmth[2] and 3 <= month <= 7 and tree.warmth[1] >= temper.warmth - 30:
        tree.warmth[2] = True
        said.append(_wake(tree, temper, ctx))
    if tree.warmth[2] and 3 <= month <= 7 and not (month == 7 and date.day > 20):
        _grow(tree, temper, ctx)

    said.append(_brush(tree, temper, ctx))          # a hand's pollen, brought since yesterday
    said.append(_set(tree, temper, ctx))            # yesterday's pollen, on flowers still open this morning
    said.append(_blossom(tree, temper, ctx, month))
    said.append(_june_drop(tree, ctx, month))
    _count_the_summer(tree, ctx, month)
    said.append(_ripen(tree, temper, ctx, month))
    said.append(_fall(tree, temper, ctx))
    _rot(tree, temper, date)
    if month == 8:
        _form_spurs(tree, rng)
    said = [event for event in said if event]
    return write(tree, temper, ctx), ("; ".join(said[:2]) if said else None)


def _pip_day(tree, temper, ctx):
    month, sky, rng = _month(ctx), ctx.sky, ctx.rng
    what = tree.pip[0]
    if month in (11, 12, 1, 2) and sky.tmean < 7:
        tree.chill = min(999, tree.chill + 1)
    if 3 <= month <= 5 and tree.chill >= 40 and sky.tmax >= 11 and _p(rng, 0.2):
        if _p(rng, 0.6):
            grown = Tree()
            grown.trunk, grown.leader = 1, True
            grown.warmth = [ctx.date.year, 0, True]
            return write(grown, temper, ctx), "the %s came up" % what
        return "† %s, rotted in the ground\n%s" % (ctx.date.isoformat(), _pip_body(tree, temper)), \
            "the %s rotted in the ground" % what
    since = tree.pip[2]
    waited = (ctx.date - since).days if since else 0
    if (6 <= month <= 8 and tree.chill >= 40) or waited > 700:  # it had its winter and did not come up; or two
        return "† %s, rotted in the ground\n%s" % (ctx.date.isoformat(), _pip_body(tree, temper)), \
            "the %s rotted in the ground" % what
    if 6 <= month <= 10 and tree.chill:                         # a winter that did not stay is not counted
        tree.chill = 0
    return _pip_body(tree, temper), None


def _turn_of_year(tree, temper, ctx, month):
    """From the first of February the tree's year is a new one: last year's crop is counted, what still hangs falls."""
    year = ctx.date.year
    if month < 2 or month > 9 or tree.warmth[0] == year:
        return
    tree.warmth = [year, 0, False]
    if tree.crop and tree.crop["year"] < year:
        for limb, pos, fruit in list(tree.fruits()):
            del limb["fruit"][pos]
            tree.grass.append((ctx.date, str(limb["id"]), fruit["said"] or "unripe, hard"))
        tree.last = (tree.crop["year"], tree.crop["ripe"], tree.spurs())
        tree.crop = None
    elif tree.last and tree.last[0] < year - 1:
        tree.last = None
    tree.pollen = [had for had in tree.pollen if had[0] == year]
    if tree.blossom and tree.blossom[0] < year:
        tree.blossom = None


def _wake(tree, temper, ctx):
    """The first day the spring's warmth is enough: last year's cuts answered, new limbs put out."""
    rng = ctx.rng
    events = []
    answered = 0
    most = temper.limbs + 2
    for limb in list(tree.limbs):
        if limb["tip"] == "" and limb["wood"]:
            limb["tip"] = "|"
            if len(tree.limbs) < most:
                _new_limb(tree, limb["id"], len(limb["wood"]), limb["side"])
                answered += 1
    if answered:
        events.append("answered the cut with a new shoot" if answered == 1 else "answered %d cuts with new shoots" % answered)
    if tree.trunk >= 2:
        springs = ctx.date.year - _first_spring(ctx, tree) + 1
        want = min(temper.limbs, (1 + springs) if temper.root != "own" else max(0, springs - 1))
        had = len(tree.limbs)
        for _ in range(2):
            if len(tree.limbs) >= want:
                break
            if not _put_out(tree, temper, rng):
                break
        if had == 0 and tree.limbs:
            events.append("put out its first limbs")
    return "; ".join(events) or None


def _put_out(tree, temper, rng) -> bool:
    """A new limb: from the head of the trunk while it has fewer than four, then from the old wood of a limb."""
    from_trunk = [limb for limb in tree.limbs if limb["on"] == 0]
    if len(from_trunk) < min(4, temper.limbs):
        side = "west" if len(from_trunk) % 2 == 0 else "east"
        height = max(min(2, tree.trunk), tree.trunk - (len(from_trunk) % 2))
        return _new_limb(tree, 0, height, side)
    taken = {(limb["on"], limb["at"]) for limb in tree.limbs}
    by_id = {limb["id"]: limb for limb in tree.limbs}
    bearing = [limb for limb in tree.limbs if limb["on"] == 0 or by_id.get(limb["on"], {}).get("on") == 0]
    places = [(limb["id"], pos, limb["side"]) for limb in bearing      # from a limb, or from a limb's limb
              for pos in range(2, len(limb["wood"])) if limb["wood"][pos - 1] in "=o" and (limb["id"], pos) not in taken]
    if not places:
        return False
    on, at, side = places[rng.randrange(len(places))]
    return _new_limb(tree, on, at, side)


def _new_limb(tree, on, at, side) -> bool:
    if len(tree.limbs) >= LIMB_MOST:
        return False
    number = max([limb["id"] for limb in tree.limbs] + [0]) + 1
    tree.limbs.append({"id": number, "side": side, "on": on, "at": at, "wood": ["-"], "tip": ">", "fruit": {}})
    return True


def _grow(tree, temper, ctx):
    sky, rng, bed = ctx.sky, ctx.rng, getattr(ctx, "bed", None) or {}
    light = hands.num(bed, "light", 1.0, 0.0, 1.0)
    water = hands.num(bed, "water", 1.0, 0.0, 5.0)
    rich = hands.num(bed, "rich", 0.0, 0.0, 1.0)
    wet = hands.num({"w": getattr(sky, "wet", 0.5)}, "w", 0.5, 0.0, 1.0)
    pace = (0.035 * temper.vigour * min(1.0, max(0.0, sky.warmth) / 8.0)
            * max(0.3, min(1.2, 0.4 + 0.8 * wet * water)) * max(0.35, min(1.1, light / 0.8)) * (1.0 + 0.4 * rich))
    if tree.leader:
        seedling = temper.root == "own" and ctx.date.year - _first_spring(ctx, tree) < 2
        if tree.trunk >= temper.head:
            tree.leader = False
        elif _p(rng, pace * (0.5 if seedling else 1.2)):
            tree.trunk += 1
    for limb in tree.limbs:
        if limb["tip"] != ">":
            continue
        reach = temper.reach if limb["on"] == 0 else max(2, round(temper.reach * 0.6))
        if len(limb["wood"]) >= min(reach, LIMB_LONGEST):
            continue
        if _p(rng, pace * max(0.15, 1.0 - len(limb["wood"]) / float(reach)) ** 0.5):
            limb["wood"].append("-")


def _blossom(tree, temper, ctx, month):
    """In its bearing years, the spurs open when the spring's warmth is enough; a flower lasts about eleven days."""
    date, rng = ctx.date, ctx.rng
    if tree.blossom and tree.blossom[0] == date.year:
        year, m, d, wet, over = tree.blossom
        if over:
            return None
        began = _on(year, "%02d-%02d" % (m, d)) or date
        open_ = tree.open()
        if open_ and ctx.sky.tmin < -2.0:
            for limb, pos in open_:
                limb["wood"][pos - 1] = "o"
            frosted = _frost_fruitlets(tree, ctx)
            tree.blossom[4] = (date - began).days >= 4
            return "a frost took the blossom" + (" and %d fruitlets" % frosted if frosted >= 2 else "")
        if open_ and ctx.sky.rain >= 8:
            tree.blossom[3] = wet + 1
        if (date - began).days >= BLOOM:
            for limb, pos in open_:
                limb["wood"][pos - 1] = "o"
            tree.blossom[4] = True
            hanging = sum(1 for _ in tree.fruits())
            if not hanging:
                return "the blossom fell, and none of it set"
            return "the blossom is over; %d set" % hanging
        if (date - began).days <= 4:
            _open(tree, _rest(tree, date.year), 0.4, rng)
        return None
    if date.year < _bears_from(temper, ctx, tree) or not (3 <= month <= 6) or tree.warmth[1] < temper.warmth:
        return None
    if not any(mark == "o" for limb in tree.limbs for mark in limb["wood"]):
        return None
    tree.blossom = [date.year, date.month, date.day, 0, False]
    _open(tree, _rest(tree, date.year), 0.65, rng)
    if not tree.open():
        tree.blossom[4] = True
        return "rested this spring, and did not blossom"
    first = not tree.last and not tree.crop
    return "blossomed for the first time" if first else "came into blossom"


def _rest(tree, year) -> float:
    """After a heavy crop many spurs rest the next spring."""
    if not tree.last or tree.last[0] != year - 1 or not tree.last[2]:
        return 0.0
    load = tree.last[1] / float(tree.last[2])
    return max(0.0, min(0.7, (load - 0.45) * 1.3))


def _open(tree, rest, chance, rng):
    for limb in tree.limbs:
        for i, mark in enumerate(limb["wood"]):
            if mark == "o" and (i + 1) not in limb["fruit"] and _p(rng, (1.0 - rest) * chance):
                limb["wood"][i] = "*"


def _frost_fruitlets(tree, ctx) -> int:
    """A frost soon after setting takes the youngest fruitlets."""
    if ctx.sky.tmin >= -1.5:
        return 0
    lost = 0
    for limb, pos, fruit in list(tree.fruits()):
        set_on = _on(ctx.date.year, fruit["set"])
        if not fruit["ripe"] and set_on and 0 <= (ctx.date - set_on).days <= 10:
            del limb["fruit"][pos]
            lost += 1
    return lost


def _set(tree, temper, ctx):
    """A flower that took pollen yesterday sets a fruitlet today; a self-fertile tree sets some alone."""
    open_ = tree.open()
    if not open_:
        return None
    rng, date = ctx.rng, ctx.date
    mine = temper.identity(getattr(ctx, "where", ""))
    had = sum(1 for _ in tree.fruits()) if tree.crop and tree.crop["year"] == date.year else 0
    givers = []
    for grain in list(getattr(ctx, "pollen", None) or [])[:24]:
        if not open_:
            break
        if str(getattr(grain, "kind", "") or "") != KIND:
            continue
        donor = getattr(grain, "seed", None)
        if isinstance(donor, str):
            donor = hands.read_keys(donor)
        if not isinstance(donor, dict):
            continue
        theirs = Temper(donor)
        where = " ".join(str(getattr(grain, "where", "") or "").split())[:80]
        if theirs.fruit != temper.fruit or not theirs.gives or not where:
            continue
        if theirs.identity(where) == mine and temper.self == "no":
            continue
        for _ in range(1 + rng.randrange(4)):       # a bee come over from that tree works this one a while
            if not open_ or not _p(rng, 0.55):
                continue
            limb, pos = open_.pop(rng.randrange(len(open_)))
            _set_one(tree, limb, pos, date, where)
            givers.append((where, theirs, " ".join(str(getattr(grain, "by", "") or "").split())[:40]))
    if temper.self != "no" and ctx.sky.tmax >= 10 and ctx.sky.rain < 3:
        chance = 0.12 if temper.self == "yes" else 0.035
        for limb, pos in list(open_):
            if _p(rng, chance):
                _set_one(tree, limb, pos, date, "itself")
                open_.remove((limb, pos))
                givers.append(("itself", None, ""))
    if not givers:
        return None
    for where, theirs, _ in givers:
        if theirs is not None and all(had_[1] != where for had_ in tree.pollen) and len(tree.pollen) < POLLEN_MOST:
            tree.pollen.append((date.year, where, _traits(theirs)))
    tree.crop["set"] += len(givers)
    if had == 0 and tree.crop["set"] == len(givers):
        named = [(where.rsplit("/", 1)[-1], by) for where, theirs, by in givers if theirs is not None]
        if named:
            name, by = named[0]
            return "began to set fruit, from the pollen of %s%s" % (name, ", carried by %s" % by if by else "")
        return "began to set fruit by itself"
    return None


def _brush(tree, temper, ctx):
    """Pollen a hand carried, with a brush, from a tree in the same bed: a `brushed:` line naming it. It is used
    up the next day, and takes only from a tree of the same fruit that is in blossom, onto flowers open here."""
    if not tree.brushed:
        return None
    asked, tree.brushed = tree.brushed, []
    open_ = tree.open()
    if not open_:
        return "was brushed with pollen, but had no flower open"
    mine = temper.identity(getattr(ctx, "where", ""))
    rng, said = ctx.rng, None
    for name in asked:
        wanted = name.lower().strip()
        donor = None
        for other in list(getattr(ctx, "neighbours", None) or []):
            where = str(getattr(other, "where", "") or "")
            if wanted in (where.lower(), where.lower().rsplit("/", 1)[-1], str(getattr(other, "name", "")).lower()):
                donor = other
                break
        if donor is None or str(getattr(donor, "kind", "")) != KIND:
            said = said or "was brushed with pollen from %s, which is no fruit tree in this bed" % name
            continue
        theirs = Temper(getattr(donor, "seed", None) or {})
        where = str(getattr(donor, "where", "") or name)
        if theirs.fruit != temper.fruit:
            said = said or "was brushed with the pollen of %s, %s %s: it took nothing" % (
                where.rsplit("/", 1)[-1], "an" if theirs.fruit[0] in "aeiou" else "a", theirs.fruit)
            continue
        if not theirs.gives or (theirs.identity(where) == mine and temper.self == "no"):
            # a triploid's pollen, or its own variety's on a tree that will not take it
            said = said or "was brushed with the pollen of %s, which sets nothing here" % where.rsplit("/", 1)[-1]
            continue
        theirs_now = read(getattr(donor, "body", ""))
        kept = not theirs_now.open()
        if kept and not (theirs_now.blossom and theirs_now.blossom[0] == ctx.date.year):
            said = said or "was brushed from %s, which has not blossomed this year" % where.rsplit("/", 1)[-1]
            continue
        took = 0
        for limb, pos in list(open_):
            if _p(rng, 0.5):
                _set_one(tree, limb, pos, ctx.date, where)
                open_.remove((limb, pos))
                took += 1
        if took:
            tree.crop["set"] += took
            if all(had[1] != where for had in tree.pollen) and len(tree.pollen) < POLLEN_MOST:
                tree.pollen.append((ctx.date.year, where, _traits(theirs)))
            return "took the pollen of %s%s on %d flowers, brushed by hand" % (
                where.rsplit("/", 1)[-1], ", kept from its blossom," if kept else "", took)
    return said


def _set_one(tree, limb, pos, date, by):
    limb["wood"][pos - 1] = "o"
    limb["fruit"][pos] = {"ripe": "", "said": "", "set": _mmdd(date), "by": by}
    if not tree.crop or tree.crop["year"] != date.year:
        tree.crop = {"year": date.year, "set": 0, "dropped": None, "days": 0, "sun": 0, "rain": 0, "cold": 0,
                     "ripe": 0, "first": "", "blet": ""}


def _traits(temper) -> dict:
    return {"fruit": temper.fruit, "skin": temper.skin if temper.skin.startswith("#") else hands.mix(temper.skin, temper.skin, 0),
            "colour": temper.colour if temper.colour.startswith("#") else hands.mix(temper.colour, temper.colour, 0),
            "group": temper.group, "size": ("%g" % temper.size), "ripens": "frost" if temper.ripens == FROST else str(temper.ripens),
            "keeps": str(temper.keeps), "hardy": "%d" % temper.hardy,
            "cheek": (temper.cheek if temper.cheek.startswith("#") else hands.mix(temper.cheek, temper.cheek, 0)) if temper.cheek else "",
            "russet": temper.russet}


def _june_drop(tree, ctx, month):
    """At the end of June the tree lets fall what it cannot carry."""
    crop = tree.crop
    if not crop or crop["year"] != ctx.date.year or crop["dropped"] is not None:
        return None
    if not (month > 6 or (month == 6 and ctx.date.day >= 22)):
        return None
    if tree.blossom and tree.blossom[0] == ctx.date.year and not tree.blossom[4]:
        return None
    hanging = [(limb, pos) for limb, pos, fruit in tree.fruits() if not fruit["ripe"]]
    room = int(0.8 * tree.spurs()) + 1
    keep = min(int(round(len(hanging) * 0.85)), room)
    drop = max(0, len(hanging) - keep)
    rng = ctx.rng
    rng.shuffle(hanging)
    hanging.sort(key=lambda lp: -len(lp[0]["fruit"]) / float(max(1, len(lp[0]["wood"]))))
    for limb, pos in hanging[:drop]:
        del limb["fruit"][pos]
    crop["dropped"] = drop
    return "let fall %d fruitlets in the june drop" % drop if drop >= 5 else None


def _count_the_summer(tree, ctx, month):
    crop, sky = tree.crop, ctx.sky
    if not crop or not any(not fruit["ripe"] for _, _, fruit in tree.fruits()):
        return
    light = hands.num(getattr(ctx, "bed", None) or {}, "light", 1.0, 0.0, 1.0)
    crop["days"] += 1
    crop["sun"] += int(round(sky.light * light)) if sky.warmth > 0 else 0
    crop["rain"] += int(round(max(0.0, sky.rain)))
    if (month == 8 and ctx.date.day >= 15) or month in (9, 10, 11):
        crop["cold"] += 1 if sky.tmin < 8 else 0


def _ripen(tree, temper, ctx, month):
    crop, date, rng = tree.crop, ctx.date, ctx.rng
    if not crop:
        return None
    unripe = [(limb, pos, fruit) for limb, pos, fruit in tree.fruits() if not fruit["ripe"]]
    if not unripe or crop["days"] < temper.takes:
        return None
    if temper.ripens == FROST:
        if not crop["blet"]:
            if month in (10, 11, 12, 1) and ((ctx.sky.tmin < 0 and not (month == 10 and date.day < 15))
                                              or (month == 11 and date.day >= 25) or month in (12, 1)):
                crop["blet"] = _mmdd(date)
            else:
                return None
        chance, word = 0.12, "bletted"
    else:
        sunny = crop["sun"] / float(max(1, crop["days"])) / NORM_SUN
        shift = int(round(max(-10.0, min(10.0, (sunny - 1.0) * 120.0))))
        start = datetime.date(date.year, temper.ripens, 1) - datetime.timedelta(days=shift)
        if date < start:
            return None
        chance, word = (1.0 if (date - start).days >= 35 else 0.09), "ripe"
    ripened = 0
    for limb, pos, fruit in unripe:
        if _p(rng, chance):
            fruit["ripe"] = "%s %s" % (word, _mmdd(date))
            fruit["said"] = _character(tree, temper, limb, ctx)
            ripened += 1
    if not ripened:
        return None
    crop["ripe"] += ripened
    if not crop["first"]:
        crop["first"] = _mmdd(date)
        plural = PLURAL[temper.fruit]
        return ("the first %s have bletted" if word == "bletted" else "the first %s are ripe") % plural
    return None


def _character(tree, temper, limb, ctx) -> str:
    """What the summer made of a fruit, in a few words: its size, its sweetness, its cheek and skin, its variety's
    taste, how long it will keep."""
    crop = tree.crop
    days = max(20, crop["days"])
    sunny = crop["sun"] / float(days) / NORM_SUN
    watered = crop["rain"] / float(days) / NORM_RAIN
    bed = getattr(ctx, "bed", None) or {}
    water = hands.num(bed, "water", 1.0, 0.0, 5.0)
    rich = hands.num(bed, "rich", 0.0, 0.0, 1.0)
    spurs = max(1, sum(1 for mark in limb["wood"] if mark in "o*"))
    crowd = len(limb["fruit"]) / float(spurs)
    watered *= max(0.6, min(1.3, water / 0.9))
    grown = max(0.5, min(1.2, 0.6 + 0.4 * max(0.3, min(1.3, watered)) + 0.1 * rich))
    grown *= max(0.8, 1.1 - 0.25 * crowd)
    cm = max(1.0, temper.size * grown)
    words = ["%d cm" % round(cm) if cm >= 3 else "%.1f cm" % cm]
    if temper.ripens == FROST:
        words.append("soft and brown")
    elif sunny >= 1.06:
        words.append("at its sweetest")
    elif sunny >= 1.02:
        words.append("sweet")
    elif sunny < 0.93:
        words.append("sour")
    elif sunny < 0.97:
        words.append("sharp")
    if watered < 0.65:
        words.append("small and hard after a dry summer" if grown < 0.8 else "firm")
    if temper.cheek:
        words.append("a red cheek" if crop["cold"] >= 10 else "a flushed cheek" if crop["cold"] >= 4 else "hardly flushed")
    wet = tree.blossom[3] if tree.blossom and tree.blossom[0] == crop["year"] else 0
    if temper.russet:
        words.append("russet")
    elif wet >= 2:
        words.append("russeted by rain on the blossom")
    if temper.taste:
        words.append("tasting of " + re.sub(r"^(?:tasting\s+)?of\s+", "", temper.taste))
    if temper.keeps:
        till = (ctx.date.month - 1 + temper.keeps) % 12
        words.append("keeps till %s" % MONTH_NAMES[till])
    else:
        words.append("eat it soon")
    return ", ".join(words[:-1]) + " · " + words[-1]


def _fall(tree, temper, ctx):
    """Ripe fruit falls over the weeks, sooner in a wind; a gale shakes down some unripe fruit too. Birds peck,
    and strip a cherry."""
    sky, rng, date = ctx.sky, ctx.rng, ctx.date
    if not any(True for _ in tree.fruits()):
        return None
    wind = hands.num({"w": getattr(sky, "wind", 0)}, "w", 0.0, 0.0, 12.0)
    fell = taken = 0
    for limb, pos, fruit in list(tree.fruits()):
        if fruit["ripe"]:
            pecked = "pecked" in fruit["said"]
            if temper.fruit in STRIPPED:
                if _p(rng, temper.birds):
                    del limb["fruit"][pos]
                    taken += 1
                    continue
            elif not pecked and _p(rng, temper.birds):
                fruit["said"] = fruit["said"].replace(" · ", ", pecked by a blackbird · ", 1) if " · " in fruit["said"] \
                    else fruit["said"] + ", pecked by a blackbird"
                pecked = True
            chance = temper.falls * (1.0 + max(0.0, wind - 4.0) * 0.4) * (3.0 if pecked else 1.0)
            if wind >= 8:
                chance = max(chance, 0.45)
            if _p(rng, chance):
                del limb["fruit"][pos]
                tree.grass.append((date, str(limb["id"]), fruit["said"]))
                fell += 1
        elif wind >= 8 and tree.crop and tree.crop["days"] >= 60 and _p(rng, 0.08):
            del limb["fruit"][pos]
            tree.grass.append((date, str(limb["id"]), "unripe, hard"))
            fell += 1
    if len(tree.grass) > GRASS_MOST:
        tree.grass = tree.grass[-GRASS_MOST:]
    plural = PLURAL[temper.fruit]
    if fell >= 3 and wind >= 7:
        return "the %s brought down %d %s" % ("gale" if wind >= 8 else "wind", fell, plural)
    if taken >= 4:
        return "the birds took %d %s" % (taken, plural)
    return None


def _rot(tree, temper, date):
    """Windfalls rot where they lie: unripe ones within a fortnight, ripe ones in weeks, the keepers slowest."""
    kept = []
    for when, whence, said in tree.grass:
        if said.startswith("unripe"):
            last = 12
        else:
            last = min(60, 14 + 10 * temper.keeps)
        if 0 <= (date - when).days < last or when > date:
            kept.append((when, whence, said))
    tree.grass = kept


def _form_spurs(tree, rng):
    """In August fruit buds form, on wood two summers old."""
    for limb in tree.limbs:
        spurs = sum(1 for mark in limb["wood"] if mark in "o*")
        for i, mark in enumerate(limb["wood"]):
            if i >= 1 and mark == "=" and spurs < 0.75 * len(limb["wood"]) and _p(rng, 0.02):
                limb["wood"][i] = "o"
                spurs += 1


# ---------------------------------------------------------- what creatures meet

def flowers(body, seed, ctx) -> int:
    """Open blossom, by day: it is the bees' and the day's."""
    if hands.is_dead(body) or (getattr(ctx, "part", "") or "day") != "day":
        return 0
    return len(read(body).open())


def bitten(body, seed, ctx, share, by):
    """What is soft about a fruit tree is its windfalls, and a seedling. The pony also pulls a ripe fruit or two off
    the low limbs, and takes the tips of a young tree's low shoots; it leaves the bark alone."""
    if hands.is_dead(body):
        return body, None
    temper = Temper(seed)
    tree = read(body)
    rng = ctx.rng
    share = hands.num({"s": share}, "s", 0.0, 0.0, 1.0)
    by = " ".join(str(by or "something").split())[:40] or "something"
    pony = "pony" in by.lower()
    if tree.pip:
        return body, None
    if tree.trunk <= 1 and not tree.limbs:                 # a seedling, soft all through
        if _p(rng, share * 1.5):
            return "† %s, eaten by %s\n%s" % (ctx.date.isoformat(), by, write(tree, temper, ctx)), \
                "eaten to the ground by %s" % by
        return body, None
    plural = PLURAL[temper.fruit]
    eaten = _how_many(share * (1.6 if pony else 1.0), len(tree.grass), rng)
    if eaten:
        for _ in range(eaten):
            tree.grass.pop(rng.randrange(len(tree.grass)))
    pulled = tips = 0
    if pony:
        low = [(limb, pos) for limb, pos, fruit in tree.fruits() if fruit["ripe"] and _low(tree, limb, pos)]
        for limb, pos in low[:_how_many(share, len(low), rng)]:
            del limb["fruit"][pos]
            pulled += 1
        if tree.trunk <= 2 and _month(ctx) in (4, 5, 6, 7, 8):
            for limb in tree.limbs:
                if limb["tip"] == ">" and _low(tree, limb, len(limb["wood"])) and _p(rng, share):
                    limb["tip"] = ""
                    tips += 1
    if not (eaten or pulled or tips):
        return body, None
    said = []
    if eaten:
        said.append(("ate %d windfalls" % eaten if eaten > 1 else "ate a windfall") if pony else
                    "got into %d windfalls" % eaten if eaten > 1 else "got into a windfall")
    if pulled:
        said.append("pulled %d %s off the low limbs" % (pulled, plural if pulled > 1 else temper.fruit))
    if tips:
        said.append("took the tips of %d low shoots" % tips)
    event = "%s %s" % (by, " and ".join(said))
    return write(tree, temper, ctx), (event if pony or eaten >= 3 else None)


def _how_many(share, count, rng) -> int:
    want = max(0.0, min(1.0, share)) * count
    return int(want) + (1 if rng.random() < want - int(want) else 0)


def _low(tree, limb, pos) -> bool:
    """Is that place on a limb within a pony's reach (under two metres)?"""
    points = _points(tree)
    at = points.get(limb["id"])
    if not at:
        return False
    x, y = at[min(pos, len(at) - 1)]
    return y <= 2.0


# ------------------------------------------------------------------ seed

def cast(body, seed, ctx):
    """Now and then, through the autumn and the winter, a pip or a stone from a windfall goes into the ground.
    It is always a new tree: a cross of its mother and of the tree whose pollen set the fruit."""
    if hands.is_dead(body):
        return []
    tree = read(body)
    if tree.pip or not tree.grass or _month(ctx) not in (9, 10, 11, 12, 1):
        return []
    ripe = [w for w in tree.grass if not w[2].startswith("unripe")]
    if not ripe or not _p(ctx.rng, min(0.4, 0.0015 * len(ripe))):
        return []
    temper = Temper(seed)
    givers = [had for had in tree.pollen if had[2].get("fruit", temper.fruit) == temper.fruit]
    father = givers[ctx.rng.randrange(len(givers))] if givers else None
    return [_pip(temper, father, ctx)]


def _pip(temper, father, ctx) -> str:
    """A pip: halfway, more or less, between its two parents, and wilder than either."""
    rng = ctx.rng
    them = father[2] if father else {}

    def either(mine, theirs):
        return theirs if theirs not in (None, "") and rng.random() < 0.5 else mine

    skin_mother = hands.mix(temper.skin, temper.skin, 0)
    skin = hands.mix(skin_mother, them.get("skin") or skin_mother, rng.random())
    colour_mother = hands.mix(temper.colour, temper.colour, 0)
    size_father = hands.num(them, "size", temper.size, 1.0, 14.0)
    size = max(1.5, (temper.size + size_father) / 2.0 * rng.uniform(0.45, 1.0))
    ripens_father = them.get("ripens", "")
    if temper.ripens == FROST or ripens_father == "frost":
        ripens = "after frost" if temper.ripens == FROST else MONTH_NAMES[int(hands.num({"r": ripens_father}, "r", 9, 6, 11)) - 1]
    else:
        month = int(either(temper.ripens, int(hands.num({"r": ripens_father}, "r", temper.ripens, 6, 11))))
        ripens = MONTH_NAMES[max(6, min(11, month + rng.choice((-1, 0, 0, 1)))) - 1]
    cheek = either(temper.cheek, them.get("cheek", "")) if rng.random() < 0.7 else ""
    child = {
        "kind": KIND,
        "fruit": temper.fruit,
        "rootstock": "own",
        "blossom": either(temper.group, them.get("group", "")),
        "self": temper.self,
        "colour": hands.mix(colour_mother, them.get("colour") or colour_mother, 0.5),
        "skin": skin,
        "ripens": ripens,
        "size": "%.1f" % size,
        "keeps": "%d" % max(0, min(9, int(either(temper.keeps, int(hands.num(them, "keeps", temper.keeps, 0, 9)))) - rng.choice((0, 0, 1)))),
        "taste": WILD_TASTES[rng.randrange(len(WILD_TASTES))],
        "hardy": "%d" % round((temper.hardy + hands.num(them, "hardy", temper.hardy, -45, 0)) / 2.0),
    }
    if cheek:
        child["cheek"] = cheek if str(cheek).startswith("#") else hands.mix(cheek, cheek, 0)
    if temper.russet or them.get("russet"):
        if rng.random() < 0.5:
            child["russet"] = "yes"
    if not temper.gives and rng.random() < 0.5:
        child["pollen"] = "none"
    if father:
        child["from"] = "cross of %s × %s" % (getattr(ctx, "where", "a spur"), father[1])
    return hands.write_keys(child)


# ------------------------------------------------------------------ at the doors

def describe(body, seed, ctx) -> str:
    tree = read(body)
    temper = Temper(seed)
    fruit = temper.fruit
    if tree.pip:
        what = tree.pip[0]
        return ("dead; a %s that rotted in the ground" % what) if hands.is_dead(body) else \
            "a %s in the ground, waiting for the spring" % what
    if hands.is_dead(body):
        return "dead; a %s tree of %d lengths" % (fruit, tree.lengths())
    if not tree.limbs:
        if tree.trunk <= 1:
            return "a seedling %s, on its own roots" % fruit
        return "a maiden %s, %.1f m, no limbs yet" % (fruit, tree.trunk * LENGTH)
    parts = ["%d limb%s" % (len(tree.limbs), "" if len(tree.limbs) == 1 else "s")]
    open_ = len(tree.open())
    ripe = sum(1 for _, _, f in tree.fruits() if f["ripe"])
    swelling = sum(1 for _, _, f in tree.fruits() if not f["ripe"])
    if open_:
        parts.append("in blossom, %d flower%s" % (open_, "" if open_ == 1 else "s"))
    if ripe:
        parts.append("%d ripe" % ripe)
    if swelling:
        parts.append("%d %s" % (swelling, "swelling" if not ripe else "to come"))
    if tree.grass:
        parts.append("%d in the grass" % len(tree.grass))
    if not (open_ or ripe or swelling):
        parts.append(_standing(tree, ctx))
    bears = _bears_from(temper, ctx, tree)
    if bears > ctx.date.year:
        parts.append("bears from %d" % bears)
    return ", ".join(parts)[:100]


def size(body, seed) -> float:
    tree = read(body)
    if tree.pip:
        return 0.2
    return tree.lengths() / 3.0 + sum(1 for _ in tree.fruits()) / 20.0


def _sway(n, i, most) -> float:
    """A small turn, the same at every drawing: wood is never ruler-straight. From -most to most degrees."""
    return ((n * 37 + i * 53 + n * i * 11) % 13 - 6) / 6.0 * most


def _trunk_x(tree, height) -> float:
    """Where the trunk stands at a height (metres): it leans a little and comes back, as an old trunk does."""
    top = max(1, tree.trunk) * LENGTH
    lean = 0.05 + 0.02 * (tree.trunk % 3)
    return lean * math.sin(math.pi * min(1.0, height / top) * 0.9)


def _load(limb) -> float:
    """How much a limb's crop pulls it down: a ripe fruit more than a fruitlet."""
    return sum(1.0 if fruit["ripe"] else 0.4 for fruit in limb["fruit"].values())


def _points(tree) -> dict:
    """Where each limb's lengths end, in metres: {limb id: [(x, y) at its foot, after its first length, ...]}.

    A limb leaves at its angle and arches outward as it goes, a few degrees a length, more under a crop; each
    length turns a little of its own. The pairs from the trunk go out high, then low, by turns."""
    points, angles = {}, {}
    pending = _ordered(tree.limbs)
    for _ in range(4):
        later = []
        for limb in pending:
            if limb["on"] == 0:
                height = min(limb["at"], tree.trunk) * LENGTH
                foot = (_trunk_x(tree, height), height)
                rise = (58 if ((limb["id"] - 1) // 2) % 2 == 0 else 30) + _sway(limb["id"], 0, 6)
            elif limb["on"] in points:              # a limb from a limb: above it or below it, by turns
                parent = points[limb["on"]]
                foot = parent[min(limb["at"], len(parent) - 1)]
                rise = angles[limb["on"]] + (32 if limb["id"] % 2 else -26)
            else:
                later.append(limb)
                continue
            rise = max(8, min(82, rise))
            angles[limb["id"]] = rise
            lean = -1.0 if limb["side"] == "west" else 1.0
            arch = 3.0 + min(7.0, 1.5 * _load(limb))
            run, heading = [foot], rise
            for i in range(len(limb["wood"])):
                heading = max(-22.0, heading - (arch if i else 0.0) + _sway(limb["id"], i + 1, 5))
                x, y = run[-1]
                run.append((x + lean * math.cos(math.radians(heading)) * LENGTH,
                            y + math.sin(math.radians(heading)) * LENGTH))
            points[limb["id"]] = run
        pending = later
        if not pending:
            break
    return points


def draw(body, seed, ctx, pen) -> None:
    tree = read(body)
    temper = Temper(seed)
    dead = hands.is_dead(body)
    pen.unit_name = "metre, metres"
    pen.unit_px_max = 150.0
    pen.ground(0)
    if tree.pip:
        pen.scale_bar = False
        pen.dot(0, -0.12, 5, "dead" if dead else "wood")
        pen.note(describe(body, seed, ctx))
        return
    before = read(ctx.left) if ctx.left is not None else None
    wood = "dead" if dead else "wood"
    points = _points(tree)

    carried = {}                                        # lengths a limb carries, itself and what grows from it
    for limb in sorted(tree.limbs, key=lambda l: -l["id"]):
        carried[limb["id"]] = carried.get(limb["id"], 0) + len(limb["wood"])
        if limb["on"]:
            carried[limb["on"]] = carried.get(limb["on"], 0) + carried[limb["id"]]

    # the trunk, thick at the foot and thinner to the head, with the root flaring into the ground.
    # A plant new since the last visit is fresh all through.
    old_trunk = tree.trunk if dead else (min(tree.trunk, before.trunk) if before is not None else 0)
    foot_weight = max(6.0, min(18.0, 6.0 + tree.lengths() / 6.0))
    head_weight = max(4.0, foot_weight * 0.6)
    steps = max(1, tree.trunk) * 3
    for i in range(steps):
        h0, h1 = i * LENGTH / 3.0, (i + 1) * LENGTH / 3.0
        if h1 > tree.trunk * LENGTH + 1e-9:
            break
        weight = foot_weight + (head_weight - foot_weight) * (i / float(steps))
        pen.line(_trunk_x(tree, h0), h0, _trunk_x(tree, h1), h1, weight,
                 wood if h1 <= old_trunk * LENGTH + 1e-9 else "fresh")
    if tree.trunk:
        for side in (-1.0, 1.0):
            pen.line(0.0, 0.12, side * 0.16, 0.0, max(3.0, foot_weight * 0.45), wood if old_trunk else "fresh")
    top = (_trunk_x(tree, tree.trunk * LENGTH), tree.trunk * LENGTH)
    if tree.leader and not dead:
        pen.dot(top[0], top[1], 4.0, "fresh" if tree.trunk > old_trunk else wood)
    grown = tree.trunk - old_trunk

    for limb in _ordered(tree.limbs):
        run = points.get(limb["id"])
        if not run:
            continue
        was = before.limb(limb["id"]) if before is not None else None
        old = len(limb["wood"]) if dead else (min(len(limb["wood"]), len(was["wood"])) if was else 0)
        grown += len(limb["wood"]) - old
        foot = max(3.0, min(13.0, 3.0 + carried.get(limb["id"], 1) / 2.5))
        n = len(limb["wood"])
        for i in range(n):                          # tapering from the foot to the tip
            ink = wood if i < old else "fresh"
            weight = max(2.0, foot * (1.0 - 0.65 * i / float(max(1, n))))
            pen.line(run[i][0], run[i][1], run[i + 1][0], run[i + 1][1], weight, ink)
        end, prev = run[-1], run[-2] if len(run) > 1 else run[-1]
        if limb["tip"] == ">" and not dead:
            pen.dot(end[0], end[1], 3.5, "fresh" if len(limb["wood"]) > old else wood)
        elif limb["tip"] in ("|", "") and limb["wood"]:
            _cut(pen, prev, end, wood)
        for i, mark in enumerate(limb["wood"]):
            if mark not in "o*" and (i + 1) not in limb["fruit"]:
                continue
            a, b = run[i], run[i + 1]               # a spur stands out from the middle of its length, to one side
            mid = ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)
            dx, dy = b[0] - a[0], b[1] - a[1]
            norm = (dx * dx + dy * dy) ** 0.5 or 1.0
            side = 1.0 if (limb["id"] + i) % 2 else -1.0
            stub = (mid[0] - dy / norm * 0.11 * side, mid[1] + dx / norm * 0.11 * side)
            pen.line(mid[0], mid[1], stub[0], stub[1], 2.5, wood)
            fruit = limb["fruit"].get(i + 1)
            if fruit:
                _fruit(pen, stub, fruit, temper, dead)
            elif mark == "*" and not dead:
                _flower(pen, stub, temper, limb["id"] * 7 + i)
            else:
                pen.dot(stub[0], stub[1], 3.0, wood)

    _windfalls(pen, tree, temper, points, ctx, dead)
    pen.note(describe(body, seed, ctx))
    crop = tree.crop
    if crop and not dead:
        sunny = crop["sun"] / float(max(1, crop["days"])) / NORM_SUN if crop["days"] >= 20 else 1.0
        summer = "a sunny summer" if sunny >= 1.03 else "a dull summer" if sunny <= 0.96 else "an ordinary summer"
        pen.note("%d: %d set%s%s" % (crop["year"], crop["set"],
                                     ", %d dropped in june" % crop["dropped"] if crop["dropped"] else "",
                                     ", %s so far" % summer if crop["days"] >= 20 else ""))
    elif tree.last and not dead:
        pen.note("last crop, %d: %d fruit" % (tree.last[0], tree.last[1]))
    if grown > 0 and not dead:
        pen.note("since you left: %d length%s of wood" % (grown, "" if grown == 1 else "s"))


def _flower(pen, at, temper, n) -> None:
    """An open flower: five petals in the blossom's colour round a gold eye."""
    x, y = at
    edge = hands.mix(_hexed(temper.colour), "#7a4a58", 0.45)
    turn = (n * 23) % 72
    for k in range(5):
        a = math.radians(turn + k * 72)
        px, py = x + math.cos(a) * 0.045, y + math.sin(a) * 0.045
        pen.dot(px, py, 5.0, temper.colour)
        pen.dot(px, py, 5.0, edge, filled=False, weight=1.2)
    pen.dot(x, y, 2.8, "#d4a73a")


def _cut(pen, prev, end, ink) -> None:
    """Two short slanting strokes across an end that was cut."""
    dx, dy = end[0] - prev[0], end[1] - prev[1]
    norm = (dx * dx + dy * dy) ** 0.5 or 1.0
    ux, uy = dx / norm, dy / norm
    for back in (0.0, 0.09):
        cx, cy = end[0] - ux * back, end[1] - uy * back
        pen.line(cx - uy * 0.1 - ux * 0.04, cy + ux * 0.1 - uy * 0.04,
                 cx + uy * 0.1 + ux * 0.04, cy - ux * 0.1 + uy * 0.04, 2.0, ink)


def _fruit(pen, at, fruit, temper, dead) -> None:
    x, y = at
    stalk = 0.22 if temper.fruit == "cherry" else 0.08
    y -= stalk
    pen.line(at[0], at[1], x, y, 1.5, "dead" if dead else "wood")
    if not fruit["ripe"]:
        pen.dot(x, y, 6.5, "dead" if dead else hands.mix(_hexed(temper.skin), "#fbf8f1", 0.35), filled=False, weight=2.5)
        return
    said = fruit["said"]
    cm = hands.num({"c": said}, "c", temper.size, 1.0, 14.0)
    radius = 4.0 + 1.4 * cm
    skin = "dead" if dead else temper.skin
    if temper.fruit in ("pear", "quince"):
        pen.dot(x, y + 0.04, radius * 0.62, skin)
    pen.dot(x, y - 0.03, radius, skin)
    if dead:
        return
    if temper.cheek and "hardly flushed" not in said:
        pen.dot(x, y - 0.03, radius * (0.55 if "red cheek" in said else 0.35), temper.cheek)
    if temper.russet or "russet" in said:
        pen.dot(x, y - 0.03, radius + 2.5, "brown", filled=False, weight=1.5)
    if temper.fruit == "medlar":
        pen.dot(x, y - 0.03, radius * 0.4, "#4a3018", filled=False, weight=1.5)


def _hexed(ink) -> str:
    return ink if str(ink).startswith("#") else hands.mix(ink, ink, 0)


def _windfalls(pen, tree, temper, points, ctx, dead) -> None:
    if not tree.grass:
        return
    xs = [p[0] for run in points.values() for p in run] or [-0.5, 0.5]
    lo, hi = min(xs + [-0.4]), max(xs + [0.4])
    last = min(60, 14 + 10 * temper.keeps)
    for i, (when, whence, said) in enumerate(tree.grass):
        x = lo + (hi - lo) * ((0.17 + i * 0.6180339887) % 1.0)
        unripe = said.startswith("unripe")
        lain = (ctx.date - when).days / float(12 if unripe else last)
        ink = "dead" if dead else hands.mix(_hexed(temper.skin), "#7a5a3a", max(0.0, min(0.85, lain - 0.3)))
        cm = hands.num({"c": said}, "c", temper.size * 0.8, 1.0, 14.0) if not unripe else 2.0
        pen.dot(x, 0.03 + 0.012 * cm, 2.5 + 0.7 * cm, ink, filled=not unripe, weight=2.0)

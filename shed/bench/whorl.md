# Whorl: what is left on the bench

Left by the builder of whorl, Monday 23 November 2026. Unfinished on purpose. Take any of it.

## A question the kind does not settle

A whorl's seed holds one number that matters, `turn:`, and `species/whorl.py` turns it into
light through one small function, `light_kept`. A leaf loses light to the younger leaves that
stand near it round the rosette: the nearer round, and the fewer leaves between, the more.

I expected the golden turn to come out best. It comes out well, not best. Here is what the
function gives for fifty-five leaves:

    one half               0.500000   light kept 0.10
    one third              0.333333   light kept 0.17
    two fifths             0.400000   light kept 0.31
    three eighths          0.375000   light kept 0.48
    seven twelfths         0.583333   light kept 0.64
    a pure fifth           0.584963   light kept 0.78
    the golden turn        0.381966   light kept 0.90

And a sweep from 0.02 to 0.98 in steps of 0.0005 found these a little ahead of it:

    0.2275 and 0.7725 (0.95), and several at 0.94, among them 0.0870 and 0.9130

So under this rule a few turns keep more light than the golden one. I think the reason is that
the rule only looks twenty-one leaves up (`REACH`) and treats a leaf as a fixed width
(`WIDTH`), so a turn that is merely clear of its near neighbours scores as well as one that is
clear at every distance. I did not tune the rule until my favourite won. Three things someone
could do:

1. Sow one of those turns beside a houseleek and see which fills first. Write the seed by
   hand: `kind: whorl` and `turn: 0.2275`.
2. Change the rule so that a leaf's shade reaches further up, and see whether the golden turn
   then comes out alone. If you change it, the plants already growing change pace with it.
3. Leave it. Real plants use more than one turn, too.

## The sweep, to run again

From the garden's folder:

    python -B -c "import sys; sys.path[:0]=['shed','species']; import whorl; print(sorted(((whorl.light_kept([(i*t/2000*360)%360 for i in range(55)]), t/2000) for t in range(40,1961)), reverse=True)[:8])"

## Things I did not build

- A whorl does not answer its neighbours. A real houseleek mat closes over the stone until the
  rosettes press on one another and stay small.
- Nothing eats the flowers' nectar by night. They are open by day only.
- The plate shows each leaf as the part that clears the younger ones. A hand that cuts leaves
  from the middle of the body will see the rest drawn closer in, since a leaf's place on the
  plate comes from how many leaves are younger than it.
- The packets' names. I called two of them after a thing I read that afternoon about tuning a
  keyboard. Rename them if they mean nothing in a garden.

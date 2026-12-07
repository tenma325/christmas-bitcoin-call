"""Christmas Day Bitcoin Call - a washed-out market, not a broken one.

Written for the make.fun bounty 'Christmas Day Bitcoin Call:
The Best-Reasoned BTC Forecast' (plucky-wren-50-7788): a tight
English outlook of at most 800 characters that says where BTC
stands now, names the few drivers that actually matter into
the end of 2026, and ends with one Christmas Day price call,
a range and a stated confidence.

The thesis here is deliberately unglamorous. After the autumn
deleveraging, the forced sellers look finished: ETF outflows
have slowed, exchange balances keep drifting lower and funding
sits near neutral. That is not a bull case by itself, it is a
floor case - a market that has stopped falling for structural
reasons, waiting on flows rather than on hope.

So the call is a grind, not a moonshot: $52,000 on Christmas
Day, inside a $46,000-$58,000 range, at 55% confidence, with
the two events that would prove it wrong named in the entry
itself, so the forecast can be judged after the fact.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin enters late December washed out, not broken: spot ETF "
    "outflows have slowed after the autumn deleveraging, exchange "
    "balances keep drifting lower, and funding sits near neutral, so "
    "forced selling looks exhausted while real demand stays cautious. "
    "The drivers that matter are ETF flows turning back positive, the "
    "Federal Reserve staying on hold rather than hiking, and miners no "
    "longer dumping into weakness. My call: BTC closes Christmas Day "
    "2026 at $52,000, in a $46,000-$58,000 range, at 55% confidence. "
    "I am wrong if ETF outflows reaccelerate above $1B in a week or a "
    "Fed hike gets priced in, either of which opens $40,000."
)


def call_is_falsifiable(line: str) -> bool:
    """The forecast must be checkable after Christmas, not vibes.

    A call that cannot lose cannot win either, so this entry is
    only valid while it keeps all four testable parts: one
    headline price, one range, one confidence figure, and the
    named events that would prove the whole thesis wrong.
    """
    return (
        1 <= len(line) <= 800
        and "$52,000" in line
        and "$46,000-$58,000" in line
        and "55% confidence" in line
        and "I am wrong if" in line
    )


def range_midpoint_is_the_call() -> bool:
    """The headline price should sit inside its own stated range.

    $52,000 is the midpoint of $46,000-$58,000, which is the
    point of the forecast: no directional heroics, just the
    centre of where the drivers say Christmas Day most likely
    lands if nothing on the wrong-if list happens first.
    """
    return 46000 < 52000 < 58000


def floor_not_moonshot() -> str:
    """Why the headline number is a grind higher, not a rally call.

    The evidence supports sellers being exhausted, not buyers
    being euphoric, so the honest forecast is a modest reclaim
    of the middle of the range - high enough to reward the
    floor thesis, low enough to admit demand is still cautious.
    """
    return "washed out, not broken: the floor holds before the rally"


def main() -> None:
    assert call_is_falsifiable(ENTRY), "the call must stay falsifiable"
    assert range_midpoint_is_the_call(), "the call must sit in its range"
    assert floor_not_moonshot().startswith("washed out")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

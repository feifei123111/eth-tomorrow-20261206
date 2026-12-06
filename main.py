#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.

The brief: one short ETH forecast for tomorrow - a clear price call,
the thesis behind it, and a concrete invalidation level. The judge
rewards the sharper argument (a specific mechanism, a checkable
invalidation), not the call that happens to land closest. At most
600 characters.

Price anchor at writing (2026-12-06 ~00:30 UTC), fetched live from
two sources that agree:
  - CoinGecko: ETH $1,337.30 (-5.60% 24h), BTC $43,228 (-4.24% 24h)
  - Coinbase:  ETH $1,337.02, BTC $43,249.39
  ETH is leading the selloff (down harder than BTC) with no bounce
  after breaking $1,400; BTC broke below $50,000 on Dec 4 and is
  still grinding lower toward $43k.

Candidates considered (round 1), judged on a single clear view, a
causal mechanism, and a precise checkable invalidation:
  - Call $1,380 (mild bounce): thesis "oversold bounce". Weak: no
    mechanism for a bounce - nothing has stopped the selling, and
    "oversold" is not a flow.
  - Call $1,300 (drift lower): thesis "follow BTC down". A view, but
    the mechanism is just correlation, and $1,300 is barely below
    spot - a call that is right by standing still.
  - Call $1,280 (continued selloff): thesis "ETH leads the selloff,
    down 5.6% vs BTC's 4.2%, with no bounce after breaking $1,400;
    momentum and liquidations are still feeding the drop while BTC
    grinds toward $43k". Invalidation: a daily close back above
    $1,400. PICKED: one committed direction, a mechanism (relative
    underperformance + liquidation momentum + BTC lead), a target
    ~4% below spot, and an invalidation a reader can check exactly.
  - Call $1,200 (capitulation): thesis "panic accelerates". The
    direction is committed, but the target is a guess at panic with
    no level or flow behind it, and it hedges on fear rather than
    arguing a mechanism.
"""

import os

ENTRY = (
    "Call: ETH $1,280 by tomorrow. Thesis: ETH is leading the selloff, "
    "down 5.6% in 24h vs BTC's 4.2%, with no bounce after breaking "
    "$1,400 \u2014 momentum and liquidations are still feeding the drop "
    "while BTC grinds toward $43k. Invalidation: a daily close back "
    "above $1,400."
)


def main():
    # One forecast, 1-600 characters per the kit gate; must carry a
    # price call, a thesis and a concrete invalidation level.
    if not 1 <= len(ENTRY) <= 600:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-600")
    if "$1,280" not in ENTRY or "$1,400" not in ENTRY:
        raise SystemExit("entry must state its price call and invalidation level")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry must be clean text")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

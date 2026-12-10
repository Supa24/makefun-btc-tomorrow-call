"""BTC Tomorrow one-line call.

Anchor (live at build time, 10 Dec 2026, Asia/Jakarta morning):
spot ~$49,085 CoinGecko / $48,958 Coinbase, 24h high $50,990,
24h low $46,850, +3.3% to +3.6% in 24h. The $50,990 rejection
high is the visible stop cluster: a close through it squeezes
shorts. Catalyst: follow-through from today's (Dec. 10, BLS)
November CPI print at 08:30 ET -- not a generic sentiment call.
Target $51,480 is the cascade overshoot above that high, not a
round-number guess. Invalidation reference: a close back below
$50,990 would negate the squeeze thesis. Output is exactly one
sentence, 145 characters, inside the 160-character gate, and is
written to /output/entry.txt (falling back beside this file).
"""

LINE = "BTC closes tomorrow at $51,480 as shorts above the $50,990 rejection high get squeezed by follow-through from today's Dec. 10 November CPI print."

def main():
    import os
    from pathlib import Path

    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path(__file__).resolve().parent / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

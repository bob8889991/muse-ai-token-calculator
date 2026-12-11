#!/usr/bin/env python3
"""Estimate yearly Muse token costs.

Usage:
    python3 calculator.py --weekly-b 1.62
    python3 calculator.py --chats 40 --coding 20 --deep 5

Task-size estimates (tokens): chat ~2M, coding session ~25M, deep agent run ~60M.
Official weekly allowances: Free 100M, Power ($20/mo) 500M, Maximum ($100/mo) 3B.
Top-up packs (one-time, invite code): 10B $7.99, 15B $10.99, 30B $16.99.
"""
import argparse, itertools

PLANS = [("Free", 0, 0.1), ("Power", 20, 0.5), ("Maximum", 100, 3.0)]  # name, $/mo, B/week
PACKS = [(30, 16.99), (15, 10.99), (10, 7.99)]  # B, $

def cheapest_packs(gap_b):
    """Cheapest pack combination covering gap_b billions (search up to 12 packs)."""
    if gap_b <= 0:
        return 0.0, []
    best = None
    max_n = int(gap_b // 10) + 3
    for counts in itertools.product(range(max_n + 1), repeat=3):
        total_b = sum(c * p[0] for c, p in zip(counts, PACKS))
        if total_b < gap_b:
            continue
        cost = sum(c * p[1] for c, p in zip(counts, PACKS))
        if best is None or cost < best[0]:
            best = (cost, [(c, p[0]) for c, p in zip(counts, PACKS) if c])
    return best

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--weekly-b", type=float, help="your usage in billions of tokens per week")
    ap.add_argument("--chats", type=int, default=0, help="chat tasks per week (~2M tokens each)")
    ap.add_argument("--coding", type=int, default=0, help="coding sessions per week (~25M each)")
    ap.add_argument("--deep", type=int, default=0, help="deep agent runs per week (~60M each)")
    a = ap.parse_args()
    weekly = a.weekly_b if a.weekly_b is not None else (a.chats * 2 + a.coding * 25 + a.deep * 60) / 1000
    print(f"Estimated usage: {weekly:.2f}B tokens/week ({weekly*52:.1f}B/year)\n")
    for name, monthly, allowance in PLANS:
        gap_year = max(0.0, weekly - allowance) * 52
        pack_cost, combo = cheapest_packs(gap_year)
        plan_cost = monthly * 12
        combo_s = " + ".join(f"{c}x{b}B" for c, b in combo) or "none"
        print(f"{name:8s} plan ${plan_cost:7.2f}/yr | overage gap {gap_year:6.1f}B/yr | "
              f"top-ups {combo_s} ${pack_cost:7.2f} | total ${plan_cost + pack_cost:8.2f}/yr")
    print("\nInteractive version: https://musetopup.shop/#calculator")

if __name__ == "__main__":
    main()

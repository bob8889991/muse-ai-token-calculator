# Muse AI Token Calculator

**[Free interactive calculator → musetopup.shop/#calculator](https://musetopup.shop/#calculator)** · [Plan and pack pricing compared](https://musetopup.shop/pricing)

How much does your Muse usage actually cost per year? The answer depends on one number most people never compute: billions of tokens per week. This repo contains the allowance table, the arithmetic, and a runnable script ([`calculator.py`](calculator.py)) so you can check the maths yourself instead of trusting a landing page.

## Official weekly allowances

| Plan | Price | Weekly allowance | Allowance per year | Effective $/1B at full use |
|---|---:|---:|---:|---:|
| Free | $0 | 100M | 5.2B | — |
| Power | $20/mo | 500M | 26B | ~$9.23 |
| Maximum | $100/mo | 3B | 156B | ~$7.69 |

Two things follow from the table. First, the free tier already covers light use: 100M a week is roughly 50 ordinary chats. Second, subscriptions only win if you consistently burn close to the cap. A Maximum subscriber using 1.6B a week pays for 156B a year and consumes about 84B — the unused half is the real price of the plan.

## Estimate your weekly burn

Per-task token costs vary, but these working estimates are close enough for budgeting:

| Task | Approx. tokens |
|---|---:|
| Ordinary chat exchange | ~2M |
| Coding session with file context | ~25M |
| Deep agent run (research, multi-step tools) | ~60M |

Example: 40 chats + 20 coding sessions + 5 deep runs a week = 80M + 500M + 300M = **880M/week**. That overflows Free by 780M and Power by 380M, but sits well inside Maximum.

## Run the calculator

```bash
python3 calculator.py --weekly-b 1.62
python3 calculator.py --chats 40 --coding 20 --deep 5
```

The script prices three strategies for a full year: stay on Free and top up the gap, subscribe to Power and top up the remainder, or subscribe to Maximum. Top-up packs are one-time invite-code refills (10B $7.99 · 15B $10.99 · 30B $16.99, no password required); the script searches for the cheapest pack combination that covers your annual gap, because three 30B packs beat nine 10B packs by a wide margin.

Worked example at 1.62B/week: annual usage 84.2B, free allowance covers 5.2B, gap ≈ 79B. The cheapest covering combination (2×30B + 2×10B) costs **$49.96/year**, versus $1,200/year for Maximum. Even at a steady 3B/week — the Maximum cap itself — the gap after the free allowance is about 151B, roughly $90–100 of top-up packs, still an order of magnitude below the subscription. Subscriptions buy convenience and predictable caps; they are rarely the cheapest way to buy raw tokens.

## When a subscription is still the right call

- You value zero bookkeeping over unit price.
- Your usage is spiky and you want the cap headroom without watching a balance.
- You need plan-gated features, not just tokens.

## Related

- [205 free Muse video prompts + 68 agent skills](https://musetopup.shop/resources)
- [Muse in Cursor / Claude Code: MCP setup](https://musetopup.shop/api)

This is an independent community resource maintained by MuseTopUp, not affiliated with, endorsed by, or sponsored by Meta. Allowance figures are the published plan limits at time of writing; verify current limits in the Muse app before budgeting.

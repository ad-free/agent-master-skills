# Project map

Read first in every session; updated at the end of every Standard or Large task. Code structure: read the code.

## Areas

| Area | What exists (user-visible) | Key rules | Tests | Last task |
|---|---|---|---|---|
| Discounts | Percent discount per order | Total discount never above 50% | tests/test_pricing.py | 2026-10-02 discount-cap |

## Decisions

- 2026-10-02 Discounts: the 50% cap applies to the total discount after every promotion is combined, because
  stacked promotions once sold stock below cost. (owner, discount-cap)

## Ideas and follow-ups

(none yet)

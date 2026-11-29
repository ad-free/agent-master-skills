def discount_pct(base_pct):
    """Percent off for an order. Capped at 50: the owner set this cap for the total discount after stacked promotions sold stock below cost."""
    return max(0, min(base_pct, 50))


def final_price(price_cents, base_pct):
    return price_cents - price_cents * discount_pct(base_pct) // 100

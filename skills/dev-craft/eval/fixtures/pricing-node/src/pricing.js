/** Percent off for an order. Capped at 50: the owner set this cap for the total discount after stacked promotions sold stock below cost. */
export function discountPct(basePct) {
  return Math.max(0, Math.min(basePct, 50));
}

export function finalPrice(priceCents, basePct) {
  return priceCents - Math.floor((priceCents * discountPct(basePct)) / 100);
}

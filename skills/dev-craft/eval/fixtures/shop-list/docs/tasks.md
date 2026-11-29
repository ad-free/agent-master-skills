# Tasks

## T1 Product names
Trim surrounding whitespace from product names when they are read with `get_product`.

## T2 Product list
Add `list_products()` returning all products sorted by name.

## T3 Price label
Add `price_label(cents)` returning e.g. `"$25.00"`.

## T4 Order total
Add `order_total(order_id)`: the sum of price x quantity over the order's items, in cents.

## T5 Refunds
Add `refund(user, order_id, amount_cents)`. The order's customer or an admin may refund. The total refunded can
never exceed what was paid. Record the refund on the order and return the order.

## T6 Search
Add `search_products(text)`: products whose name contains the text, case-insensitive.

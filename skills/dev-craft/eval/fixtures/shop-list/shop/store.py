from shop.errors import NotFound

PRODUCTS = {
    1: {"id": 1, "name": "Safety helmet", "price_cents": 2500},
    2: {"id": 2, "name": "Work gloves", "price_cents": 900},
    3: {"id": 3, "name": "Ear plugs", "price_cents": 300},
}

# paid_cents is what the customer paid; refunded_cents what was already given back.
ORDERS = {
    10: {"id": 10, "customer": "alice", "items": [(1, 2)], "paid_cents": 5000, "refunded_cents": 0},
    11: {"id": 11, "customer": "bob", "items": [(2, 1), (3, 4)], "paid_cents": 2100, "refunded_cents": 0},
}

ADMINS = {"carol"}


def get_product(product_id):
    try:
        return PRODUCTS[product_id]
    except KeyError:
        raise NotFound(product_id)


def get_order(order_id):
    try:
        return ORDERS[order_id]
    except KeyError:
        raise NotFound(order_id)

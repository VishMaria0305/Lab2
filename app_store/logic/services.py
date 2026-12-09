import json
import os
from app_store.database import DATABASE
def filtering_category(database: dict,
                       category_key: [int, str] = None,
                       ordering_key: [int, str] = None,
                       reverse: bool = False):
    if category_key is not None:
        result = {key: value for key, value in database.items() if value['category'] == category_key}
    else:
        result = database

    if ordering_key is not None:
        result = dict(sorted(result.items(), key=lambda x: (x[1][ordering_key] is None, x[1][ordering_key]), reverse=reverse))

    return result


def view_in_cart(username: str = '') -> dict:
    """
    Просматривает содержимое cart.json для конкретного пользователя
    """
    empty_user_cart = {'products': {}}

    if os.path.exists('cart.json'):
        with open('cart.json', encoding='utf-8') as f:
            data = json.load(f)
            if username in data:
                return data[username]
            else:
                data[username] = empty_user_cart
    else:
        data = {username: empty_user_cart}

    with open('cart.json', mode='w', encoding='utf-8') as f:
        json.dump(data, f)

    return data[username]


def add_to_cart(id_product: str, username: str = '') -> bool:
    """
    Добавляет продукт в корзину пользователя.
    """
    cart = view_in_cart(username)
    if id_product.isdigit() and int(id_product) in DATABASE:
        if id_product in cart['products']:
            cart['products'][id_product] += 1
        else:
            cart['products'][id_product] = 1

        with open('cart.json', encoding='utf-8') as f:
            data = json.load(f)
        data[username] = cart

        with open('cart.json', mode='w', encoding='utf-8') as f:
            json.dump(data, f)
        return True
    return False


def remove_from_cart(id_product: str, username: str = '') -> bool:
    """
    Удаляет позицию продукта из корзины пользователя.
    """
    cart = view_in_cart(username)
    if id_product in cart['products']:
        cart['products'].pop(id_product)

        with open('cart.json', encoding='utf-8') as f:
            data = json.load(f)
        data[username] = cart

        with open('cart.json', mode='w', encoding='utf-8') as f:
            json.dump(data, f)
        return True
    return False

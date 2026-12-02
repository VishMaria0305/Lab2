import json
import os
from app_store.database import DATABASE
def filtering_category(database: dict,
                       category_key: [int, str] = None,
                       ordering_key: [int, str] = None,
                       reverse: bool = False):
    if category_key is not None:
        result = [data for data in database.values() if data['category'] == category_key]
    else:
        result = list(database.values())

    if ordering_key is not None:
        result.sort(key=lambda x: (x[ordering_key] is None, x[ordering_key]), reverse=reverse)

    return result



def view_in_cart() -> dict:
    """
    Просматривает содержимое cart.json
    :return: Содержимое 'cart.json'
    """
    if os.path.exists('cart.json'):
        ...
    cart = {'products': {}}
    with open('cart.json', mode='w', encoding='utf-8') as f:
        json.dump(cart, f)

    return cart


def add_to_cart(id_product: str) -> bool:
    """
    Добавляет продукт в корзину. Если в корзине нет данного продукта, то добавляет его с количеством равное 1.
    Если в корзине есть такой продукт, то добавляет количеству данного продукта + 1.
    """
    cart = view_in_cart()
    if id_product.isdigit() and int(id_product) in DATABASE:
        if id_product in cart['products']:
            cart['products'][id_product] += 1
        else:
            cart['products'][id_product] = 1
        with open('cart.json', mode='w', encoding='utf-8') as f:
            json.dump(cart, f)
        return True
    return False


def remove_from_cart(id_product: str) -> bool:
    """
    Удаляет позицию продукта из корзины.
    """
    cart = view_in_cart()
    if id_product in cart['products']:
        cart['products'].pop(id_product)
        with open('cart.json', mode='w', encoding='utf-8') as f:
            json.dump(cart, f)
        return True
    return False

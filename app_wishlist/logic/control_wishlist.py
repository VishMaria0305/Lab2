import json
import os
from app_store.database import DATABASE



def view_in_wishlist(username: str = '') -> dict:
    """
    Просматривает содержимое wishlist.json или создает его, если файл не существует.
    """
    if os.path.exists('wishlist.json'):
        with open('wishlist.json', encoding='utf-8') as f:
            wishlist = json.load(f)
            if username not in wishlist:
                wishlist[username] = {'products': []}
                with open('wishlist.json', mode='w', encoding='utf-8') as f:
                    json.dump(wishlist, f)
    else:
        wishlist = {username: {'products': []}}
        with open('wishlist.json', mode='w', encoding='utf-8') as f:
            json.dump(wishlist, f)

    return wishlist


def add_to_wishlist(id_product: str, username: str = '') -> bool:
    """
    Добавляет продукт в избранное, если его там еще нет.
    """
    wishlist = view_in_wishlist(username)

    if (id_product in DATABASE or (id_product.isdigit() and int(id_product) in DATABASE)) and id_product not in \
            wishlist[username]['products']:
        wishlist[username]['products'].append(id_product)
        with open('wishlist.json', mode='w', encoding='utf-8') as f:
            json.dump(wishlist, f)
        return True

    return False


def remove_from_wishlist(id_product: str, username: str = '') -> bool:
    """
    Удаляет продукт из избранного, если он там есть.
    """
    wishlist = view_in_wishlist(username)

    if id_product in wishlist[username]['products']:
        wishlist[username]['products'].remove(id_product)
        with open('wishlist.json', mode='w', encoding='utf-8') as f:
            json.dump(wishlist, f)
        return True

    return False

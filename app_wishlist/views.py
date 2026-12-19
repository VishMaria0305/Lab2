from django.shortcuts import render, redirect
from django.contrib.auth import get_user
from django.http import JsonResponse
from app_wishlist.logic.control_wishlist import view_in_wishlist, add_to_wishlist, remove_from_wishlist
from app_store.database import DATABASE


def wishlist_view(request):
    if request.method == "GET":
        current_user = get_user(request).username
        if not current_user:
            return redirect('app_login:login_view')

        data = view_in_wishlist(current_user)[current_user]
        products = []
        for product_id in data['products']:
            if product_id in DATABASE:
                product = DATABASE[product_id].copy()
                product['id'] = product_id
                products.append(product)
            elif product_id.isdigit() and int(product_id) in DATABASE:
                product = DATABASE[int(product_id)].copy()
                product['id'] = product_id
                products.append(product)

        return render(request, 'app_wishlist/wishlist.html', context={"products": products})


def wishlist_add_json(request, id_product: str):
    if request.method == "GET":
        current_user = get_user(request).username
        if not current_user:
            return JsonResponse({"answer": "Пользователь не авторизован"}, status=404)
        result = add_to_wishlist(id_product, current_user)
        if result:
            return JsonResponse({"answer": "Продукт успешно добавлен в избранное"},
                                json_dumps_params={'ensure_ascii': False})
        else:
            return JsonResponse({"answer": "Неудачное добавление в избранное"},
                                status=404,
                                json_dumps_params={'ensure_ascii': False})


def wishlist_del_json(request, id_product: str):
    if request.method == "GET":
        current_user = get_user(request).username
        if not current_user:
            return JsonResponse({"answer": "Пользователь не авторизован"}, status=404)
        result = remove_from_wishlist(id_product, current_user)
        if result:
            return JsonResponse({"answer": "Продукт успешно удалён из избранного"},
                                json_dumps_params={'ensure_ascii': False})
        else:
            return JsonResponse({"answer": "Неудачное удаление из избранного"},
                                status=404,
                                json_dumps_params={'ensure_ascii': False})


def wishlist_json(request):
    if request.method == "GET":
        current_user = get_user(request).username
        if not current_user:
            return JsonResponse({"answer": "Пользователь не авторизован"}, status=404)
        data = view_in_wishlist(current_user)[current_user]
        return JsonResponse(data, json_dumps_params={'ensure_ascii': False})


def wishlist_remove_view(request, id_product):
    if request.method == "GET":
        current_user = get_user(request).username
        if not current_user:
            return redirect('app_login:login_view')
        remove_from_wishlist(id_product, current_user)
        return redirect('app_wishlist:wishlist_view')

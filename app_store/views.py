from django.contrib.auth import get_user
from django.contrib.auth.decorators import login_required
from .logic.services import filtering_category, view_in_cart, add_to_cart, remove_from_cart
from django.http import JsonResponse, HttpResponseNotFound, HttpResponse
from django.shortcuts import render, redirect
from .database import DATABASE



def products_view(request):
    if request.method == "GET":
        id_product = request.GET.get('id')
        if id_product:
            if id_product.isdigit() and int(id_product) in DATABASE:
                return JsonResponse(DATABASE[int(id_product)], json_dumps_params={'ensure_ascii': False, 'indent': 4})
            return HttpResponseNotFound("Данного продукта нет в базе данных")

        category_key = request.GET.get("category")
        ordering_key = request.GET.get("ordering")
        if ordering_key:
            if request.GET.get("reverse") and request.GET.get("reverse").lower() == 'true':
                data = filtering_category(DATABASE, category_key, ordering_key, True)
            else:
                data = filtering_category(DATABASE, category_key, ordering_key)
        else:
            data = filtering_category(DATABASE, category_key)

        return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False, 'indent': 4})



def shop_view(request):
    if request.method == "GET":
        # Обработка фильтрации из параметров запроса
        category_key = request.GET.get("category")
        if ordering_key := request.GET.get("ordering"):
            if request.GET.get("reverse") in ('true', 'True'):
                data = filtering_category(DATABASE, category_key, ordering_key, True)
            else:
                data = filtering_category(DATABASE, category_key, ordering_key)
        else:
            data = filtering_category(DATABASE, category_key)
        return render(request, 'app_store/shop.html', context={"products": data, "category": category_key})





def products_page_view(request, page):
    if request.method == "GET":
        if isinstance(page, str):
            for id_product, data in DATABASE.items():
                if data['html'] == page:
                    data_copy = data.copy()
                    data_copy['id'] = id_product
                    return render(request, 'app_store/product.html', context={'product': data_copy})
        elif isinstance(page, int):
            data = DATABASE.get(page)
            if data:
                data_copy = data.copy()
                data_copy['id'] = page
                return render(request, 'app_store/product.html', context={'product': data_copy})
        return HttpResponse(status=404)



@login_required(login_url='/login/')
def cart_view(request):
    if request.method == "GET":
        username = get_user(request).username
        data = view_in_cart(username)
        if request.GET.get('format') == 'json':
            return JsonResponse(data, json_dumps_params={'ensure_ascii': False,
                                                         'indent': 4})
        products = []
        for product_id, quantity in data['products'].items():
            product = DATABASE[int(product_id)].copy()
            product["id"] = product_id
            product["quantity"] = quantity
            product["price_total"] = f"{quantity * product['price_after']:.2f}"
            products.append(product)

        return render(request, "app_store/cart.html", context={"products": products})


@login_required(login_url='/login/')
def cart_add_view(request, id_product):
    if request.method == "GET":
        username = get_user(request).username
        result = add_to_cart(id_product, username)
        if result:
            return redirect("app_store:shop_view")
        return JsonResponse({"answer": "Неудачное добавление в корзину"},
                            status=404,
                            json_dumps_params={'ensure_ascii': False})


@login_required(login_url='/login/')
def cart_del_view(request, id_product):
    if request.method == "GET":
        username = get_user(request).username
        result = remove_from_cart(id_product, username)
        if result:
            return redirect("app_store:cart_view")
        return JsonResponse({"answer": "Неудачное удаление из корзины"},
                            status=404,
                            json_dumps_params={'ensure_ascii': False})



def coupon_check_view(request, name_coupon):
    DATA_COUPON = {
        "coupon": {
            "discount": 10,
            "is_valid": True},
        "coupon_old": {
            "discount": 20,
            "is_valid": False},
    }
    if request.method == "GET":
        if name_coupon in DATA_COUPON:
            return JsonResponse(DATA_COUPON[name_coupon])
        return HttpResponseNotFound("Неверный купон")


def delivery_estimate_view(request):
    DATA_PRICE = {
        "Россия": {
            "Москва": {"price": 80},
            "Санкт-Петербург": {"price": 80},
            "fix_price": 100,
        },
    }
    if request.method == "GET":
        data = request.GET
        country = data.get('country')
        city = data.get('city')
        if country in DATA_PRICE:
            if city in DATA_PRICE[country]:
                return JsonResponse(DATA_PRICE[country][city])
            return JsonResponse({"price": DATA_PRICE[country]["fix_price"]})
        return HttpResponseNotFound("Неверные данные")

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



def cart_view(request):
    if request.method == "GET":
        data = view_in_cart()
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


def cart_add_view(request, id_product):
    if request.method == "GET":
        result = add_to_cart(id_product)
        if result:
            return redirect("app_store:shop_view")
        return JsonResponse({"answer": "Неудачное добавление в корзину"},
                            status=404,
                            json_dumps_params={'ensure_ascii': False})


def cart_del_view(request, id_product):
    if request.method == "GET":
        result = remove_from_cart(id_product)
        if result:
            return redirect("app_store:cart_view")
        return JsonResponse({"answer": "Неудачное удаление из корзины"},
                            status=404,
                            json_dumps_params={'ensure_ascii': False})

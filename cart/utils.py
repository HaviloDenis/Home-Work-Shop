import flask
from shop.models import Product

def sum_product(cookies):

    list_product = []
    cookies = cookies.replace('||', '|')[1:-1]
    list_product_id = cookies.split('|')

    for id in list_product_id:
        product = Product.query.get(ident= id)
        list_product.append(product)
        
    print(list_product)

    return flask.redirect('/cart')

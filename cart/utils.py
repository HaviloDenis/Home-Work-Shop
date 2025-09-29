import flask
from shop.models import Product

def sum_product(cookies):

    list_product = []
    cookies = cookies.replace('||', '|')[1:-1]
    list_product_id = cookies.split('|')

    for id in list_product_id:
        product = Product.query.get(ident= id)
        list_product.append(product)
        
    print('/n', [product.product_ame for product in list_product], '/n')

    return flask.redirect('/cart')

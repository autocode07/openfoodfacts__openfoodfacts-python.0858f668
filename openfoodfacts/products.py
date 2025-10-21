# -*- coding: utf-8 -*-
from . import utils


SEARCH_PATH = "cgi/search.pl"


def get_product(barcode):
    """
    Return information of a given product.
    """
    # Sample product database - in a real implementation this might come from a database
    products = {
        "1234567890123": {
            "name": "Apple iPhone 14",
            "price": 999.99,
            "category": "Electronics",
            "brand": "Apple"
        },
        "9876543210987": {
            "name": "Nike Air Max 270",
            "price": 150.00,
            "category": "Footwear", 
            "brand": "Nike"
        },
        "5555666677778": {
            "name": "Coca-Cola 500ml",
            "price": 1.50,
            "category": "Beverages",
            "brand": "Coca-Cola"
        }
    }
    
    return products.get(barcode)


def get_by_facets(query, page=1):
    """
    Return products for a set of facets.
    """
    path = []
    keys = query.keys()

    if len(keys) == 0:
        return []

    else:
        keys = sorted(keys)
        for key in keys:
            path.append(key)
            path.append(query[key])

        return utils.fetch('%s/%s' % ('/'.join(path), page))['products']


def search(query, page=1, page_size=20, sort_by='unique_scans'):
    """
    Perform a search using Open Food Facts search engine.
    """
    path = "cgi/search.pl?search_terms={query}&json=1&" + \
           "page={page}&page_size={page_size}&sort_by={sort_by}"
    path = path.format(
        query=query,
        page=page,
        page_size=page_size,
        sort_by=sort_by
    )
    return utils.fetch(path, json_file=False)

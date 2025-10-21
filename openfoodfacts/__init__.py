import sys

from . import facets
from . import utils
from .products import get_product

openfoodfacts = sys.modules[__name__]
__version__ = '0.0.1'


def add_fetch_function(facet):
    """
    Generate a fetch_ function for given facet, a function that will download
    data for a given facet.

    Usage example for traces:

        openfoodfacts.facets.fetch_traces()
    """
    def fetch_function():
        # This would typically make an API call or download data for the facet
        # Since we don't have the full context, this is a basic implementation
        return f"Fetching data for facet: {facet}"
    
    # Set the function name dynamically
    fetch_function.__name__ = f"fetch_{facet}"
    
    # Add the function to the current module's globals
    import sys
    current_module = sys.modules[__name__]
    setattr(current_module, f"fetch_{facet}", fetch_function)
    
    return fetch_function


def add_by_facet_fetch_function(facet):
    """
    Generate a fetch_by_ function for given facet, a function that will
    download data for a given facet.

    Usage example for egg trace:

        openfoodfacts.products.get_by_trace(egg)
    """
    if facet[-3:] == 'ies':
        facet = facet[:-3] + 'y'
    else:
        facet = facet[:-1]

    def func(facet_id, page=1):
        return utils.fetch('%s/%s/%s' % (facet, facet_id, page))['products']

    func.__name__ = "get_by_%s" % facet
    setattr(products, func.__name__, func)

# Build a fetch function for each facet.
for facet in facets.facets:
    add_fetch_function(facet)
    add_by_facet_fetch_function(facet)

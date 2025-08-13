from .start import register_start_handlers
from .search import register_search_handlers
from .categories import register_categories_handlers
from .daily_deals import register_daily_deals_handlers


def register_handlers(dp):
    register_start_handlers(dp)
    register_search_handlers(dp)
    register_categories_handlers(dp)
    register_daily_deals_handlers(dp)
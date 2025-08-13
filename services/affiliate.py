from config import ALIEXPRESS_TRACKING_ID


def generate_affiliate_link(product_url):
    """Generate affiliate link with tracking ID"""
    base_url = "https://s.click.aliexpress.com/e/_"
    return f"{base_url}{ALIEXPRESS_TRACKING_ID}?url={product_url}"
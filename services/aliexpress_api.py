import logging
import requests
from config import ALIEXPRESS_API_KEY


async def search_products(query, limit=5):
    """Search products on AliExpress by query"""
    try:
       
        mock_products = [
            {
                "productId": "1000001",
                "productTitle": "ساعة ذكية متطورة مع شاشة لمس",
                "productUrl": "https://www.aliexpress.com/item/1000001.html",
                "imageUrl": "https://example.com/smartwatch.jpg",
                "originalPrice": "$120.00",
                "salePrice": "$79.99",
                "discount": "33%",
                "evaluateScore": "4.7"
            },
            {
                "productId": "1000002",
                "productTitle": "هاتف ذكي بمواصفات عالية",
                "productUrl": "https://www.aliexpress.com/item/1000002.html",
                "imageUrl": "https://example.com/smartphone.jpg",
                "originalPrice": "$299.00",
                "salePrice": "$249.99",
                "discount": "16%",
                "evaluateScore": "4.5"
            }
        ]
        return mock_products[:limit]
        
    except Exception as e:
        logging.error(f"AliExpress API error: {e}")
        return None


async def get_category_products(category, limit=5):
    """Get products by category"""
    try:
        mock_products = {
            "Electronics": [
                {
                    "productId": "2000001",
                    "productTitle": "سماعات لاسلكية بلوتوث",
                    "productUrl": "https://www.aliexpress.com/item/2000001.html",
                    "imageUrl": "https://example.com/headphones.jpg",
                    "originalPrice": "$59.99",
                    "salePrice": "$39.99",
                    "discount": "33%",
                    "evaluateScore": "4.8"
                }
            ],
            "Clothing": [
                {
                    "productId": "3000001",
                    "productTitle": "تيشرت رجالي قطني",
                    "productUrl": "https://www.aliexpress.com/item/3000001.html",
                    "imageUrl": "https://example.com/tshirt.jpg",
                    "originalPrice": "$25.00",
                    "salePrice": "$15.99",
                    "discount": "36%",
                    "evaluateScore": "4.6"
                }
            ],
            "Watches": [
                {
                    "productId": "4000001",
                    "productTitle": "ساعة رياضية مقاومة للماء",
                    "productUrl": "https://www.aliexpress.com/item/4000001.html",
                    "imageUrl": "https://example.com/sportwatch.jpg",
                    "originalPrice": "$89.99",
                    "salePrice": "$59.99",
                    "discount": "33%",
                    "evaluateScore": "4.7"
                }
            ]
        }
        return mock_products.get(category, [])[:limit]
        
    except Exception as e:
        logging.error(f"AliExpress API error: {e}")
        return None


async def get_daily_deals(limit=5):
    """Get daily flash deals"""
    try:
        mock_deals = [
            {
                "productId": "5000001",
                "productTitle": "عرض خاص! حقيبة ظهر متعددة الاستخدامات",
                "productUrl": "https://www.aliexpress.com/item/5000001.html",
                "imageUrl": "https://example.com/backpack.jpg",
                "originalPrice": "$49.99",
                "salePrice": "$29.99",
                "discount": "40%",
                "timeLeft": "12:34:56",
                "evaluateScore": "4.9"
            },
            {
                "productId": "5000002",
                "productTitle": "عرض اليوم: شاحن لاسلكي سريع",
                "productUrl": "https://www.aliexpress.com/item/5000002.html",
                "imageUrl": "https://example.com/wireless-charger.jpg",
                "originalPrice": "$35.00",
                "salePrice": "$19.99",
                "discount": "43%",
                "timeLeft": "05:12:33",
                "evaluateScore": "4.7"
            }
        ]
        return mock_deals[:limit]
        
    except Exception as e:
        logging.error(f"AliExpress API error: {e}")
        return None
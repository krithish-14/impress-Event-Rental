"""Starter catalogue for Impress Signature Seating sub-brand."""

SIGNATURE_SEATING_BRAND = {
    "slug": "impress-signature-seating",
    "name": "Impress Signature Seating",
    "short_name": "Signature Seating",
    "tagline": (
        "Bring character to your event with seating that stands out. Explore our collection of "
        "distinctive sofas, diwans and chairs, available for rent across a variety of occasions."
    ),
    "description": (
        "Bring character to your event with seating that stands out. Explore our collection of "
        "distinctive sofas, diwans and chairs, available for rent across a variety of occasions."
    ),
    "logo_url": "/static/images/brands/signature-seating.png",
    "is_active": True,
    "is_primary": False,
    "sort_order": 2,
}

# Collections — products are loaded from static/images/signature-seating/products/
SIGNATURE_SEATING_COLLECTIONS = [
    {
        "slug": "ss-sofa",
        "name": "Sofa",
        "nav_label": "Sofa",
        "subtitle": "Sofa",
        "description": (
            "A dedicated sofa range for stage arrangements, guest areas and lounge settings."
        ),
        "icon": "fa-solid fa-couch",
        "sort_order": 1,
        "featured_on_home": False,
        "image_url": "/static/images/signature-seating/sofa.webp",
        "products_folder": "sofa",
    },
    {
        "slug": "ss-diwan",
        "name": "Diwan",
        "nav_label": "Diwan",
        "subtitle": "Diwan",
        "description": (
            "A dedicated diwan range for stage arrangements, guest areas and lounge settings."
        ),
        "icon": "fa-solid fa-bed",
        "sort_order": 2,
        "featured_on_home": False,
        "image_url": "/static/images/signature-seating/diwan.webp",
        "products_folder": "diwan",
    },
    {
        "slug": "ss-chairs",
        "name": "Chairs",
        "nav_label": "Chairs",
        "subtitle": "Chairs",
        "description": (
            "A dedicated chair range for stage arrangements, guest areas and lounge settings."
        ),
        "icon": "fa-solid fa-chair",
        "sort_order": 3,
        "featured_on_home": False,
        "image_url": "/static/images/signature-seating/chair.webp",
        "products_folder": "chairs",
    },
]

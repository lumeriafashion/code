import reflex as rx
import os
import json
import random
from typing import TypedDict

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


# ── Typed dicts ────────────────────────────────────────────────────────────────

class WeatherData(TypedDict):
    temperature: float
    humidity: int
    condition: str
    wind_speed: float
    uv_index: int
    season: str
    description: str


class OutfitItem(TypedDict):
    category: str       # top, bottom, footwear, watch, bag, eyewear, accessories, outerwear, jewelry
    name: str
    brand: str
    price: float
    image: str
    color: str
    material: str
    rating: float
    reason: str
    product_id: str
    available: bool
    delivery_days: int
    discount: int


class OutfitRecommendation(TypedDict):
    id: str
    title: str
    items: list[OutfitItem]
    total_price: float
    savings: float
    match_score: int
    match_explanation: str
    color_harmony: str
    style_notes: str
    tier: str           # budget / mid / premium / luxury


# ── Mock weather engine ────────────────────────────────────────────────────────

CITY_WEATHER: dict[str, dict] = {
    "goa": {"temperature": 32, "humidity": 85, "condition": "Humid", "wind_speed": 18, "uv_index": 9, "season": "Summer", "description": "Hot & tropical — perfect beach weather"},
    "hyderabad": {"temperature": 36, "humidity": 45, "condition": "Hot", "wind_speed": 12, "uv_index": 8, "season": "Summer", "description": "Dry heat — warm & sunny"},
    "manali": {"temperature": 8, "humidity": 60, "condition": "Cold", "wind_speed": 22, "uv_index": 4, "season": "Winter", "description": "Cool mountain air — layering essential"},
    "mumbai": {"temperature": 30, "humidity": 78, "condition": "Humid", "wind_speed": 20, "uv_index": 7, "season": "Monsoon", "description": "Warm & humid — light breathable fabrics"},
    "delhi": {"temperature": 38, "humidity": 30, "condition": "Hot", "wind_speed": 10, "uv_index": 9, "season": "Summer", "description": "Intense heat — stay cool & covered"},
    "bangalore": {"temperature": 26, "humidity": 55, "condition": "Cloudy", "wind_speed": 15, "uv_index": 6, "season": "Monsoon", "description": "Pleasant & mild — versatile layers"},
    "paris": {"temperature": 18, "humidity": 65, "condition": "Cloudy", "wind_speed": 14, "uv_index": 4, "season": "Autumn", "description": "Cool Parisian autumn — chic layering"},
    "dubai": {"temperature": 40, "humidity": 50, "condition": "Hot", "wind_speed": 8, "uv_index": 10, "season": "Summer", "description": "Extreme heat — lightweight & breathable"},
    "tokyo": {"temperature": 22, "humidity": 60, "condition": "Sunny", "wind_speed": 12, "uv_index": 5, "season": "Spring", "description": "Spring bloom — fresh & layered"},
    "london": {"temperature": 14, "humidity": 75, "condition": "Rainy", "wind_speed": 18, "uv_index": 3, "season": "Autumn", "description": "Cool & drizzly — rainproof layers essential"},
    "new york": {"temperature": 16, "humidity": 55, "condition": "Windy", "wind_speed": 28, "uv_index": 5, "season": "Autumn", "description": "Brisk NYC autumn — wind-proof & stylish"},
}

# ── Outfit catalog (product pool) ─────────────────────────────────────────────

OUTFIT_CATALOG: list[dict] = [
    # Tops
    {"id": "ot1", "category": "top", "name": "Linen Breezy Shirt", "brand": "Maison Lumiere", "price": 420, "image": "https://images.unsplash.com/photo-1603252109303-2751441dd157?w=600&q=80", "color": "White", "material": "Linen", "rating": 4.7, "tags": ["hot", "humid", "beach", "vacation", "casual"], "discount": 0},
    {"id": "ot2", "category": "top", "name": "Silk Blouse", "brand": "Atelier Noir", "price": 890, "image": "https://images.unsplash.com/photo-1614251056798-0a63eda2bb25?w=600&q=80", "color": "Ivory", "material": "Silk", "rating": 4.9, "tags": ["office", "formal", "luxury", "elegant"], "discount": 0},
    {"id": "ot3", "category": "top", "name": "Thermal Merino Base Layer", "brand": "Filo D'Oro", "price": 560, "image": "https://images.unsplash.com/photo-1620799140188-3b2a02fd9a77?w=600&q=80", "color": "Oatmeal", "material": "Merino Wool", "rating": 4.8, "tags": ["cold", "winter", "layering", "travel"], "discount": 10},
    {"id": "ot4", "category": "top", "name": "Cotton Oversized Tee", "brand": "Lumeria Studio", "price": 240, "image": "https://images.unsplash.com/photo-1523381210434-271e8be1f52b?w=600&q=80", "color": "Black", "material": "Organic Cotton", "rating": 4.5, "tags": ["casual", "streetwear", "everyday", "gym"], "discount": 0},
    {"id": "ot5", "category": "top", "name": "Embroidered Kurta", "brand": "Anita Dongre", "price": 680, "image": "https://images.unsplash.com/photo-1624623278313-a930126a11c3?w=600&q=80", "color": "Ivory", "material": "Cotton", "rating": 4.8, "tags": ["ethnic", "traditional", "festival", "wedding"], "discount": 5},
    {"id": "ot6", "category": "top", "name": "Cashmere Polo", "brand": "Filo D'Oro", "price": 1240, "image": "https://images.unsplash.com/photo-1626497764746-6dc36546b388?w=600&q=80", "color": "Navy", "material": "Cashmere", "rating": 4.9, "tags": ["luxury", "old money", "business", "smart casual"], "discount": 0},

    # Bottoms
    {"id": "ob1", "category": "bottom", "name": "Cotton Linen Shorts", "brand": "Lumeria Studio", "price": 320, "image": "https://images.unsplash.com/photo-1591195853828-11db59a44f43?w=600&q=80", "color": "Sand", "material": "Linen Cotton", "rating": 4.6, "tags": ["hot", "beach", "vacation", "casual"], "discount": 0},
    {"id": "ob2", "category": "bottom", "name": "Tailored Wool Trousers", "brand": "Domus Sartoria", "price": 1280, "image": "https://images.unsplash.com/photo-1624378439575-d8705ad7ae80?w=600&q=80", "color": "Charcoal", "material": "Wool", "rating": 4.8, "tags": ["office", "formal", "business", "smart casual"], "discount": 0},
    {"id": "ob3", "category": "bottom", "name": "Slim Fit Dark Jeans", "brand": "Atelier Noir", "price": 580, "image": "https://images.unsplash.com/photo-1542272604-787c3835535d?w=600&q=80", "color": "Indigo", "material": "Denim", "rating": 4.5, "tags": ["casual", "streetwear", "date", "travel"], "discount": 15},
    {"id": "ob4", "category": "bottom", "name": "Pleated Midi Skirt", "brand": "Atelier Noir", "price": 680, "image": "https://images.unsplash.com/photo-1551163943-3f6a855d1153?w=600&q=80", "color": "Bone", "material": "Crepe", "rating": 4.7, "tags": ["feminine", "office", "date", "elegant"], "discount": 0},
    {"id": "ob5", "category": "bottom", "name": "Cargo Joggers", "brand": "Lumeria Studio", "price": 380, "image": "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=600&q=80", "color": "Olive", "material": "Cotton Twill", "rating": 4.4, "tags": ["gym", "streetwear", "casual", "athleisure"], "discount": 0},
    {"id": "ob6", "category": "bottom", "name": "Wide Leg Silk Trousers", "brand": "Maison Lumiere", "price": 1450, "image": "https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=600&q=80", "color": "Champagne", "material": "Silk", "rating": 4.9, "tags": ["luxury", "evening", "party", "formal dinner"], "discount": 0},

    # Footwear
    {"id": "of1", "category": "footwear", "name": "Leather Sandals", "brand": "Calzature Roma", "price": 580, "image": "https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=600&q=80", "color": "Tan", "material": "Leather", "rating": 4.6, "tags": ["hot", "beach", "vacation", "casual"], "discount": 0},
    {"id": "of2", "category": "footwear", "name": "Oxford Brogues", "brand": "Pelletteria Milano", "price": 1680, "image": "https://images.unsplash.com/photo-1614252235316-8c857d38b5f4?w=600&q=80", "color": "Dark Brown", "material": "Full-grain Leather", "rating": 4.9, "tags": ["office", "formal", "business", "old money"], "discount": 0},
    {"id": "of3", "category": "footwear", "name": "Snow Boots", "brand": "Domus Sartoria", "price": 1290, "image": "https://images.unsplash.com/photo-1608256246200-53e635b5b65f?w=600&q=80", "color": "Chocolate", "material": "Suede & Shearling", "rating": 4.8, "tags": ["cold", "winter", "snow", "travel"], "discount": 0},
    {"id": "of4", "category": "footwear", "name": "White Minimalist Sneakers", "brand": "Lumeria Studio", "price": 480, "image": "https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=600&q=80", "color": "White", "material": "Leather", "rating": 4.7, "tags": ["casual", "streetwear", "everyday", "minimal"], "discount": 10},
    {"id": "of5", "category": "footwear", "name": "Block Heel Mules", "brand": "Calzature Roma", "price": 890, "image": "https://images.unsplash.com/photo-1574180566232-aaad1b5b8450?w=600&q=80", "color": "Nude", "material": "Suede", "rating": 4.8, "tags": ["elegant", "office", "date", "party"], "discount": 0},

    # Outerwear
    {"id": "oo1", "category": "outerwear", "name": "Cashmere Overcoat", "brand": "Atelier Noir", "price": 2450, "image": "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=600&q=80", "color": "Camel", "material": "Cashmere", "rating": 4.9, "tags": ["cold", "winter", "luxury", "old money", "business"], "discount": 0},
    {"id": "oo2", "category": "outerwear", "name": "Quilted Down Jacket", "brand": "Lumeria Studio", "price": 890, "image": "https://images.unsplash.com/photo-1548624313-0396c75e4b1a?w=600&q=80", "color": "Black", "material": "Down Fill", "rating": 4.7, "tags": ["cold", "winter", "travel", "casual"], "discount": 20},
    {"id": "oo3", "category": "outerwear", "name": "Lightweight Linen Blazer", "brand": "Domus Sartoria", "price": 1680, "image": "https://images.unsplash.com/photo-1591369822096-ffd140ec948f?w=600&q=80", "color": "Ecru", "material": "Linen", "rating": 4.8, "tags": ["office", "smart casual", "spring", "business meeting"], "discount": 0},
    {"id": "oo4", "category": "outerwear", "name": "Trench Coat", "brand": "Atelier Noir", "price": 1980, "image": "https://images.unsplash.com/photo-1548369937-47519962c11a?w=600&q=80", "color": "Beige", "material": "Cotton Gabardine", "rating": 4.9, "tags": ["rainy", "windy", "travel", "classic", "business"], "discount": 0},

    # Bags
    {"id": "bag1", "category": "bag", "name": "Structured Leather Tote", "brand": "Pelletteria Milano", "price": 1980, "image": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=600&q=80", "color": "Black", "material": "Full-grain Leather", "rating": 4.9, "tags": ["office", "formal", "luxury", "business"], "discount": 0},
    {"id": "bag2", "category": "bag", "name": "Woven Raffia Tote", "brand": "Maison Lumiere", "price": 680, "image": "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=600&q=80", "color": "Natural", "material": "Raffia", "rating": 4.6, "tags": ["beach", "vacation", "casual", "summer"], "discount": 0},
    {"id": "bag3", "category": "bag", "name": "Mini Crossbody", "brand": "Pelletteria Milano", "price": 1240, "image": "https://images.unsplash.com/photo-1547949003-9792a18a2601?w=600&q=80", "color": "Tan", "material": "Leather", "rating": 4.7, "tags": ["date", "party", "evening", "casual"], "discount": 10},

    # Watch
    {"id": "wt1", "category": "watch", "name": "Minimalist Steel Watch", "brand": "Aurelia Joaillerie", "price": 2800, "image": "https://images.unsplash.com/photo-1587836374828-4dbafa94cf0e?w=600&q=80", "color": "Silver", "material": "Stainless Steel", "rating": 4.8, "tags": ["office", "formal", "business", "smart casual", "minimal"], "discount": 0},
    {"id": "wt2", "category": "watch", "name": "Rose Gold Timepiece", "brand": "Aurelia Joaillerie", "price": 3800, "image": "https://images.unsplash.com/photo-1524592094714-0f0654e20314?w=600&q=80", "color": "Rose Gold", "material": "Rose Gold Plated", "rating": 4.9, "tags": ["luxury", "elegant", "party", "formal dinner", "date"], "discount": 0},
    {"id": "wt3", "category": "watch", "name": "Sporty Smartwatch", "brand": "Lumeria Studio", "price": 480, "image": "https://images.unsplash.com/photo-1523475496153-3fcd036b3cb3?w=600&q=80", "color": "Black", "material": "Silicone & Aluminium", "rating": 4.5, "tags": ["gym", "casual", "travel", "streetwear", "athleisure"], "discount": 0},

    # Eyewear
    {"id": "ew1", "category": "eyewear", "name": "Aviator Sunglasses", "brand": "Maison Lumiere", "price": 580, "image": "https://images.unsplash.com/photo-1508296695146-257a814070b4?w=600&q=80", "color": "Gold/Brown", "material": "Metal Frame", "rating": 4.7, "tags": ["hot", "beach", "vacation", "casual", "summer"], "discount": 0},
    {"id": "ew2", "category": "eyewear", "name": "Oval Tinted Frames", "brand": "Aurelia Joaillerie", "price": 760, "image": "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=600&q=80", "color": "Tortoise", "material": "Acetate", "rating": 4.8, "tags": ["party", "streetwear", "y2k", "festival", "date"], "discount": 0},

    # Accessories
    {"id": "ac1", "category": "accessories", "name": "Cashmere Beanie", "brand": "Filo D'Oro", "price": 380, "image": "https://images.unsplash.com/photo-1576871337622-98d48d1cf531?w=600&q=80", "color": "Oatmeal", "material": "Cashmere", "rating": 4.8, "tags": ["cold", "winter", "travel", "casual"], "discount": 0},
    {"id": "ac2", "category": "accessories", "name": "Silk Scarf", "brand": "Maison Lumiere", "price": 490, "image": "https://images.unsplash.com/photo-1601924994987-69e26d50dc26?w=600&q=80", "color": "Floral Multi", "material": "Silk", "rating": 4.7, "tags": ["elegant", "office", "travel", "spring", "luxury"], "discount": 0},
    {"id": "ac3", "category": "accessories", "name": "Woven Belt", "brand": "Pelletteria Milano", "price": 340, "image": "https://images.unsplash.com/photo-1624222247344-550fb60583dc?w=600&q=80", "color": "Tan", "material": "Braided Leather", "rating": 4.6, "tags": ["casual", "smart casual", "beach", "summer"], "discount": 0},

    # Jewelry
    {"id": "jw1", "category": "jewelry", "name": "Gold Hoop Earrings", "brand": "Aurelia Joaillerie", "price": 540, "image": "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?w=600&q=80", "color": "Gold", "material": "18k Gold", "rating": 4.9, "tags": ["elegant", "party", "date", "evening", "luxury"], "discount": 0},
    {"id": "jw2", "category": "jewelry", "name": "Delicate Chain Necklace", "brand": "Aurelia Joaillerie", "price": 890, "image": "https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=600&q=80", "color": "Gold", "material": "14k Gold", "rating": 4.8, "tags": ["minimal", "everyday", "office", "casual"], "discount": 0},
    {"id": "jw3", "category": "jewelry", "name": "Statement Pearl Bracelet", "brand": "Aurelia Joaillerie", "price": 1280, "image": "https://images.unsplash.com/photo-1611591437281-460bfbe1220a?w=600&q=80", "color": "Pearl White", "material": "Freshwater Pearl", "rating": 4.9, "tags": ["luxury", "formal dinner", "wedding", "old money"], "discount": 0},
]


# ── Recommendation Engine ──────────────────────────────────────────────────────

OCCASION_TAGS: dict[str, list[str]] = {
    "Vacation": ["vacation", "beach", "casual", "summer", "hot"],
    "Office": ["office", "formal", "business", "smart casual"],
    "College": ["casual", "streetwear", "everyday", "athleisure"],
    "Wedding": ["wedding", "elegant", "luxury", "formal dinner"],
    "Party": ["party", "evening", "date", "y2k", "festival"],
    "Gym": ["gym", "athleisure", "casual", "streetwear"],
    "Casual": ["casual", "everyday", "minimal", "smart casual"],
    "Date": ["date", "elegant", "party", "evening"],
    "Travel": ["travel", "casual", "comfortable", "smart casual"],
    "Beach": ["beach", "vacation", "casual", "summer", "hot"],
    "Festival": ["festival", "y2k", "streetwear", "casual"],
    "Business Meeting": ["business", "office", "formal", "smart casual"],
    "Formal Dinner": ["formal dinner", "luxury", "elegant", "evening"],
    "Traditional": ["ethnic", "traditional", "festival", "wedding"],
}

WEATHER_TAGS: dict[str, list[str]] = {
    "Hot": ["hot", "summer", "beach", "vacation"],
    "Humid": ["humid", "summer", "beach", "hot"],
    "Cold": ["cold", "winter", "travel"],
    "Rainy": ["rainy", "windy", "travel"],
    "Snow": ["cold", "winter", "snow"],
    "Windy": ["windy", "cold", "travel"],
    "Sunny": ["summer", "casual", "beach"],
    "Cloudy": ["casual", "smart casual", "travel"],
}

STYLE_TAGS: dict[str, list[str]] = {
    "Minimal": ["minimal", "everyday", "smart casual"],
    "Luxury": ["luxury", "elegant", "formal dinner"],
    "Old Money": ["old money", "luxury", "business", "classic"],
    "Streetwear": ["streetwear", "casual", "y2k"],
    "Formal": ["formal", "office", "business"],
    "Business": ["business", "office", "smart casual"],
    "Smart Casual": ["smart casual", "casual", "everyday"],
    "Ethnic": ["ethnic", "traditional", "festival"],
    "Athleisure": ["athleisure", "gym", "casual"],
    "Vintage": ["vintage", "casual", "festival"],
    "Korean": ["minimal", "casual", "everyday"],
    "Japanese": ["minimal", "casual", "streetwear"],
    "Bohemian": ["casual", "festival", "vacation"],
    "Elegant": ["elegant", "luxury", "formal dinner"],
    "Y2K": ["y2k", "streetwear", "party"],
    "Oversized": ["streetwear", "casual", "everyday"],
}


def score_item(item: dict, weather_tags: list[str], occasion_tags: list[str], style_tags: list[str], budget: float) -> float:
    tags = item.get("tags", [])
    price = item.get("price", 0)

    weather_score = sum(1 for t in weather_tags if t in tags) / max(len(weather_tags), 1)
    occasion_score = sum(1 for t in occasion_tags if t in tags) / max(len(occasion_tags), 1)
    style_score = sum(1 for t in style_tags if t in tags) / max(len(style_tags), 1)
    budget_score = 1.0 if price <= budget else max(0.0, 1.0 - (price - budget) / budget)
    trend_score = random.uniform(0.6, 1.0)

    total = (
        weather_score * 0.30
        + occasion_score * 0.25
        + style_score * 0.20
        + budget_score * 0.15
        + trend_score * 0.10
    )
    return total


def build_outfit(
    weather: str,
    occasion: str,
    style: str,
    budget_per_item: float,
    gender: str,
    categories: list[str],
) -> list[OutfitItem]:
    w_tags = WEATHER_TAGS.get(weather, ["casual"])
    o_tags = OCCASION_TAGS.get(occasion, ["casual"])
    s_tags = STYLE_TAGS.get(style, ["casual"])

    result: list[OutfitItem] = []
    used_categories: set[str] = set()

    pool = [i for i in OUTFIT_CATALOG if i["category"] in categories]
    scored = sorted(pool, key=lambda i: score_item(i, w_tags, o_tags, s_tags, budget_per_item), reverse=True)

    for cat in categories:
        best = next((i for i in scored if i["category"] == cat and cat not in used_categories), None)
        if best:
            used_categories.add(cat)
            disc_price = best["price"] * (1 - best["discount"] / 100)
            result.append(OutfitItem(
                category=cat,
                name=best["name"],
                brand=best["brand"],
                price=round(disc_price),
                image=best["image"],
                color=best["color"],
                material=best["material"],
                rating=best["rating"],
                reason=f"Selected for {occasion} in {weather} weather — matches your {style} style preference",
                product_id=best["id"],
                available=True,
                delivery_days=random.randint(2, 5),
                discount=best["discount"],
            ))
    return result


def recommend_size(height: float, weight: float, chest: float, waist: float) -> tuple[str, int]:
    if height == 0 and weight == 0:
        return "M", 75
    if chest > 0:
        if chest <= 84:
            size = "XS"
        elif chest <= 90:
            size = "S"
        elif chest <= 96:
            size = "M"
        elif chest <= 102:
            size = "L"
        elif chest <= 108:
            size = "XL"
        else:
            size = "XXL"
        confidence = 92
    else:
        bmi = weight / ((height / 100) ** 2) if height > 0 else 22
        if bmi < 18.5:
            size = "XS"
        elif bmi < 22:
            size = "S"
        elif bmi < 25:
            size = "M"
        elif bmi < 28:
            size = "L"
        elif bmi < 31:
            size = "XL"
        else:
            size = "XXL"
        confidence = 78
    return size, confidence


# ── Stylist State ──────────────────────────────────────────────────────────────

CITIES = ["Goa", "Hyderabad", "Manali", "Mumbai", "Delhi", "Bangalore", "Paris", "Dubai", "Tokyo", "London", "New York"]
OCCASIONS = ["Vacation", "Office", "College", "Wedding", "Party", "Gym", "Casual", "Date", "Travel", "Beach", "Festival", "Business Meeting", "Formal Dinner", "Traditional"]
GENDERS = ["Female", "Male", "Unisex"]
STYLES = ["Minimal", "Luxury", "Old Money", "Streetwear", "Formal", "Business", "Smart Casual", "Ethnic", "Athleisure", "Vintage", "Korean", "Japanese", "Bohemian", "Elegant", "Y2K", "Oversized"]
COLORS = ["Black", "White", "Navy", "Beige", "Camel", "Ivory", "Grey", "Olive", "Burgundy", "Blush", "Sage", "Terracotta", "Gold", "Brown", "Charcoal"]
BRANDS = ["Maison Lumiere", "Atelier Noir", "Domus Sartoria", "Filo D'Oro", "Pelletteria Milano", "Calzature Roma", "Aurelia Joaillerie", "Lumeria Studio", "Anita Dongre", "Tarun Tahiliani"]
WEATHER_OPTIONS = ["Sunny", "Hot", "Cold", "Rainy", "Snow", "Humid", "Cloudy", "Windy"]

OUTFIT_CATEGORIES = ["top", "bottom", "footwear", "outerwear", "bag", "watch", "eyewear", "accessories", "jewelry"]


class StylistState(rx.State):
    # Step tracking
    current_step: int = 1
    is_generating: bool = False
    has_recommendations: bool = False

    # Step 1 – Location
    city: str = ""
    city_search: str = ""
    show_city_dropdown: bool = False

    # Step 2 – Weather
    weather_data: dict = {}
    weather_loading: bool = False
    weather_manual: str = ""
    weather_fetched: bool = False

    # Step 3 – Occasion
    occasion: str = "Casual"

    # Step 4 – Gender
    gender: str = "Female"

    # Step 5 – Age
    age: int = 25

    # Step 6 – Measurements
    height: float = 0
    weight: float = 0
    chest: float = 0
    waist: float = 0
    hip: float = 0

    # Step 7 – Budget
    budget: int = 10000

    # Step 8 – Colors
    favorite_colors: list[str] = []

    # Step 9 – Brands
    favorite_brands: list[str] = []

    # Step 10 – Style
    fashion_style: str = "Smart Casual"

    # Results
    recommendations: list[dict] = []
    active_outfit_idx: int = 0

    # Size recommendation
    recommended_size: str = ""
    size_confidence: int = 0

    # Swap mode
    swap_category: str = ""
    swap_options: list[dict] = []

    @rx.event
    def set_city_search(self, val: str):
        self.city_search = val
        self.show_city_dropdown = len(val) >= 1

    @rx.event
    def select_city(self, c: str):
        self.city = c
        self.city_search = c
        self.show_city_dropdown = False
        self.weather_fetched = False

    @rx.event
    def set_occasion(self, val: str):
        self.occasion = val

    @rx.event
    def set_gender(self, val: str):
        self.gender = val

    @rx.event
    def set_age(self, val: str):
        try:
            self.age = int(val)
        except Exception:
            pass

    @rx.event
    def set_height(self, val: str):
        try:
            self.height = float(val)
        except Exception:
            self.height = 0

    @rx.event
    def set_weight(self, val: str):
        try:
            self.weight = float(val)
        except Exception:
            self.weight = 0

    @rx.event
    def set_chest(self, val: str):
        try:
            self.chest = float(val)
        except Exception:
            self.chest = 0

    @rx.event
    def set_waist(self, val: str):
        try:
            self.waist = float(val)
        except Exception:
            self.waist = 0

    @rx.event
    def set_hip(self, val: str):
        try:
            self.hip = float(val)
        except Exception:
            self.hip = 0

    @rx.event
    def set_budget(self, val: list):
        try:
            self.budget = int(val[0])
        except Exception:
            pass

    @rx.event
    def toggle_color(self, color: str):
        if color in self.favorite_colors:
            self.favorite_colors = [c for c in self.favorite_colors if c != color]
        else:
            self.favorite_colors = self.favorite_colors + [color]

    @rx.event
    def toggle_brand(self, brand: str):
        if brand in self.favorite_brands:
            self.favorite_brands = [b for b in self.favorite_brands if b != brand]
        else:
            self.favorite_brands = self.favorite_brands + [brand]

    @rx.event
    def set_style(self, val: str):
        self.fashion_style = val

    @rx.event
    def set_manual_weather(self, val: str):
        self.weather_manual = val
        self.weather_data = {
            "temperature": 0,
            "humidity": 0,
            "condition": val,
            "wind_speed": 0,
            "uv_index": 0,
            "season": "Unknown",
            "description": f"Manual selection: {val}",
        }
        self.weather_fetched = True

    @rx.event
    def fetch_weather(self):
        self.weather_loading = True
        city_key = self.city.lower().strip()
        data = CITY_WEATHER.get(city_key)
        if data:
            self.weather_data = dict(data)
            self.weather_fetched = True
        else:
            # Fallback mock
            self.weather_data = {
                "temperature": 28,
                "humidity": 55,
                "condition": "Sunny",
                "wind_speed": 12,
                "uv_index": 6,
                "season": "Summer",
                "description": "Pleasant weather",
            }
            self.weather_fetched = True
        self.weather_loading = False

    @rx.event
    def set_active_outfit(self, idx: int):
        self.active_outfit_idx = idx

    @rx.event
    def generate_recommendations(self):
        self.is_generating = True
        self.has_recommendations = False

        # Determine weather condition
        if self.weather_data:
            weather_condition = str(self.weather_data.get("condition", "Sunny"))
        elif self.weather_manual:
            weather_condition = self.weather_manual
        else:
            weather_condition = "Sunny"

        # Compute size recommendation
        size, confidence = recommend_size(self.height, self.weight, self.chest, self.waist)
        self.recommended_size = size
        self.size_confidence = confidence

        # Budget per item (rough estimate)
        budget_per_item = self.budget / 5

        # Build 4 outfit tiers
        tiers = [
            ("budget", "Budget Pick", int(budget_per_item * 0.5), 72),
            ("mid", "Mid-Range", int(budget_per_item * 0.8), 84),
            ("premium", "Premium", int(budget_per_item * 1.0), 91),
            ("luxury", "Luxury Edit", int(budget_per_item * 1.5), 97),
        ]

        recs = []
        for tier_key, tier_label, tier_budget, base_score in tiers:
            cats = list(OUTFIT_CATEGORIES)
            items = build_outfit(weather_condition, self.occasion, self.fashion_style, tier_budget, self.gender, cats)
            total = sum(i["price"] for i in items)
            orig_total = sum(i["price"] / (1 - (i.get("discount", 0) / 100 or 1e-9)) if i.get("discount", 0) else i["price"] for i in items)
            savings = max(0, orig_total - total)
            score = min(99, base_score + random.randint(-3, 3))

            rec = {
                "id": f"outfit_{tier_key}",
                "title": tier_label,
                "items": items,
                "total_price": total,
                "savings": savings,
                "match_score": score,
                "match_explanation": f"This {tier_label.lower()} outfit scores {score}% — curated for {self.occasion} in {weather_condition} weather, styled for {self.fashion_style} aesthetic.",
                "color_harmony": f"Neutral tones with accents — ideal for {self.occasion}",
                "style_notes": f"Perfectly suited for {weather_condition} conditions in {self.city or 'your city'}",
                "tier": tier_key,
            }
            recs.append(rec)

        self.recommendations = recs
        self.active_outfit_idx = 2  # Start on premium
        self.is_generating = False
        self.has_recommendations = True

    @rx.event
    def reset(self):
        self.has_recommendations = False
        self.current_step = 1
        self.recommendations = []
        self.active_outfit_idx = 0
        self.weather_fetched = False
        self.weather_data = {}
        self.city = ""
        self.city_search = ""

    @rx.var
    def filtered_cities(self) -> list[str]:
        q = self.city_search.lower()
        return [c for c in CITIES if q in c.lower()]

    @rx.var
    def active_outfit(self) -> dict:
        if not self.recommendations or self.active_outfit_idx >= len(self.recommendations):
            return {}
        return self.recommendations[self.active_outfit_idx]

    @rx.var
    def active_items(self) -> list[dict]:
        o = self.active_outfit
        if not o:
            return []
        return list(o.get("items", []))

    @rx.var
    def weather_temp(self) -> str:
        t = self.weather_data.get("temperature", 0)
        return f"{t}°C"

    @rx.var
    def weather_condition(self) -> str:
        return str(self.weather_data.get("condition", ""))

    @rx.var
    def weather_humidity(self) -> str:
        return f"{self.weather_data.get('humidity', 0)}%"

    @rx.var
    def weather_wind(self) -> str:
        return f"{self.weather_data.get('wind_speed', 0)} km/h"

    @rx.var
    def weather_uv(self) -> str:
        return f"UV {self.weather_data.get('uv_index', 0)}"

    @rx.var
    def weather_season(self) -> str:
        return str(self.weather_data.get("season", ""))

    @rx.var
    def weather_description(self) -> str:
        return str(self.weather_data.get("description", ""))

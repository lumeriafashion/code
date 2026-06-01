import reflex as rx
from typing import TypedDict


class Product(TypedDict):
    id: str
    name: str
    brand: str
    category: str
    price: float
    image: str
    colors: list[str]
    tags: list[str]


PRODUCTS: list[Product] = [
    {
        "id": "p1",
        "name": "Silk Cascade Slip Dress",
        "brand": "Maison Lumiere",
        "category": "Dresses",
        "price": 1290.00,
        "image": "https://images.unsplash.com/photo-1539008835657-9e8e9680c956?w=800&q=80",
        "colors": ["Champagne"],
        "tags": ["evening", "silk", "luxury"],
    },
    {
        "id": "p2",
        "name": "Cashmere Tailored Coat",
        "brand": "Atelier Noir",
        "category": "Outerwear",
        "price": 2450.00,
        "image": "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=800&q=80",
        "colors": ["Camel"],
        "tags": ["winter", "cashmere"],
    },
    {
        "id": "p3",
        "name": "Structured Wool Blazer",
        "brand": "Domus Sartoria",
        "category": "Tailoring",
        "price": 1680.00,
        "image": "https://images.unsplash.com/photo-1591369822096-ffd140ec948f?w=800&q=80",
        "colors": ["Charcoal"],
        "tags": ["office", "formal"],
    },
    {
        "id": "p4",
        "name": "Leather Mule Heels",
        "brand": "Calzature Roma",
        "category": "Footwear",
        "price": 890.00,
        "image": "https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=800&q=80",
        "colors": ["Ivory"],
        "tags": ["heels", "leather"],
    },
    {
        "id": "p5",
        "name": "Vintage Gold Hoop Earrings",
        "brand": "Aurelia Joaillerie",
        "category": "Jewelry",
        "price": 540.00,
        "image": "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?w=800&q=80",
        "colors": ["Gold"],
        "tags": ["jewelry", "gold"],
    },
    {
        "id": "p6",
        "name": "Crepe Wide-Leg Trousers",
        "brand": "Maison Lumiere",
        "category": "Trousers",
        "price": 720.00,
        "image": "https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=800&q=80",
        "colors": ["Obsidian"],
        "tags": ["formal", "evening"],
    },
    {
        "id": "p7",
        "name": "Quilted Leather Tote",
        "brand": "Pelletteria Milano",
        "category": "Bags",
        "price": 1980.00,
        "image": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=800&q=80",
        "colors": ["Black"],
        "tags": ["leather", "everyday"],
    },
    {
        "id": "p8",
        "name": "Pleated Midi Skirt",
        "brand": "Atelier Noir",
        "category": "Skirts",
        "price": 680.00,
        "image": "https://images.unsplash.com/photo-1551163943-3f6a855d1153?w=800&q=80",
        "colors": ["Bone"],
        "tags": ["spring", "feminine"],
    },
    {
        "id": "p9",
        "name": "Oversized Cashmere Knit",
        "brand": "Filo D'Oro",
        "category": "Knitwear",
        "price": 920.00,
        "image": "https://images.unsplash.com/photo-1576566588028-4147f3842f27?w=800&q=80",
        "colors": ["Cream"],
        "tags": ["cozy", "cashmere"],
    },
    {
        "id": "p10",
        "name": "Silk Scarf Print Blouse",
        "brand": "Maison Lumiere",
        "category": "Tops",
        "price": 580.00,
        "image": "https://images.unsplash.com/photo-1485968579580-b6d095142e6e?w=800&q=80",
        "colors": ["Burgundy"],
        "tags": ["silk", "office"],
    },
    {
        "id": "p11",
        "name": "Leather Ankle Boots",
        "brand": "Calzature Roma",
        "category": "Footwear",
        "price": 1150.00,
        "image": "https://images.unsplash.com/photo-1608256246200-53e635b5b65f?w=800&q=80",
        "colors": ["Cognac"],
        "tags": ["boots", "leather"],
    },
    {
        "id": "p12",
        "name": "Diamond Tennis Bracelet",
        "brand": "Aurelia Joaillerie",
        "category": "Jewelry",
        "price": 3200.00,
        "image": "https://images.unsplash.com/photo-1611652022419-a9419f74343d?w=800&q=80",
        "colors": ["Silver"],
        "tags": ["jewelry", "diamond"],
    },
    {
        "id": "s01",
        "name": "Studio Slim Tailored Trouser",
        "brand": "Lumeria Studio",
        "category": "Trousers",
        "price": 320.00,
        "image": "https://images.unsplash.com/photo-1473966968600-fa801b869a1a?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "trousers",
            "slim",
            "minimalist",
            "studio",
            "wool",
            "tailored",
            "monochrome",
            "everyday",
        ],
    },
    {
        "id": "s02",
        "name": "Cuffed Crepe Ankle Trouser",
        "brand": "Lumeria Studio",
        "category": "Trousers",
        "price": 290.00,
        "image": "https://images.unsplash.com/photo-1582552938357-32b906df40cb?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "trousers",
            "cuffed",
            "ankle",
            "crepe",
            "minimalist",
            "tailored",
            "studio",
        ],
    },
    {
        "id": "s03",
        "name": "Onyx Wide-Leg Drape Pant",
        "brand": "Lumeria Studio",
        "category": "Trousers",
        "price": 340.00,
        "image": "https://images.unsplash.com/photo-1509631179647-0177331693ae?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "trousers",
            "wide-leg",
            "drape",
            "viscose",
            "minimalist",
            "studio",
        ],
    },
    {
        "id": "s04",
        "name": "Charcoal Long-Sleeve Thermal Top",
        "brand": "Lumeria Studio",
        "category": "Tops",
        "price": 180.00,
        "image": "https://images.unsplash.com/photo-1503341504253-dff4815485f1?w=800&q=80",
        "colors": ["Charcoal"],
        "tags": [
            "top",
            "long-sleeve",
            "thermal",
            "ribbed",
            "cotton",
            "layering",
            "minimalist",
            "studio",
        ],
    },
    {
        "id": "s05",
        "name": "Obsidian Long-Sleeve Crew Tee",
        "brand": "Lumeria Studio",
        "category": "Tops",
        "price": 160.00,
        "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "top",
            "long-sleeve",
            "crew",
            "cotton",
            "minimalist",
            "studio",
            "everyday",
        ],
    },
    {
        "id": "s06",
        "name": "Essential Crew-Neck Tee",
        "brand": "Lumeria Studio",
        "category": "Tops",
        "price": 120.00,
        "image": "https://images.unsplash.com/photo-1583743814966-8936f5b7be1a?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "top",
            "tee",
            "crew",
            "short-sleeve",
            "cotton",
            "minimalist",
            "studio",
            "everyday",
        ],
    },
    {
        "id": "s07",
        "name": "Ribbed Cotton Tank",
        "brand": "Lumeria Studio",
        "category": "Tops",
        "price": 95.00,
        "image": "https://images.unsplash.com/photo-1554568218-0f1715e72254?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "top",
            "tank",
            "sleeveless",
            "ribbed",
            "cotton",
            "layering",
            "minimalist",
            "studio",
        ],
    },
    {
        "id": "s08",
        "name": "Sleeveless Crepe Jumpsuit",
        "brand": "Lumeria Studio",
        "category": "Dresses",
        "price": 480.00,
        "image": "https://images.unsplash.com/photo-1551489186-cf8726f514f8?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "jumpsuit",
            "sleeveless",
            "crepe",
            "tailored",
            "minimalist",
            "evening",
            "studio",
        ],
    },
    {
        "id": "s09",
        "name": "Utility Belted Jumpsuit",
        "brand": "Lumeria Studio",
        "category": "Dresses",
        "price": 520.00,
        "image": "https://images.unsplash.com/photo-1495385794356-15371f348c31?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "jumpsuit",
            "utility",
            "belted",
            "cotton",
            "structured",
            "studio",
            "minimalist",
        ],
    },
    {
        "id": "s10",
        "name": "Burgundy Hooded Button Jacket",
        "brand": "Lumeria Studio",
        "category": "Outerwear",
        "price": 620.00,
        "image": "https://images.unsplash.com/photo-1551488831-00ddcb6c6bd3?w=800&q=80",
        "colors": ["Burgundy"],
        "tags": [
            "jacket",
            "hooded",
            "button",
            "cotton",
            "casual",
            "outerwear",
            "studio",
        ],
    },
    {
        "id": "s11",
        "name": "Crimson Hooded Field Jacket",
        "brand": "Lumeria Studio",
        "category": "Outerwear",
        "price": 640.00,
        "image": "https://images.unsplash.com/photo-1544022613-e87ca75a784a?w=800&q=80",
        "colors": ["Red"],
        "tags": [
            "jacket",
            "hooded",
            "button",
            "field",
            "cotton",
            "casual",
            "outerwear",
            "statement",
        ],
    },
    {
        "id": "s12",
        "name": "Onyx Hooded Anorak",
        "brand": "Lumeria Studio",
        "category": "Outerwear",
        "price": 580.00,
        "image": "https://images.unsplash.com/photo-1539533113208-f6df8cc8b543?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "jacket",
            "hooded",
            "anorak",
            "casual",
            "outerwear",
            "studio",
            "minimalist",
        ],
    },
    {
        "id": "s13",
        "name": "Charcoal Wool Bomber",
        "brand": "Lumeria Studio",
        "category": "Outerwear",
        "price": 690.00,
        "image": "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=800&q=80",
        "colors": ["Charcoal"],
        "tags": ["jacket", "bomber", "wool", "casual", "outerwear", "studio"],
    },
    {
        "id": "s14",
        "name": "Black Platform Slide Sandal",
        "brand": "Calzature Roma",
        "category": "Footwear",
        "price": 420.00,
        "image": "https://images.unsplash.com/photo-1600185365483-26d7a4cc7519?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "sandals",
            "platform",
            "slide",
            "leather",
            "summer",
            "minimalist",
            "studio",
        ],
    },
    {
        "id": "s15",
        "name": "Cognac Platform Strap Sandal",
        "brand": "Calzature Roma",
        "category": "Footwear",
        "price": 440.00,
        "image": "https://images.unsplash.com/photo-1562273138-f46be4ebdf33?w=800&q=80",
        "colors": ["Brown", "Cognac"],
        "tags": ["sandals", "platform", "strap", "leather", "summer", "studio"],
    },
    {
        "id": "s16",
        "name": "Espresso Leather Platform Sandal",
        "brand": "Calzature Roma",
        "category": "Footwear",
        "price": 460.00,
        "image": "https://images.unsplash.com/photo-1603487742131-4160ec999306?w=800&q=80",
        "colors": ["Brown"],
        "tags": ["sandals", "platform", "leather", "summer", "everyday"],
    },
    {
        "id": "s17",
        "name": "High-Rise Compression Legging",
        "brand": "Lumeria Studio",
        "category": "Trousers",
        "price": 220.00,
        "image": "https://images.unsplash.com/photo-1506629082955-511b1aa562c8?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "leggings",
            "high-rise",
            "stretch",
            "studio",
            "minimalist",
            "everyday",
        ],
    },
    {
        "id": "s18",
        "name": "Soft Knit Crewneck Pullover",
        "brand": "Filo D'Oro",
        "category": "Knitwear",
        "price": 360.00,
        "image": "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?w=800&q=80",
        "colors": ["Charcoal"],
        "tags": [
            "knit",
            "pullover",
            "crewneck",
            "merino",
            "casual",
            "studio",
            "layering",
        ],
    },
    {
        "id": "s19",
        "name": "Onyx Fine-Gauge Knit Top",
        "brand": "Filo D'Oro",
        "category": "Knitwear",
        "price": 320.00,
        "image": "https://images.unsplash.com/photo-1434389677669-e08b4cac3105?w=800&q=80",
        "colors": ["Black"],
        "tags": ["knit", "top", "fine-gauge", "merino", "minimalist", "studio"],
    },
    {
        "id": "s20",
        "name": "Indigo Selvedge Straight Jean",
        "brand": "Lumeria Studio",
        "category": "Trousers",
        "price": 280.00,
        "image": "https://images.unsplash.com/photo-1542272604-787c3835535d?w=800&q=80",
        "colors": ["Indigo", "Blue"],
        "tags": [
            "denim",
            "jeans",
            "straight",
            "selvedge",
            "casual",
            "everyday",
            "studio",
        ],
    },
    {
        "id": "s21",
        "name": "Washed Black Slim Jean",
        "brand": "Lumeria Studio",
        "category": "Trousers",
        "price": 270.00,
        "image": "https://images.unsplash.com/photo-1604176354204-9268737828e4?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "denim",
            "jeans",
            "slim",
            "washed",
            "casual",
            "studio",
            "everyday",
        ],
    },
    {
        "id": "s22",
        "name": "Cropped Denim Trucker Jacket",
        "brand": "Lumeria Studio",
        "category": "Outerwear",
        "price": 380.00,
        "image": "https://images.unsplash.com/photo-1551537482-f2075a1d41f2?w=800&q=80",
        "colors": ["Indigo", "Blue"],
        "tags": [
            "denim",
            "jacket",
            "trucker",
            "cropped",
            "casual",
            "outerwear",
            "studio",
        ],
    },
    {
        "id": "s23",
        "name": "Black A-Line Mini Skirt",
        "brand": "Atelier Noir",
        "category": "Skirts",
        "price": 240.00,
        "image": "https://images.unsplash.com/photo-1583496661160-fb5886a13d44?w=800&q=80",
        "colors": ["Black"],
        "tags": ["skirt", "mini", "a-line", "wool", "minimalist", "studio"],
    },
    {
        "id": "s24",
        "name": "Sleeveless Mock-Neck Bodysuit",
        "brand": "Lumeria Studio",
        "category": "Tops",
        "price": 195.00,
        "image": "https://images.unsplash.com/photo-1512436991641-6745cdb1723f?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "top",
            "bodysuit",
            "sleeveless",
            "mock-neck",
            "minimalist",
            "studio",
            "layering",
        ],
    },
    {
        "id": "s25",
        "name": "Ivory Relaxed Boyfriend Tee",
        "brand": "Lumeria Studio",
        "category": "Tops",
        "price": 130.00,
        "image": "https://images.unsplash.com/photo-1618354691373-d851c5c3a990?w=800&q=80",
        "colors": ["Ivory", "Cream"],
        "tags": [
            "top",
            "tee",
            "relaxed",
            "boyfriend",
            "cotton",
            "casual",
            "studio",
            "everyday",
        ],
    },
    {
        "id": "s26",
        "name": "Studio Black Trench Coat",
        "brand": "Atelier Noir",
        "category": "Outerwear",
        "price": 880.00,
        "image": "https://images.unsplash.com/photo-1548624313-0396c75e4b1a?w=800&q=80",
        "colors": ["Black"],
        "tags": [
            "coat",
            "trench",
            "outerwear",
            "minimalist",
            "studio",
            "tailored",
        ],
    },
    {
        "id": "s27",
        "name": "Olive Utility Cargo Pant",
        "brand": "Lumeria Studio",
        "category": "Trousers",
        "price": 295.00,
        "image": "https://images.unsplash.com/photo-1624378439575-d8705ad7ae80?w=800&q=80",
        "colors": ["Olive", "Green"],
        "tags": ["trousers", "cargo", "utility", "cotton", "casual", "studio"],
    },
    {
        "id": "s28",
        "name": "Black Halter Maxi Dress",
        "brand": "Maison Lumiere",
        "category": "Dresses",
        "price": 540.00,
        "image": "https://images.unsplash.com/photo-1566174053879-31528523f8ae?w=800&q=80",
        "colors": ["Black"],
        "tags": ["dress", "maxi", "halter", "minimalist", "evening", "studio"],
    },
]

CATEGORIES = [
    "All",
    "Dresses",
    "Outerwear",
    "Tailoring",
    "Footwear",
    "Jewelry",
    "Bags",
    "Knitwear",
    "Trousers",
    "Tops",
    "Skirts",
]

EDITORIALS: list[dict[str, str]] = [
    {
        "title": "The New Silhouette",
        "subtitle": "Autumn / Winter Edit",
        "image": "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=1600&q=80",
    },
    {
        "title": "Heritage Atelier",
        "subtitle": "Crafted In Milano",
        "image": "https://images.unsplash.com/photo-1469334031218-e382a71b716b?w=1600&q=80",
    },
    {
        "title": "Golden Hour Jewelry",
        "subtitle": "Aurelia Joaillerie",
        "image": "https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=1600&q=80",
    },
]


SIZES = ["XS", "S", "M", "L", "XL"]


class ProductState(rx.State):
    products: list[Product] = PRODUCTS
    categories: list[str] = CATEGORIES
    selected_category: str = "All"
    search_query: str = ""
    editorials: list[dict[str, str]] = EDITORIALS
    sizes: list[str] = SIZES
    selected_size: str = "M"
    active_image_idx: int = 0

    @rx.event
    def set_category(self, cat: str):
        self.selected_category = cat

    @rx.event
    def set_search(self, q: str):
        self.search_query = q

    @rx.event
    def set_selected_size(self, s: str):
        self.selected_size = s

    @rx.event
    def set_active_image_idx(self, i: int):
        self.active_image_idx = i

    @rx.event
    def reset_detail(self):
        self.selected_size = "M"
        self.active_image_idx = 0

    @rx.var
    def filtered(self) -> list[Product]:
        items = self.products
        if self.selected_category != "All":
            items = [
                p for p in items if p["category"] == self.selected_category
            ]
        if self.search_query:
            q = self.search_query.lower()
            items = [
                p
                for p in items
                if q in p["name"].lower()
                or q in p["brand"].lower()
                or q in p["category"].lower()
            ]
        return items

    @rx.var
    def trending(self) -> list[Product]:
        return self.products[:6]

    @rx.var
    def new_arrivals(self) -> list[Product]:
        return self.products[6:12]

    @rx.var
    def current_product(self) -> Product:
        pid = self.router.page.params.get("product_id", "")
        for p in self.products:
            if p["id"] == pid:
                return p
        if self.products:
            return self.products[0]
        return Product(
            id="",
            name="",
            brand="",
            category="",
            price=0.0,
            image="",
            colors=[],
            tags=[],
        )

    @rx.var
    def current_gallery(self) -> list[str]:
        p = self.current_product
        if not p["image"]:
            return []
        return [
            p["image"],
            "https://images.unsplash.com/photo-1469334031218-e382a71b716b?w=1200&q=80",
            "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=1200&q=80",
            "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=1200&q=80",
        ]

    @rx.var
    def active_image(self) -> str:
        gallery = self.current_gallery
        if not gallery:
            return ""
        idx = self.active_image_idx
        if idx < 0 or idx >= len(gallery):
            idx = 0
        return gallery[idx]

    @rx.var
    def related_products(self) -> list[Product]:
        cur = self.current_product
        if not cur["id"]:
            return []
        same_cat = [
            p
            for p in self.products
            if p["category"] == cur["category"] and p["id"] != cur["id"]
        ]
        if len(same_cat) >= 4:
            return same_cat[:4]
        rest = [p for p in self.products if p["id"] != cur["id"]]
        combined = same_cat + [p for p in rest if p not in same_cat]
        return combined[:4]
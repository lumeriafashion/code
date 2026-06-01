import reflex as rx
import logging
import os
import uuid
from typing import TypedDict
from pydantic import BaseModel, Field
from lumeria_ai_fashion_mvp.states.product_state import ProductState, Product

# Load .env file if present (for local development)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv not installed; rely on system environment variables

UPLOAD_ID = "ai_match_upload"


class DetectedItem(TypedDict):
    category: str
    description: str
    color: str
    material: str


class OutfitItemSchema(BaseModel):
    category: str = Field(
        description="Garment category. Must be one of: top, bottom, dress, outerwear, shoes, accessory, jewelry, bag"
    )
    description: str = Field(
        description="Brief description of the garment (e.g., 'silk slip dress', 'tailored wool blazer')"
    )
    color: str = Field(description="Primary color of this item")
    material: str = Field(
        default="",
        description="Fabric or material if visible (e.g., silk, cashmere, leather)",
    )


class OutfitAnalysisSchema(BaseModel):
    overall_style: str = Field(
        description="Overall style aesthetic (e.g., minimalist, evening glamour, streetwear, business)"
    )
    color_palette: list[str] = Field(
        description="Primary colors present in the outfit"
    )
    mood: str = Field(description="Mood or vibe of the outfit")
    occasion: str = Field(description="Best occasion or context")
    style_tags: list[str] = Field(
        description="Style descriptors like 'silk','luxury','evening','formal','casual','minimalist','statement'"
    )
    items: list[OutfitItemSchema] = Field(
        description="Each garment, accessory, shoe, or jewelry item visible in the image"
    )


CATEGORY_MAP: dict[str, list[str]] = {
    "top": ["Tops", "Knitwear"],
    "bottom": ["Trousers", "Skirts"],
    "dress": ["Dresses"],
    "outerwear": ["Outerwear", "Tailoring"],
    "shoes": ["Footwear"],
    "accessory": ["Bags", "Jewelry"],
    "jewelry": ["Jewelry"],
    "bag": ["Bags"],
}

PRIMARY_CATEGORY: dict[str, str] = {
    "top": "Tops",
    "bottom": "Trousers",
    "dress": "Dresses",
    "outerwear": "Outerwear",
    "shoes": "Footwear",
    "accessory": "Bags",
    "jewelry": "Jewelry",
    "bag": "Bags",
}

SILHOUETTE_KEYWORDS: list[str] = [
    "slim",
    "wide-leg",
    "wide",
    "straight",
    "cropped",
    "oversized",
    "fitted",
    "relaxed",
    "tailored",
    "structured",
    "drape",
    "a-line",
    "midi",
    "mini",
    "maxi",
    "long-sleeve",
    "short-sleeve",
    "sleeveless",
    "hooded",
    "halter",
    "mock-neck",
    "crew",
    "crewneck",
    "v-neck",
    "tank",
    "bodysuit",
    "jumpsuit",
    "trench",
    "bomber",
    "blazer",
    "anorak",
    "trucker",
    "cargo",
    "platform",
    "ankle",
    "boot",
    "sandal",
    "mule",
    "heel",
    "skirt",
    "pleated",
    "belted",
    "utility",
    "ribbed",
    "thermal",
    "bottom",
    "trouser",
    "pant",
    "legging",
    "denim",
    "jean",
]

COLOR_FAMILIES: dict[str, list[str]] = {
    "black": ["black", "obsidian", "onyx", "charcoal", "espresso", "jet"],
    "white": ["white", "ivory", "cream", "bone", "ecru", "champagne"],
    "brown": ["brown", "cognac", "camel", "tan", "espresso", "chocolate"],
    "red": ["red", "burgundy", "crimson", "wine", "merlot"],
    "blue": ["blue", "indigo", "navy"],
    "green": ["green", "olive", "sage", "forest"],
    "gold": ["gold", "champagne"],
    "silver": ["silver", "platinum"],
    "grey": ["grey", "gray", "charcoal", "stone"],
}


def _color_family(color: str) -> str:
    cl = color.lower()
    for fam, members in COLOR_FAMILIES.items():
        for m in members:
            if m in cl:
                return fam
    return ""


def match_products_to_outfit(
    detected_items: list[DetectedItem],
    color_palette: list[str],
    style_tags: list[str],
    products: list[Product],
    limit: int = 8,
) -> list[Product]:
    """Deterministic, reusable matching path used by the live Gemini flow.

    Scores every product against the detected garments, prioritizing same
    category, then color/material/silhouette overlap, then global palette and
    style-tag echo. Returns up to ``limit`` products with category-anchored
    matches first. Falls back to additional pieces from the target categories
    so results stay relevant rather than drifting to unrelated luxury items.
    """
    if not detected_items or not products:
        return []

    palette_lower = [c.lower() for c in color_palette]
    tags_lower = [t.lower() for t in style_tags]

    target_categories: set[str] = set()
    primary_categories: set[str] = set()
    for it in detected_items:
        cat = it["category"].lower()
        for tc in CATEGORY_MAP.get(cat, []):
            target_categories.add(tc)
        if cat in PRIMARY_CATEGORY:
            primary_categories.add(PRIMARY_CATEGORY[cat])

    scored: list[tuple[float, Product, bool]] = []
    for prod in products:
        best_item_score = 0.0
        best_in_category = False
        for it in detected_items:
            cat = it["category"].lower()
            target_cats = CATEGORY_MAP.get(cat, [])
            primary_cat = PRIMARY_CATEGORY.get(cat, "")
            item_score = 0.0
            in_target = prod["category"] in target_cats
            if in_target:
                item_score += 20.0
                best_in_category = True
                if prod["category"] == primary_cat:
                    item_score += 6.0
            else:
                item_score -= 12.0

            item_color = it["color"].lower().strip()
            item_family = _color_family(item_color)
            color_hit = False
            for pc in prod["colors"]:
                pc_low = pc.lower()
                pc_family = _color_family(pc_low)
                if item_color and (
                    item_color in pc_low or pc_low in item_color
                ):
                    item_score += 4.0
                    color_hit = True
                    break
                if item_family and pc_family and item_family == pc_family:
                    item_score += 2.5
                    color_hit = True
                    break
            if not color_hit and in_target:
                item_score -= 0.5

            mat_low = it["material"].lower().strip()
            if mat_low:
                for tag in prod["tags"]:
                    if mat_low in tag.lower() or tag.lower() in mat_low:
                        item_score += 3.0
                        break

            desc_low = it["description"].lower()
            prod_text = (
                " ".join(prod["tags"]).lower() + " " + prod["name"].lower()
            )
            silhouette_hits = 0
            for kw in SILHOUETTE_KEYWORDS:
                if kw in desc_low and kw in prod_text:
                    silhouette_hits += 1
            if silhouette_hits > 0:
                item_score += min(silhouette_hits * 1.5, 6.0)

            for tag in prod["tags"]:
                tl = tag.lower()
                if len(tl) >= 4 and tl in desc_low:
                    item_score += 0.5

            if item_score > best_item_score:
                best_item_score = item_score

        score = best_item_score

        for pc in prod["colors"]:
            pc_low = pc.lower()
            pc_family = _color_family(pc_low)
            for col in palette_lower:
                if col and (col in pc_low or pc_low in col):
                    score += 0.4
                    break
                col_family = _color_family(col)
                if pc_family and col_family and pc_family == col_family:
                    score += 0.2
                    break

        tag_overlap = 0
        for tag in prod["tags"]:
            if tag.lower() in tags_lower:
                tag_overlap += 1
        score += min(tag_overlap * 0.6, 3.0)

        scored.append((score, prod, best_in_category))

    def sort_key(x: tuple[float, Product, bool]) -> tuple[bool, float]:
        return (x[2], x[0])

    scored.sort(key=sort_key, reverse=True)

    in_cat = [s for s in scored if s[2] and s[0] > 0]
    out_cat = [s for s in scored if not s[2] and s[0] > 2.0]
    primary_results = in_cat + out_cat
    matched = [p for _, p, _ in primary_results[:limit]]

    if len(matched) < 4 and target_categories:
        existing_ids = {p["id"] for p in matched}
        fallback: list[Product] = []
        for prod in products:
            if prod["id"] in existing_ids:
                continue
            if prod["category"] in primary_categories:
                fallback.append(prod)
        for prod in products:
            if prod["id"] in existing_ids or prod in fallback:
                continue
            if prod["category"] in target_categories:
                fallback.append(prod)
        for prod in fallback:
            if len(matched) >= limit:
                break
            if prod["id"] not in existing_ids:
                matched.append(prod)
                existing_ids.add(prod["id"])

    return matched


class AIMatchState(rx.State):
    uploaded_filename: str = ""
    uploaded_mime: str = "image/jpeg"
    is_analyzing: bool = False
    has_result: bool = False
    error_message: str = ""
    overall_style: str = ""
    mood: str = ""
    occasion: str = ""
    color_palette: list[str] = []
    style_tags: list[str] = []
    detected_items: list[DetectedItem] = []
    matched_products: list[Product] = []

    @rx.event
    async def handle_upload(self, files: list[rx.UploadFile]):
        if not files:
            return
        self.error_message = ""
        self.has_result = False
        self.detected_items = []
        self.matched_products = []
        try:
            file = files[0]
            data = await file.read()
            allowed = {"image/jpeg", "image/png", "image/webp", "image/gif"}
            mime = file.content_type or "image/jpeg"
            ext = os.path.splitext(file.name)[1].lower()
            ext_map = {
                ".jpg": "image/jpeg",
                ".jpeg": "image/jpeg",
                ".png": "image/png",
                ".webp": "image/webp",
                ".gif": "image/gif",
            }
            if ext in ext_map:
                mime = ext_map[ext]
            if mime not in allowed:
                self.error_message = (
                    "Unsupported image format. Please upload JPG, PNG, or WEBP."
                )
                yield rx.toast(self.error_message, duration=3000)
                return
            if len(data) == 0:
                self.error_message = "Uploaded file is empty."
                yield rx.toast(self.error_message, duration=3000)
                return
            if len(data) > 10 * 1024 * 1024:
                self.error_message = (
                    "Image exceeds 10MB. Please upload a smaller file."
                )
                yield rx.toast(self.error_message, duration=3000)
                return
            upload_dir = rx.get_upload_dir()
            upload_dir.mkdir(parents=True, exist_ok=True)
            unique_name = f"{uuid.uuid4().hex[:10]}_{file.name}"
            path = upload_dir / unique_name
            with path.open("wb") as f:
                f.write(data)
            self.uploaded_filename = unique_name
            self.uploaded_mime = mime
            yield AIMatchState.run_analysis
        except Exception as e:
            logging.exception(f"Upload error: {e}")
            self.error_message = "Could not process image upload."
            yield rx.toast(self.error_message, duration=3000)

    @rx.event(background=True)
    async def run_analysis(self):
        async with self:
            self.is_analyzing = True
            self.error_message = ""
            self.has_result = False
            filename = self.uploaded_filename
            mime = self.uploaded_mime
        if not filename:
            async with self:
                self.is_analyzing = False
            return
        try:
            upload_dir = rx.get_upload_dir()
            path = upload_dir / filename
            with path.open("rb") as f:
                image_bytes = f.read()
        except Exception as e:
            logging.exception(f"File read error: {e}")
            async with self:
                self.is_analyzing = False
                self.error_message = "Could not read uploaded image."
            return

        analysis_dict: dict | None = None
        api_error = ""
        try:
            from google import genai
            from google.genai import types

            api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
            if not api_key:
                api_error = (
                    "AI service is not configured. GOOGLE_API_KEY missing."
                )
            else:
                client = genai.Client(api_key=api_key)
                image_part = types.Part.from_bytes(
                    data=image_bytes, mime_type=mime
                )
                config = types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=OutfitAnalysisSchema,
                    temperature=0.2,
                    max_output_tokens=2048,
                )
                prompt = (
                    "You are a luxury fashion analyst. Examine the outfit in this image. "
                    "Identify EVERY visible garment, shoe, bag, and jewelry item. "
                    "For each item set category to one of: top, bottom, dress, outerwear, shoes, accessory, jewelry, bag. "
                    "Provide overall_style, mood, occasion, color_palette, and style_tags using descriptors like "
                    "silk, cashmere, leather, evening, formal, casual, minimalist, luxury, statement, monochrome, layered, tailored. "
                    "Return strict JSON matching the schema. If no clothing is visible, return empty items array."
                )
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=[prompt, image_part],
                    config=config,
                )
                analysis = OutfitAnalysisSchema.model_validate_json(
                    response.text
                )
                analysis_dict = analysis.model_dump()
        except Exception as e:
            logging.exception(f"Gemini analysis error: {e}")
            api_error = "AI analysis failed. The service may be unavailable or the image could not be read."

        if analysis_dict is None:
            async with self:
                self.is_analyzing = False
                self.error_message = api_error or "Analysis failed."
            return

        items = analysis_dict.get("items", [])
        if not items:
            async with self:
                self.is_analyzing = False
                self.error_message = "No clothing items were detected in this image. Please try another photo."
            return

        async with self:
            ps = await self.get_state(ProductState)
            all_products = ps.products

        detected: list[DetectedItem] = []
        for it in items:
            detected.append(
                DetectedItem(
                    category=str(it.get("category", "")).lower(),
                    description=str(it.get("description", "")),
                    color=str(it.get("color", "")),
                    material=str(it.get("material", "")),
                )
            )

        matched = match_products_to_outfit(
            detected_items=detected,
            color_palette=analysis_dict.get("color_palette", []),
            style_tags=analysis_dict.get("style_tags", []),
            products=all_products,
            limit=8,
        )

        async with self:
            self.overall_style = analysis_dict.get("overall_style", "")
            self.mood = analysis_dict.get("mood", "")
            self.occasion = analysis_dict.get("occasion", "")
            self.color_palette = analysis_dict.get("color_palette", [])
            self.style_tags = analysis_dict.get("style_tags", [])
            self.detected_items = detected
            self.matched_products = matched
            self.has_result = True
            self.is_analyzing = False
            if not matched:
                self.error_message = "No pieces in the atelier matched this outfit. Try a different inspiration."

    @rx.event
    def reset_match(self):
        self.uploaded_filename = ""
        self.is_analyzing = False
        self.has_result = False
        self.error_message = ""
        self.detected_items = []
        self.matched_products = []
        self.overall_style = ""
        self.mood = ""
        self.occasion = ""
        self.color_palette = []
        self.style_tags = []
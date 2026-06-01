import reflex as rx
import uuid
from lumeria_ai_fashion_mvp.states.product_state import ProductState, Product


class AdminState(rx.State):
    success_message: str = ""

    @rx.event
    async def add_product(self, form_data: dict):
        name = form_data.get("name", "").strip()
        brand = form_data.get("brand", "").strip()
        category = form_data.get("category", "").strip()
        colors_raw = form_data.get("colors", "").strip()
        tags_raw = form_data.get("tags", "").strip()
        image = form_data.get("image", "").strip()
        price_str = form_data.get("price", "0").strip()
        if not name or not brand or (not category) or (not image):
            yield rx.toast("Please fill all required fields", duration=2500)
            return
        try:
            price = float(price_str)
        except ValueError:
            price = 0.0
        colors = [c.strip() for c in colors_raw.split(",") if c.strip()]
        tags = [t.strip() for t in tags_raw.split(",") if t.strip()]
        new_product: Product = {
            "id": f"a{uuid.uuid4().hex[:8]}",
            "name": name,
            "brand": brand,
            "category": category,
            "price": price,
            "image": image,
            "colors": colors or ["Ivory"],
            "tags": tags,
        }
        ps = await self.get_state(ProductState)
        ps.products.append(new_product)
        if category not in ps.categories:
            ps.categories.append(category)
        self.success_message = f"{name} added to the atelier."
        yield rx.toast(f"✓ {name} added to the atelier", duration=2500)
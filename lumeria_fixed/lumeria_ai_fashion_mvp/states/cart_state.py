import reflex as rx
from typing import TypedDict


class CartItem(TypedDict):
    product_id: str
    name: str
    brand: str
    price: float
    image: str
    size: str
    quantity: int


class CartState(rx.State):
    items: list[CartItem] = []
    promo_code: str = ""
    applied_promo: str = ""
    discount_pct: float = 0.0
    wishlist: list[str] = []

    PROMO_CODES: dict[str, float] = {
        "LUMERIA10": 10.0,
        "ATELIER15": 15.0,
        "GOLDEN20": 20.0,
    }

    @rx.event
    def add_to_cart(
        self,
        product_id: str,
        name: str,
        brand: str,
        price: float,
        image: str,
        size: str,
    ):
        for item in self.items:
            if item["product_id"] == product_id and item["size"] == size:
                item["quantity"] += 1
                yield rx.toast(f"Added another {name}", duration=2000)
                return
        self.items.append(
            CartItem(
                product_id=product_id,
                name=name,
                brand=brand,
                price=price,
                image=image,
                size=size,
                quantity=1,
            )
        )
        yield rx.toast(f"{name} added to your atelier", duration=2500)

    @rx.event
    def increment(self, idx: int):
        if 0 <= idx < len(self.items):
            self.items[idx]["quantity"] += 1

    @rx.event
    def decrement(self, idx: int):
        if 0 <= idx < len(self.items):
            if self.items[idx]["quantity"] > 1:
                self.items[idx]["quantity"] -= 1
            else:
                self.items.pop(idx)

    @rx.event
    def remove_item(self, idx: int):
        if 0 <= idx < len(self.items):
            self.items.pop(idx)

    @rx.event
    def set_promo_code(self, val: str):
        self.promo_code = val

    @rx.event
    def apply_promo(self):
        code = self.promo_code.strip().upper()
        if code in self.PROMO_CODES:
            self.applied_promo = code
            self.discount_pct = self.PROMO_CODES[code]
            yield rx.toast(
                f"Promo {code} applied — {self.discount_pct:.0f}% off",
                duration=2500,
            )
        else:
            self.applied_promo = ""
            self.discount_pct = 0.0
            yield rx.toast("Invalid promo code", duration=2500)

    @rx.event
    def toggle_wishlist(self, product_id: str):
        if product_id in self.wishlist:
            self.wishlist.remove(product_id)
        else:
            self.wishlist.append(product_id)

    @rx.var
    def count(self) -> int:
        return sum((it["quantity"] for it in self.items))

    @rx.var
    def subtotal(self) -> float:
        return sum((it["price"] * it["quantity"] for it in self.items))

    @rx.var
    def discount_amount(self) -> float:
        return self.subtotal * (self.discount_pct / 100.0)

    @rx.var
    def shipping(self) -> float:
        if self.subtotal == 0:
            return 0.0
        return 0.0 if self.subtotal >= 500 else 25.0

    @rx.var
    def total(self) -> float:
        return self.subtotal - self.discount_amount + self.shipping

    @rx.var
    def is_empty(self) -> bool:
        return len(self.items) == 0
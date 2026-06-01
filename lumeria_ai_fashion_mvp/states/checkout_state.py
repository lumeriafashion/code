import reflex as rx
import uuid
from lumeria_ai_fashion_mvp.states.cart_state import CartState


class CheckoutState(rx.State):
    placed: bool = False
    order_id: str = ""

    @rx.event
    async def place_order(self, form_data: dict):
        cart = await self.get_state(CartState)
        if not cart.items:
            yield rx.toast("Your bag is empty", duration=2500)
            return
        self.order_id = f"LUM-{uuid.uuid4().hex[:8].upper()}"
        self.placed = True
        cart.items = []
        cart.applied_promo = ""
        cart.discount_pct = 0.0
        cart.promo_code = ""
        yield rx.toast("Order placed successfully", duration=3000)

    @rx.event
    def reset_checkout(self):
        self.placed = False
        self.order_id = ""
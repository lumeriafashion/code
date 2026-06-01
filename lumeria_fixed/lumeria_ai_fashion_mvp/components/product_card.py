import reflex as rx
from lumeria_ai_fashion_mvp.states.product_state import Product
from lumeria_ai_fashion_mvp.states.cart_state import CartState


def product_card(p: Product) -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.el.img(
                src=p["image"],
                class_name="w-full h-full object-cover transition-transform duration-[1200ms] ease-out group-hover:scale-[1.04]",
            ),
            rx.el.div(
                class_name="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"
            ),
            rx.el.button(
                rx.cond(
                    CartState.wishlist.contains(p["id"]),
                    rx.icon(
                        "heart",
                        size=16,
                        class_name="text-amber-200 fill-amber-200",
                    ),
                    rx.icon("heart", size=16),
                ),
                on_click=CartState.toggle_wishlist(
                    p["id"]
                ).prevent_default.stop_propagation,
                type="button",
                class_name="absolute top-4 right-4 w-9 h-9 flex items-center justify-center bg-black/40 backdrop-blur-md text-stone-100 hover:text-amber-200 hover:bg-black/60 transition-all duration-300 opacity-100 z-10",
            ),
            rx.el.div(
                "View Piece",
                class_name="absolute bottom-4 left-4 right-4 py-3 bg-stone-50 text-black text-[10px] tracking-[0.3em] uppercase font-light text-center transition-all duration-300 opacity-0 group-hover:opacity-100 translate-y-2 group-hover:translate-y-0",
            ),
            class_name="relative aspect-[3/4] overflow-hidden bg-stone-900",
        ),
        rx.el.div(
            rx.el.p(
                p["brand"],
                class_name="text-[9px] tracking-[0.3em] uppercase text-amber-200/70 font-light mb-2",
            ),
            rx.el.h3(
                p["name"],
                class_name="font-['Cormorant_Garamond'] text-lg md:text-xl text-stone-100 font-light leading-tight mb-2",
            ),
            rx.el.p(
                f"${p['price']:,.0f}",
                class_name="text-xs tracking-[0.15em] text-stone-300 font-light",
            ),
            class_name="pt-5 pb-2",
        ),
        href=f"/product/{p['id']}",
        class_name="group cursor-pointer block",
    )
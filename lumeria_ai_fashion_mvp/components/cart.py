import reflex as rx
from lumeria_ai_fashion_mvp.states.cart_state import CartState, CartItem


def cart_row(item: CartItem, idx: int) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.img(
                src=item["image"],
                class_name="w-full h-full object-cover",
            ),
            class_name="relative aspect-[3/4] w-24 sm:w-28 md:w-36 overflow-hidden bg-stone-900 shrink-0",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        item["brand"],
                        class_name="text-[10px] tracking-[0.35em] uppercase text-amber-200/70 font-light mb-2",
                    ),
                    rx.el.h3(
                        item["name"],
                        class_name="font-['Cormorant_Garamond'] text-lg md:text-2xl text-stone-100 font-light leading-tight mb-2",
                    ),
                    rx.el.p(
                        f"Size: {item['size']}",
                        class_name="text-[10px] tracking-[0.3em] uppercase text-stone-500 font-light",
                    ),
                ),
                rx.el.button(
                    rx.icon("x", size=16),
                    on_click=CartState.remove_item(idx),
                    aria_label="Remove item",
                    class_name="text-stone-500 hover:text-amber-200 transition-colors p-1 -mr-1",
                ),
                class_name="flex items-start justify-between mb-4 md:mb-6 gap-3",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.button(
                        rx.icon("minus", size=12),
                        on_click=CartState.decrement(idx),
                        aria_label="Decrease quantity",
                        class_name="w-10 h-10 flex items-center justify-center border border-stone-700 text-stone-300 hover:border-amber-200 hover:text-amber-200 transition-all",
                    ),
                    rx.el.span(
                        item["quantity"].to_string(),
                        class_name="w-10 text-center text-sm font-light text-stone-100 tracking-wider",
                    ),
                    rx.el.button(
                        rx.icon("plus", size=12),
                        on_click=CartState.increment(idx),
                        aria_label="Increase quantity",
                        class_name="w-10 h-10 flex items-center justify-center border border-stone-700 text-stone-300 hover:border-amber-200 hover:text-amber-200 transition-all",
                    ),
                    class_name="flex items-center",
                ),
                rx.el.p(
                    f"${item['price'] * item['quantity']:,.0f}",
                    class_name="text-sm tracking-[0.2em] text-stone-100 font-light",
                ),
                class_name="flex items-center justify-between gap-3",
            ),
            class_name="flex-1 flex flex-col justify-between min-w-0",
        ),
        class_name="flex gap-4 md:gap-8 py-6 md:py-8 border-b border-stone-800",
    )


def order_summary() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Order Summary",
            class_name="font-['Cormorant_Garamond'] text-3xl text-stone-100 font-light italic mb-8",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    "Subtotal",
                    class_name="text-[10px] tracking-[0.3em] uppercase text-stone-400 font-light",
                ),
                rx.el.span(
                    f"${CartState.subtotal:,.2f}",
                    class_name="text-sm text-stone-100 font-light tracking-wider",
                ),
                class_name="flex justify-between items-center py-3",
            ),
            rx.cond(
                CartState.discount_pct > 0,
                rx.el.div(
                    rx.el.span(
                        f"Discount ({CartState.applied_promo})",
                        class_name="text-[10px] tracking-[0.3em] uppercase text-amber-200 font-light",
                    ),
                    rx.el.span(
                        f"− ${CartState.discount_amount:,.2f}",
                        class_name="text-sm text-amber-200 font-light tracking-wider",
                    ),
                    class_name="flex justify-between items-center py-3",
                ),
                rx.fragment(),
            ),
            rx.el.div(
                rx.el.span(
                    "Shipping",
                    class_name="text-[10px] tracking-[0.3em] uppercase text-stone-400 font-light",
                ),
                rx.el.span(
                    rx.cond(
                        CartState.shipping == 0,
                        "Complimentary",
                        f"${CartState.shipping:,.2f}",
                    ),
                    class_name="text-sm text-stone-100 font-light tracking-wider",
                ),
                class_name="flex justify-between items-center py-3 border-b border-stone-800",
            ),
            rx.el.div(
                rx.el.span(
                    "Total",
                    class_name="text-[10px] tracking-[0.4em] uppercase text-stone-100 font-light",
                ),
                rx.el.span(
                    f"${CartState.total:,.2f}",
                    class_name="font-['Cormorant_Garamond'] text-2xl text-amber-200 font-light italic",
                ),
                class_name="flex justify-between items-center py-5",
            ),
            class_name="mb-6",
        ),
        rx.el.div(
            rx.el.p(
                "PROMOTIONAL CODE",
                class_name="text-[10px] tracking-[0.4em] uppercase text-stone-500 font-light mb-3",
            ),
            rx.el.div(
                rx.el.input(
                    placeholder="Enter code",
                    default_value=CartState.promo_code,
                    on_change=CartState.set_promo_code.debounce(300),
                    class_name="flex-1 bg-transparent border border-stone-700 px-4 py-3 text-xs text-stone-100 placeholder-stone-500 focus:outline-none focus:border-amber-200 font-light tracking-wider uppercase",
                ),
                rx.el.button(
                    "Apply",
                    on_click=CartState.apply_promo,
                    type="button",
                    class_name="px-6 py-3 border border-stone-700 text-[10px] tracking-[0.3em] uppercase text-stone-300 hover:border-amber-200 hover:text-amber-200 font-light transition-all",
                ),
                class_name="flex gap-2",
            ),
            rx.el.p(
                "Try LUMERIA10, ATELIER15, or GOLDEN20",
                class_name="text-[9px] tracking-[0.2em] uppercase text-stone-600 font-light mt-3",
            ),
            class_name="mb-8 pt-6 border-t border-stone-800",
        ),
        rx.el.a(
            "Proceed to Checkout",
            rx.icon("arrow-right", size=14, class_name="ml-3"),
            href="/checkout",
            class_name="inline-flex items-center justify-center w-full px-8 py-5 bg-amber-200 text-black text-[10px] tracking-[0.4em] uppercase font-light hover:bg-stone-50 transition-colors duration-500",
        ),
        rx.el.p(
            "Secure checkout · Worldwide express delivery",
            class_name="text-[10px] tracking-[0.3em] uppercase text-stone-500 font-light text-center mt-4",
        ),
        class_name="bg-stone-950 border border-stone-800 p-6 md:p-10",
    )


def empty_cart() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "shopping-bag", size=40, class_name="text-amber-200/60 mb-8"
            ),
            rx.el.h2(
                "Your atelier ",
                rx.el.span("awaits", class_name="italic"),
                class_name="font-['Cormorant_Garamond'] text-5xl md:text-6xl text-stone-100 font-extralight mb-4",
            ),
            rx.el.p(
                "No pieces selected yet. Begin curating your wardrobe.",
                class_name="text-stone-400 font-light tracking-wide mb-10",
            ),
            rx.el.div(
                rx.el.a(
                    "Discover Atelier",
                    href="/discover",
                    class_name="inline-flex items-center justify-center px-10 py-4 bg-amber-200 text-black text-[10px] tracking-[0.4em] uppercase font-light hover:bg-stone-50 transition-colors",
                ),
                rx.el.a(
                    "AI Match",
                    href="/ai-match",
                    class_name="inline-flex items-center justify-center px-10 py-4 border border-stone-700 text-stone-100 text-[10px] tracking-[0.4em] uppercase font-light hover:border-amber-200 hover:text-amber-200 transition-all",
                ),
                class_name="flex flex-col sm:flex-row gap-4 justify-center",
            ),
            class_name="text-center max-w-xl mx-auto py-32",
        )
    )


def cart_page() -> rx.Component:
    return rx.el.div(
        rx.el.section(
            rx.el.div(
                rx.el.p(
                    "YOUR ATELIER",
                    class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200/70 font-light mb-6",
                ),
                rx.el.h1(
                    "Shopping ",
                    rx.el.span("Bag", class_name="italic"),
                    class_name="font-['Cormorant_Garamond'] text-6xl md:text-7xl text-stone-100 font-extralight",
                ),
                class_name="max-w-[1600px] mx-auto px-5 md:px-12 pt-12 md:pt-20 pb-8 md:pb-12",
            ),
        ),
        rx.cond(
            CartState.is_empty,
            empty_cart(),
            rx.el.section(
                rx.el.div(
                    rx.el.div(
                        rx.foreach(
                            CartState.items,
                            lambda item, idx: cart_row(item, idx),
                        ),
                        class_name="md:col-span-2",
                    ),
                    rx.el.div(
                        order_summary(),
                        class_name="md:col-span-1",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-3 gap-10 md:gap-12 lg:gap-16",
                ),
                class_name="max-w-[1600px] mx-auto px-5 md:px-12 pb-20 md:pb-32",
            ),
        ),
    )
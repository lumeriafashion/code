import reflex as rx
from lumeria_ai_fashion_mvp.states.cart_state import CartState
from lumeria_ai_fashion_mvp.states.nav_state import NavState


def nav_link(label: str, href: str) -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        class_name="text-[11px] tracking-[0.25em] uppercase text-stone-300 hover:text-amber-200 focus:text-amber-200 focus:outline-none transition-colors duration-300 font-light",
    )


def mobile_nav_link(label: str, href: str) -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        on_click=NavState.close_mobile,
        class_name="block py-5 text-base tracking-[0.3em] uppercase text-stone-100 font-light border-b border-stone-800 hover:text-amber-200 transition-colors",
    )


def mobile_drawer() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            on_click=NavState.close_mobile,
            class_name=rx.cond(
                NavState.mobile_open,
                "fixed inset-0 bg-black/80 backdrop-blur-sm z-40 md:hidden transition-opacity duration-300 opacity-100",
                "fixed inset-0 bg-black/80 backdrop-blur-sm z-40 md:hidden transition-opacity duration-300 opacity-0 pointer-events-none",
            ),
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "LUMERIA",
                        class_name="font-['Cormorant_Garamond'] text-2xl tracking-[0.3em] text-stone-100 font-light",
                    ),
                    rx.el.p(
                        "AI ATELIER",
                        class_name="text-[9px] tracking-[0.4em] text-amber-200/70 mt-0.5 font-light",
                    ),
                ),
                rx.el.button(
                    rx.icon("x", size=22),
                    on_click=NavState.toggle_mobile,
                    aria_label="Close menu",
                    class_name="text-stone-200 hover:text-amber-200 p-2 -mr-2",
                ),
                class_name="flex items-start justify-between mb-10",
            ),
            rx.el.nav(
                mobile_nav_link("Home", "/"),
                mobile_nav_link("Discover", "/discover"),
                mobile_nav_link("AI Match", "/ai-match"),
                mobile_nav_link("AI Stylist", "/ai-stylist"),
                mobile_nav_link("Cart", "/cart"),
                mobile_nav_link("Atelier", "/admin"),
                class_name="flex flex-col",
            ),
            rx.el.div(
                rx.el.p(
                    "Complimentary shipping on orders over $500",
                    class_name="text-[10px] tracking-[0.3em] uppercase text-stone-500 font-light leading-loose",
                ),
                class_name="mt-12 pt-8 border-t border-stone-800",
            ),
            class_name=rx.cond(
                NavState.mobile_open,
                "fixed top-0 right-0 bottom-0 w-[85%] max-w-sm bg-black border-l border-stone-800 z-50 md:hidden p-8 overflow-y-auto transition-transform duration-300 translate-x-0",
                "fixed top-0 right-0 bottom-0 w-[85%] max-w-sm bg-black border-l border-stone-800 z-50 md:hidden p-8 overflow-y-auto transition-transform duration-300 translate-x-full",
            ),
        ),
    )


def navbar() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.p(
                "Complimentary shipping on orders over $500 · Atelier appointments available",
                class_name="text-[9px] md:text-[10px] tracking-[0.25em] md:tracking-[0.3em] uppercase text-stone-400 text-center py-2 px-4 font-light",
            ),
            class_name="border-b border-stone-800/50 bg-black",
        ),
        rx.el.nav(
            rx.el.div(
                rx.el.div(
                    nav_link("Discover", "/discover"),
                    nav_link("AI Match", "/ai-match"),
                    nav_link("AI Stylist", "/ai-stylist"),
                    nav_link("Atelier", "/admin"),
                    class_name="hidden md:flex items-center gap-10 flex-1",
                ),
                rx.el.button(
                    rx.icon("menu", size=22),
                    on_click=NavState.toggle_mobile,
                    aria_label="Open menu",
                    class_name="md:hidden text-stone-200 hover:text-amber-200 p-2 -ml-2 flex-shrink-0",
                ),
                rx.el.a(
                    rx.el.h1(
                        "LUMERIA",
                        class_name="font-['Cormorant_Garamond'] text-2xl md:text-4xl tracking-[0.3em] text-stone-100 font-light",
                    ),
                    rx.el.p(
                        "AI ATELIER",
                        class_name="text-[8px] md:text-[9px] tracking-[0.4em] text-amber-200/70 text-center mt-0.5 font-light",
                    ),
                    href="/",
                    class_name="flex flex-col items-center",
                ),
                rx.el.div(
                    rx.el.button(
                        rx.icon("search", size=18),
                        aria_label="Search",
                        class_name="hidden md:flex text-stone-300 hover:text-amber-200 transition-colors p-2",
                    ),
                    rx.el.button(
                        rx.icon("user", size=18),
                        aria_label="Account",
                        class_name="hidden md:flex text-stone-300 hover:text-amber-200 transition-colors p-2",
                    ),
                    rx.el.button(
                        rx.icon("heart", size=18),
                        aria_label="Wishlist",
                        class_name="hidden md:flex text-stone-300 hover:text-amber-200 transition-colors p-2",
                    ),
                    rx.el.a(
                        rx.icon("shopping-bag", size=20),
                        rx.cond(
                            CartState.count > 0,
                            rx.el.span(
                                CartState.count.to_string(),
                                class_name="absolute -top-0.5 -right-1.5 text-[9px] text-amber-200 bg-black px-1 font-medium",
                            ),
                            rx.fragment(),
                        ),
                        href="/cart",
                        aria_label="Shopping bag",
                        class_name="text-stone-300 hover:text-amber-200 transition-colors relative p-2",
                    ),
                    class_name="flex items-center gap-2 md:gap-4 flex-shrink-0",
                ),
                class_name="max-w-[1600px] mx-auto px-5 md:px-12 py-4 md:py-6 flex items-center justify-between gap-4",
            ),
            class_name="bg-black/95 backdrop-blur-xl border-b border-stone-800/50 sticky top-0 z-30",
        ),
        mobile_drawer(),
    )
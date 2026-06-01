import reflex as rx
from lumeria_ai_fashion_mvp.states.product_state import ProductState
from lumeria_ai_fashion_mvp.components.product_card import product_card


def category_pill(cat: str) -> rx.Component:
    return rx.el.button(
        cat,
        on_click=lambda: ProductState.set_category(cat),
        class_name=rx.cond(
            ProductState.selected_category == cat,
            "shrink-0 whitespace-nowrap px-4 md:px-5 py-2.5 text-[10px] tracking-[0.3em] uppercase font-light border border-amber-200 text-amber-200 transition-all duration-300",
            "shrink-0 whitespace-nowrap px-4 md:px-5 py-2.5 text-[10px] tracking-[0.3em] uppercase font-light border border-stone-700 text-stone-400 hover:text-stone-100 hover:border-stone-500 transition-all duration-300",
        ),
    )


def discover_page() -> rx.Component:
    return rx.el.div(
        rx.el.section(
            rx.el.div(
                rx.el.p(
                    "THE EDIT",
                    class_name="text-[10px] tracking-[0.4em] md:tracking-[0.5em] uppercase text-amber-200/70 font-light mb-5",
                ),
                rx.el.h1(
                    "Discover ",
                    rx.el.span("Lumeria", class_name="italic"),
                    class_name="font-['Cormorant_Garamond'] text-5xl sm:text-6xl md:text-8xl text-stone-100 font-extralight mb-5 md:mb-6",
                ),
                rx.el.p(
                    "A curated atelier of pieces, intelligently catalogued by silhouette, palette, and mood.",
                    class_name="text-stone-400 font-light max-w-xl tracking-wide leading-relaxed text-sm md:text-base",
                ),
                class_name="max-w-[1600px] mx-auto px-5 md:px-12 pt-12 md:pt-20 pb-10 md:pb-16",
            ),
        ),
        rx.el.section(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "search", size=14, class_name="text-stone-500 mr-3"
                        ),
                        rx.el.input(
                            placeholder="Search the atelier...",
                            on_change=ProductState.set_search.debounce(400),
                            aria_label="Search products",
                            class_name="flex-1 bg-transparent text-stone-100 placeholder-stone-500 focus:outline-none text-sm font-light tracking-wide",
                        ),
                        class_name="flex items-center border-b border-stone-700 focus-within:border-amber-200 pb-3 max-w-md transition-colors",
                    ),
                    class_name="mb-8 md:mb-10",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.foreach(ProductState.categories, category_pill),
                        class_name="flex gap-3 pb-2",
                    ),
                    class_name="mb-10 md:mb-16 -mx-5 md:mx-0 px-5 md:px-0 overflow-x-auto scrollbar-hide",
                ),
                rx.el.div(
                    rx.foreach(ProductState.filtered, product_card),
                    class_name="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 md:gap-8",
                ),
                rx.cond(
                    ProductState.filtered.length() == 0,
                    rx.el.div(
                        rx.icon(
                            "search-x",
                            size=32,
                            class_name="text-stone-600 mx-auto mb-6",
                        ),
                        rx.el.p(
                            "No pieces match your selection.",
                            class_name="font-['Cormorant_Garamond'] text-2xl md:text-3xl italic text-stone-400 font-light mb-3",
                        ),
                        rx.el.p(
                            "Try a different category or refine your search.",
                            class_name="text-[10px] tracking-[0.3em] uppercase text-stone-500 font-light",
                        ),
                        class_name="py-24 md:py-32 text-center",
                    ),
                    rx.fragment(),
                ),
                class_name="max-w-[1600px] mx-auto px-5 md:px-12 pb-20 md:pb-32",
            ),
        ),
    )
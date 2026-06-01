import reflex as rx
from lumeria_ai_fashion_mvp.states.product_state import ProductState, Product
from lumeria_ai_fashion_mvp.states.cart_state import CartState
from lumeria_ai_fashion_mvp.components.product_card import product_card


def thumb(idx: int, src: str) -> rx.Component:
    return rx.el.button(
        rx.el.img(src=src, class_name="w-full h-full object-cover"),
        on_click=ProductState.set_active_image_idx(idx),
        class_name=rx.cond(
            ProductState.active_image_idx == idx,
            "relative aspect-[3/4] overflow-hidden border border-amber-200 transition-all",
            "relative aspect-[3/4] overflow-hidden border border-stone-800 hover:border-stone-600 transition-all",
        ),
    )


def size_pill(s: str) -> rx.Component:
    return rx.el.button(
        s,
        on_click=ProductState.set_selected_size(s),
        type="button",
        aria_label=f"Select size {s}",
        class_name=rx.cond(
            ProductState.selected_size == s,
            "min-w-[3.25rem] min-h-[3rem] py-3 text-[11px] tracking-[0.25em] uppercase border border-amber-200 text-amber-200 font-light transition-all",
            "min-w-[3.25rem] min-h-[3rem] py-3 text-[11px] tracking-[0.25em] uppercase border border-stone-700 text-stone-300 hover:border-stone-500 hover:text-stone-100 font-light transition-all",
        ),
    )


def color_swatch(c: str) -> rx.Component:
    return rx.el.div(
        rx.el.span(
            c,
            class_name="text-[10px] tracking-[0.2em] uppercase text-stone-300 font-light",
        ),
        class_name="px-3 py-1.5 border border-stone-700",
    )


def tag_pill(t: str) -> rx.Component:
    return rx.el.span(
        t,
        class_name="text-[10px] tracking-[0.25em] uppercase text-amber-200/70 border border-amber-200/30 px-3 py-1 font-light",
    )


def gallery() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.img(
                src=ProductState.active_image,
                class_name="w-full h-full object-cover",
            ),
            class_name="relative aspect-[3/4] overflow-hidden bg-stone-900 mb-3",
        ),
        rx.el.div(
            rx.foreach(
                ProductState.current_gallery,
                lambda src, idx: thumb(idx, src),
            ),
            class_name="grid grid-cols-4 gap-3",
        ),
    )


def detail_meta(p: Product) -> rx.Component:
    return rx.el.div(
        rx.el.p(
            p["brand"],
            class_name="text-[10px] tracking-[0.4em] uppercase text-amber-200/70 font-light mb-4",
        ),
        rx.el.h1(
            p["name"],
            class_name="font-['Cormorant_Garamond'] text-3xl sm:text-4xl md:text-5xl text-stone-100 font-extralight leading-tight mb-5 md:mb-6",
        ),
        rx.el.p(
            f"${p['price']:,.0f}",
            class_name="text-lg tracking-[0.2em] text-stone-200 font-light mb-8",
        ),
        rx.el.div(class_name="h-px bg-stone-800 mb-8"),
        rx.el.div(
            rx.el.p(
                "An exquisite piece from the Lumeria atelier. Crafted with rare materials and the silent precision of master artisans, this garment reflects the maison's devotion to timeless silhouette and quiet luxury.",
                class_name="text-sm text-stone-400 font-light leading-loose tracking-wide",
            ),
            class_name="mb-10",
        ),
        rx.el.div(
            rx.el.p(
                "COLOUR",
                class_name="text-[10px] tracking-[0.4em] uppercase text-stone-500 font-light mb-3",
            ),
            rx.el.div(
                rx.foreach(p["colors"], color_swatch),
                class_name="flex flex-wrap gap-2",
            ),
            class_name="mb-8",
        ),
        rx.cond(
            p["tags"].length() > 0,
            rx.el.div(
                rx.el.p(
                    "STYLE",
                    class_name="text-[10px] tracking-[0.4em] uppercase text-stone-500 font-light mb-3",
                ),
                rx.el.div(
                    rx.foreach(p["tags"], tag_pill),
                    class_name="flex flex-wrap gap-2",
                ),
                class_name="mb-8",
            ),
            rx.fragment(),
        ),
        rx.el.div(
            rx.el.p(
                "SIZE",
                class_name="text-[10px] tracking-[0.4em] uppercase text-stone-500 font-light mb-3",
            ),
            rx.el.div(
                rx.foreach(ProductState.sizes, size_pill),
                class_name="flex flex-wrap gap-2",
            ),
            class_name="mb-10",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("shopping-bag", size=14, class_name="mr-3"),
                "Add to Atelier",
                on_click=CartState.add_to_cart(
                    p["id"],
                    p["name"],
                    p["brand"],
                    p["price"],
                    p["image"],
                    ProductState.selected_size,
                ),
                class_name="flex-1 inline-flex items-center justify-center px-8 py-4 bg-amber-200 text-black text-[10px] tracking-[0.4em] uppercase font-light hover:bg-stone-50 transition-colors duration-500",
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
                on_click=CartState.toggle_wishlist(p["id"]),
                class_name="w-14 h-14 flex items-center justify-center border border-stone-700 text-stone-300 hover:border-amber-200 hover:text-amber-200 transition-all",
            ),
            class_name="flex gap-3 mb-10",
        ),
        rx.el.div(
            detail_block(
                "MAISON ATELIER", "Hand-crafted in Milano by master artisans."
            ),
            detail_block(
                "MATERIAL",
                "Premium fabrics sourced from heritage Italian mills.",
            ),
            detail_block(
                "CARE", "Professional dry clean only. Store with care."
            ),
            detail_block(
                "SHIPPING",
                "Complimentary express shipping on orders over $500.",
            ),
            class_name="space-y-1 border-t border-stone-800 pt-6",
        ),
    )


def detail_block(label: str, text: str) -> rx.Component:
    return rx.el.details(
        rx.el.summary(
            rx.el.span(
                label,
                class_name="text-[10px] tracking-[0.4em] uppercase text-stone-300 font-light",
            ),
            rx.icon("plus", size=14, class_name="text-stone-500"),
            class_name="flex items-center justify-between py-4 cursor-pointer list-none border-b border-stone-800",
        ),
        rx.el.p(
            text,
            class_name="text-sm text-stone-400 font-light leading-loose tracking-wide py-4",
        ),
        class_name="group",
    )


def related_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "MORE FROM THE ATELIER",
                    class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200/70 font-light mb-4",
                ),
                rx.el.h2(
                    "You may also ",
                    rx.el.span("desire", class_name="italic"),
                    class_name="font-['Cormorant_Garamond'] text-4xl md:text-5xl text-stone-100 font-extralight",
                ),
                class_name="mb-12",
            ),
            rx.el.div(
                rx.foreach(ProductState.related_products, product_card),
                class_name="grid grid-cols-2 md:grid-cols-4 gap-4 md:gap-8",
            ),
            class_name="max-w-[1600px] mx-auto px-5 md:px-12 py-16 md:py-24 border-t border-stone-800/50",
        ),
        class_name="bg-stone-950",
    )


def product_detail_page() -> rx.Component:
    return rx.el.div(
        rx.el.section(
            rx.el.div(
                rx.el.a(
                    rx.icon("arrow-left", size=12, class_name="mr-2"),
                    "Back to Discover",
                    href="/discover",
                    class_name="inline-flex items-center text-[10px] tracking-[0.3em] uppercase text-stone-400 hover:text-amber-200 font-light mb-12 transition-colors",
                ),
                rx.el.div(
                    gallery(),
                    detail_meta(ProductState.current_product),
                    class_name="grid grid-cols-1 md:grid-cols-2 gap-10 md:gap-12 lg:gap-20",
                ),
                class_name="max-w-[1600px] mx-auto px-5 md:px-12 py-10 md:py-16",
            ),
        ),
        related_section(),
    )
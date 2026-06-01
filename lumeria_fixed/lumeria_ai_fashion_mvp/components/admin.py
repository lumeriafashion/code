import reflex as rx
from lumeria_ai_fashion_mvp.states.admin_state import AdminState
from lumeria_ai_fashion_mvp.states.product_state import ProductState

ADMIN_CATEGORIES = [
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


def admin_field(
    label: str,
    name: str,
    placeholder: str = "",
    type_: str = "text",
    required: bool = True,
    helper: str = "",
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            class_name="block text-[10px] tracking-[0.4em] uppercase text-stone-500 font-light mb-2",
        ),
        rx.el.input(
            name=name,
            placeholder=placeholder,
            type=type_,
            required=required,
            class_name="w-full bg-transparent border border-stone-700 px-4 py-3 text-sm text-stone-100 placeholder-stone-600 focus:outline-none focus:border-amber-200 font-light tracking-wide",
        ),
        rx.cond(
            helper != "",
            rx.el.p(
                helper,
                class_name="text-[10px] tracking-[0.15em] text-stone-600 font-light mt-2",
            ),
            rx.fragment(),
        ),
    )


def admin_select(label: str, name: str, options: list[str]) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            class_name="block text-[10px] tracking-[0.4em] uppercase text-stone-500 font-light mb-2",
        ),
        rx.el.div(
            rx.el.select(
                rx.foreach(
                    options,
                    lambda o: rx.el.option(o, value=o),
                ),
                name=name,
                required=True,
                class_name="w-full bg-transparent border border-stone-700 px-4 py-3 text-sm text-stone-100 focus:outline-none focus:border-amber-200 font-light tracking-wide appearance-none cursor-pointer",
            ),
            rx.icon(
                "chevron-down",
                size=14,
                class_name="absolute right-4 top-1/2 -translate-y-1/2 text-stone-500 pointer-events-none",
            ),
            class_name="relative",
        ),
    )


def admin_form() -> rx.Component:
    return rx.el.form(
        rx.el.div(
            admin_field("Piece Name", "name", "Silk Cascade Slip Dress"),
            admin_field("Brand", "brand", "Maison Lumiere"),
            class_name="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6",
        ),
        rx.el.div(
            admin_select("Category", "category", ADMIN_CATEGORIES),
            admin_field(
                "Price (USD)",
                "price",
                "1290",
                "number",
            ),
            class_name="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6",
        ),
        rx.el.div(
            admin_field(
                "Colors",
                "colors",
                "Champagne, Ivory",
                helper="Comma separated colors",
            ),
            admin_field(
                "Style Tags",
                "tags",
                "evening, silk, luxury",
                helper="Comma separated style tags for AI matching",
            ),
            class_name="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6",
        ),
        rx.el.div(
            admin_field(
                "Inventory",
                "inventory",
                "12",
                "number",
                required=False,
                helper="Stock quantity (optional)",
            ),
            admin_field(
                "Image URL",
                "image",
                "https://images.unsplash.com/...",
                helper="Use a portrait fashion image (3:4 ratio)",
            ),
            class_name="grid grid-cols-1 md:grid-cols-2 gap-6 mb-10",
        ),
        rx.el.button(
            rx.icon("plus", size=12, class_name="mr-3"),
            "Add to the Atelier",
            type="submit",
            class_name="inline-flex items-center justify-center px-10 py-4 bg-amber-200 text-black text-[10px] tracking-[0.4em] uppercase font-light hover:bg-stone-50 transition-colors",
        ),
        on_submit=AdminState.add_product,
        reset_on_submit=True,
        class_name="bg-stone-950 border border-stone-800 p-6 md:p-12",
    )


def recent_products() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Atelier Inventory",
                class_name="font-['Cormorant_Garamond'] text-3xl text-stone-100 font-light italic",
            ),
            rx.el.p(
                ProductState.products.length().to_string() + " pieces",
                class_name="text-[10px] tracking-[0.4em] uppercase text-amber-200/70 font-light",
            ),
            class_name="flex items-end justify-between mb-8",
        ),
        rx.el.div(
            rx.foreach(
                ProductState.products,
                lambda p: rx.el.div(
                    rx.el.div(
                        rx.el.img(
                            src=p["image"],
                            class_name="w-full h-full object-cover",
                        ),
                        class_name="w-16 aspect-[3/4] overflow-hidden bg-stone-900 shrink-0",
                    ),
                    rx.el.div(
                        rx.el.p(
                            p["brand"],
                            class_name="text-[9px] tracking-[0.3em] uppercase text-amber-200/70 font-light mb-1",
                        ),
                        rx.el.p(
                            p["name"],
                            class_name="font-['Cormorant_Garamond'] text-base text-stone-100 font-light leading-tight mb-1",
                        ),
                        rx.el.p(
                            p["category"],
                            class_name="text-[10px] tracking-[0.3em] uppercase text-stone-500 font-light",
                        ),
                        class_name="flex-1",
                    ),
                    rx.el.p(
                        f"${p['price']:,.0f}",
                        class_name="text-sm tracking-[0.2em] text-stone-200 font-light",
                    ),
                    class_name="flex items-center gap-4 py-4 border-b border-stone-800/60",
                ),
            ),
            class_name="bg-stone-950 border border-stone-800 p-6 md:p-8 max-h-[600px] overflow-y-auto",
        ),
    )


def admin_page() -> rx.Component:
    return rx.el.div(
        rx.el.section(
            rx.el.div(
                rx.el.p(
                    "ATELIER · ADMIN",
                    class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200/70 font-light mb-6",
                ),
                rx.el.h1(
                    "Curate the ",
                    rx.el.span("Collection", class_name="italic"),
                    class_name="font-['Cormorant_Garamond'] text-5xl sm:text-6xl md:text-7xl text-stone-100 font-extralight mb-5 md:mb-6",
                ),
                rx.el.p(
                    "Add new pieces to the Lumeria atelier. All entries are immediately available for browsing and AI matching.",
                    class_name="text-stone-400 font-light tracking-wide max-w-xl text-sm md:text-base",
                ),
                class_name="max-w-[1600px] mx-auto px-5 md:px-12 pt-12 md:pt-20 pb-8 md:pb-12",
            ),
        ),
        rx.el.section(
            rx.el.div(
                rx.el.div(
                    admin_form(),
                    class_name="md:col-span-2",
                ),
                rx.el.div(
                    recent_products(),
                    class_name="md:col-span-1",
                ),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-8 md:gap-10",
            ),
            class_name="max-w-[1600px] mx-auto px-5 md:px-12 pb-20 md:pb-32",
        ),
    )
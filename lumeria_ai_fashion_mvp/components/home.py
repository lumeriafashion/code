import reflex as rx
from lumeria_ai_fashion_mvp.states.product_state import ProductState
from lumeria_ai_fashion_mvp.components.product_card import product_card


def hero() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.img(
                src="https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=2400&q=85",
                class_name="absolute inset-0 w-full h-full object-cover",
            ),
            rx.el.div(
                class_name="absolute inset-0 bg-gradient-to-b from-black/40 via-black/20 to-black/80"
            ),
            rx.el.div(
                rx.el.p(
                    "AUTUMN · WINTER · MMXXV",
                    class_name="text-[9px] md:text-[10px] tracking-[0.4em] md:tracking-[0.5em] uppercase text-amber-200 font-light mb-6 md:mb-8",
                ),
                rx.el.h1(
                    rx.el.span(
                        "The Art of", class_name="block italic font-extralight"
                    ),
                    rx.el.span("Intelligent Style", class_name="block"),
                    class_name="font-['Cormorant_Garamond'] text-5xl sm:text-6xl md:text-8xl lg:text-9xl text-stone-50 font-light leading-[0.95] mb-6 md:mb-8",
                ),
                rx.el.p(
                    "Where artificial intelligence meets haute couture. Upload an inspiration — discover its luxury counterpart.",
                    class_name="text-sm md:text-base text-stone-200 font-light max-w-xl leading-relaxed mb-8 md:mb-12 tracking-wide",
                ),
                rx.el.div(
                    rx.el.a(
                        rx.el.span("Begin AI Match"),
                        rx.icon("sparkles", size=14, class_name="ml-3"),
                        href="/ai-match",
                        class_name="inline-flex items-center justify-center px-8 md:px-10 py-4 bg-amber-200 text-black text-[10px] tracking-[0.35em] md:tracking-[0.4em] uppercase font-light hover:bg-stone-50 transition-colors duration-500",
                    ),
                    rx.el.a(
                        "Explore Edit",
                        href="/discover",
                        class_name="inline-flex items-center justify-center px-8 md:px-10 py-4 border border-stone-300/50 text-stone-100 text-[10px] tracking-[0.35em] md:tracking-[0.4em] uppercase font-light hover:border-amber-200 hover:text-amber-200 transition-all duration-500",
                    ),
                    class_name="flex flex-col sm:flex-row gap-3 sm:gap-4",
                ),
                class_name="relative z-10 max-w-[1600px] mx-auto px-5 md:px-12 h-full flex flex-col justify-end pb-16 md:pb-32",
            ),
            class_name="relative h-[90vh] md:h-[100vh] overflow-hidden",
        ),
    )


def ai_promo() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "THE LUMERIA INTELLIGENCE",
                    class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200/70 font-light mb-6",
                ),
                rx.el.h2(
                    rx.el.span("Upload. ", class_name="italic"),
                    "Discover.",
                    rx.el.span(" Acquire.", class_name="italic"),
                    class_name="font-['Cormorant_Garamond'] text-5xl md:text-7xl text-stone-100 font-extralight leading-tight mb-8",
                ),
                rx.el.p(
                    "Our proprietary vision intelligence reads the soul of any image — silhouette, palette, fabric, mood — and curates pieces from the Lumeria atelier that echo its essence.",
                    class_name="text-stone-400 font-light leading-loose max-w-md mb-10 tracking-wide",
                ),
                rx.el.a(
                    "Try AI Match",
                    rx.icon("arrow-right", size=14, class_name="ml-3"),
                    href="/ai-match",
                    class_name="inline-flex items-center text-amber-200 text-[10px] tracking-[0.4em] uppercase font-light border-b border-amber-200/40 pb-2 hover:border-amber-200 transition-all",
                ),
                class_name="flex flex-col justify-center",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.img(
                        src="https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=1200&q=85",
                        class_name="w-full h-full object-cover",
                    ),
                    rx.el.div(
                        class_name="absolute inset-0 bg-gradient-to-tr from-black/40 to-transparent"
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "sparkles",
                                size=12,
                                class_name="text-amber-200 mr-2",
                            ),
                            rx.el.span(
                                "AI ANALYSIS",
                                class_name="text-[9px] tracking-[0.4em] text-amber-200 font-light",
                            ),
                            class_name="flex items-center mb-3",
                        ),
                        rx.el.p(
                            "Silk · Champagne · Evening",
                            class_name="font-['Cormorant_Garamond'] text-2xl text-stone-50 italic font-light",
                        ),
                        class_name="absolute bottom-8 left-8 right-8 backdrop-blur-md bg-black/30 p-6 border border-amber-200/20",
                    ),
                    class_name="relative aspect-[4/5] overflow-hidden",
                ),
            ),
            class_name="grid grid-cols-1 md:grid-cols-2 gap-12 md:gap-24 max-w-[1600px] mx-auto px-5 md:px-12 py-20 md:py-32",
        ),
        class_name="bg-stone-950",
    )


def trending_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "THIS SEASON",
                    class_name="text-[10px] tracking-[0.4em] md:tracking-[0.5em] uppercase text-amber-200/70 font-light mb-4",
                ),
                rx.el.h2(
                    "Trending in the ",
                    rx.el.span("Atelier", class_name="italic"),
                    class_name="font-['Cormorant_Garamond'] text-4xl md:text-6xl text-stone-100 font-extralight",
                ),
                class_name="flex flex-col items-center text-center mb-12 md:mb-16",
            ),
            rx.el.div(
                rx.foreach(ProductState.trending, product_card),
                class_name="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-3 gap-4 md:gap-10",
            ),
            rx.el.div(
                rx.el.a(
                    "Discover all",
                    rx.icon("arrow-right", size=14, class_name="ml-3"),
                    href="/discover",
                    class_name="inline-flex items-center text-stone-300 hover:text-amber-200 text-[10px] tracking-[0.4em] uppercase font-light border-b border-stone-700 hover:border-amber-200 pb-2 transition-all",
                ),
                class_name="flex justify-center mt-12 md:mt-16",
            ),
            class_name="max-w-[1600px] mx-auto px-5 md:px-12 py-20 md:py-32",
        ),
        class_name="bg-black",
    )


def editorial_strip() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.foreach(
                ProductState.editorials,
                lambda ed: rx.el.div(
                    rx.el.img(
                        src=ed["image"],
                        class_name="absolute inset-0 w-full h-full object-cover transition-transform duration-[1500ms] group-hover:scale-[1.10]",
                    ),
                    rx.el.div(
                        class_name="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent"
                    ),
                    rx.el.div(
                        rx.el.p(
                            ed["subtitle"],
                            class_name="text-[10px] tracking-[0.4em] uppercase text-amber-200 font-light mb-3",
                        ),
                        rx.el.h3(
                            ed["title"],
                            class_name="font-['Cormorant_Garamond'] text-3xl md:text-4xl text-stone-50 font-light italic",
                        ),
                        class_name="absolute bottom-10 left-10 right-10",
                    ),
                    class_name="relative aspect-[3/4] overflow-hidden group cursor-pointer",
                ),
            ),
            class_name="grid grid-cols-1 md:grid-cols-3 gap-1",
        ),
    )


def new_arrivals_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "FRESH FROM MILANO",
                    class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200/70 font-light mb-4",
                ),
                rx.el.h2(
                    "New ",
                    rx.el.span("Arrivals", class_name="italic"),
                    class_name="font-['Cormorant_Garamond'] text-4xl md:text-6xl text-stone-100 font-extralight",
                ),
                class_name="flex flex-col items-center text-center mb-16",
            ),
            rx.el.div(
                rx.foreach(ProductState.new_arrivals, product_card),
                class_name="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-3 gap-4 md:gap-10",
            ),
            class_name="max-w-[1600px] mx-auto px-5 md:px-12 py-20 md:py-32",
        ),
        class_name="bg-stone-950",
    )


def cta_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.img(
                src="https://images.unsplash.com/photo-1525507119028-ed4c629a60a3?w=2000&q=85",
                class_name="absolute inset-0 w-full h-full object-cover",
            ),
            rx.el.div(class_name="absolute inset-0 bg-black/70"),
            rx.el.div(
                rx.el.p(
                    "PRIVATE CONCIERGE",
                    class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200 font-light mb-6",
                ),
                rx.el.h2(
                    rx.el.span("By appointment,", class_name="italic block"),
                    "By intelligence.",
                    class_name="font-['Cormorant_Garamond'] text-4xl sm:text-5xl md:text-7xl text-stone-50 font-extralight leading-tight mb-6 md:mb-8 max-w-3xl",
                ),
                rx.el.p(
                    "Let our AI atelier curate a wardrobe entirely yours. Begin with a single image.",
                    class_name="text-stone-300 font-light max-w-xl mb-8 md:mb-10 tracking-wide leading-relaxed text-sm md:text-base",
                ),
                rx.el.a(
                    "Begin AI Match",
                    rx.icon("sparkles", size=14, class_name="ml-3"),
                    href="/ai-match",
                    class_name="inline-flex items-center px-8 md:px-10 py-4 bg-amber-200 text-black text-[10px] tracking-[0.35em] md:tracking-[0.4em] uppercase font-light hover:bg-stone-50 transition-colors",
                ),
                class_name="relative z-10 max-w-[1600px] mx-auto px-5 md:px-12 py-24 md:py-48",
            ),
            class_name="relative overflow-hidden",
        ),
    )


def home_page() -> rx.Component:
    return rx.el.div(
        hero(),
        ai_promo(),
        trending_section(),
        editorial_strip(),
        new_arrivals_section(),
        cta_section(),
    )
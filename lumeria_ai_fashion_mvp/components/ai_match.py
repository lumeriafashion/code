import reflex as rx
from lumeria_ai_fashion_mvp.states.ai_match_state import AIMatchState, UPLOAD_ID, DetectedItem
from lumeria_ai_fashion_mvp.states.product_state import Product
from lumeria_ai_fashion_mvp.components.product_card import product_card


def upload_zone() -> rx.Component:
    return rx.upload.root(
        rx.el.div(
            rx.icon(
                "cloud-upload",
                size=32,
                class_name="text-amber-200 mb-6",
            ),
            rx.el.p(
                "Drop your inspiration",
                class_name="font-['Cormorant_Garamond'] text-3xl md:text-4xl text-stone-100 font-light italic mb-3",
            ),
            rx.el.p(
                "or click to upload · JPG, PNG, WEBP · max 10MB",
                class_name="text-[10px] tracking-[0.3em] uppercase text-stone-500 font-light",
            ),
            class_name="flex flex-col items-center justify-center py-16 md:py-24 px-6 md:px-12 text-center",
        ),
        id=UPLOAD_ID,
        accept={
            "image/jpeg": [".jpg", ".jpeg"],
            "image/png": [".png"],
            "image/webp": [".webp"],
        },
        max_files=1,
        max_size=10 * 1024 * 1024,
        on_drop=AIMatchState.handle_upload(
            rx.upload_files(upload_id=UPLOAD_ID)
        ),
        class_name="border border-dashed border-stone-700 hover:border-amber-200/60 transition-all duration-500 cursor-pointer bg-stone-950/50 backdrop-blur-sm group",
    )


def loading_state() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.img(
                src=rx.get_upload_url(AIMatchState.uploaded_filename),
                class_name="w-full h-full object-cover",
            ),
            rx.el.div(
                class_name="absolute inset-0 bg-black/50 backdrop-blur-sm"
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        class_name="w-2 h-2 rounded-full bg-amber-200 animate-pulse"
                    ),
                    rx.el.div(
                        class_name="w-2 h-2 rounded-full bg-amber-200 animate-pulse",
                        style={"animation-delay": "0.2s"},
                    ),
                    rx.el.div(
                        class_name="w-2 h-2 rounded-full bg-amber-200 animate-pulse",
                        style={"animation-delay": "0.4s"},
                    ),
                    class_name="flex gap-2 mb-6 justify-center",
                ),
                rx.el.p(
                    "AI ANALYSING",
                    class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200 font-light mb-3 text-center",
                ),
                rx.el.p(
                    "Reading silhouette, palette, fabric...",
                    class_name="font-['Cormorant_Garamond'] text-2xl md:text-3xl text-stone-100 font-light italic text-center",
                ),
                class_name="absolute inset-0 flex flex-col items-center justify-center px-6",
            ),
            class_name="relative aspect-[4/5] max-w-md mx-auto overflow-hidden bg-stone-900",
        ),
    )


def detected_item_card(item: DetectedItem) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.p(
                item["category"],
                class_name="text-[9px] tracking-[0.4em] uppercase text-amber-200 font-light",
            ),
            class_name="mb-3",
        ),
        rx.el.h4(
            item["description"],
            class_name="font-['Cormorant_Garamond'] text-xl text-stone-100 font-light italic leading-tight mb-3",
        ),
        rx.el.div(
            rx.cond(
                item["color"] != "",
                rx.el.span(
                    item["color"],
                    class_name="text-[10px] tracking-[0.25em] uppercase text-stone-300 font-light border border-stone-700 px-2 py-1",
                ),
                rx.fragment(),
            ),
            rx.cond(
                item["material"] != "",
                rx.el.span(
                    item["material"],
                    class_name="text-[10px] tracking-[0.25em] uppercase text-stone-400 font-light border border-stone-800 px-2 py-1",
                ),
                rx.fragment(),
            ),
            class_name="flex flex-wrap gap-2",
        ),
        class_name="bg-stone-950 border border-amber-200/20 p-6",
    )


def palette_chip(c: str) -> rx.Component:
    return rx.el.span(
        c,
        class_name="text-[10px] tracking-[0.3em] uppercase text-stone-200 font-light border border-stone-700 px-3 py-1.5",
    )


def tag_chip(t: str) -> rx.Component:
    return rx.el.span(
        t,
        class_name="text-[10px] tracking-[0.3em] uppercase text-amber-200/80 font-light border border-amber-200/30 px-3 py-1.5",
    )


def result_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.img(
                    src=rx.get_upload_url(AIMatchState.uploaded_filename),
                    class_name="w-full h-full object-cover",
                ),
                class_name="relative aspect-[3/4] overflow-hidden bg-stone-900 border border-stone-800",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "sparkles", size=12, class_name="text-amber-200 mr-2"
                    ),
                    rx.el.p(
                        "AI ANALYSIS",
                        class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200 font-light",
                    ),
                    class_name="flex items-center mb-6",
                ),
                rx.el.h2(
                    AIMatchState.overall_style,
                    class_name="font-['Cormorant_Garamond'] text-4xl md:text-5xl text-stone-100 font-extralight italic leading-tight mb-6",
                ),
                rx.cond(
                    AIMatchState.mood != "",
                    rx.el.div(
                        rx.el.p(
                            "MOOD",
                            class_name="text-[10px] tracking-[0.4em] uppercase text-stone-500 font-light mb-2",
                        ),
                        rx.el.p(
                            AIMatchState.mood,
                            class_name="text-sm text-stone-300 font-light tracking-wide leading-relaxed",
                        ),
                        class_name="mb-5",
                    ),
                    rx.fragment(),
                ),
                rx.cond(
                    AIMatchState.occasion != "",
                    rx.el.div(
                        rx.el.p(
                            "OCCASION",
                            class_name="text-[10px] tracking-[0.4em] uppercase text-stone-500 font-light mb-2",
                        ),
                        rx.el.p(
                            AIMatchState.occasion,
                            class_name="text-sm text-stone-300 font-light tracking-wide leading-relaxed",
                        ),
                        class_name="mb-5",
                    ),
                    rx.fragment(),
                ),
                rx.cond(
                    AIMatchState.color_palette.length() > 0,
                    rx.el.div(
                        rx.el.p(
                            "PALETTE",
                            class_name="text-[10px] tracking-[0.4em] uppercase text-stone-500 font-light mb-3",
                        ),
                        rx.el.div(
                            rx.foreach(
                                AIMatchState.color_palette, palette_chip
                            ),
                            class_name="flex flex-wrap gap-2",
                        ),
                        class_name="mb-5",
                    ),
                    rx.fragment(),
                ),
                rx.cond(
                    AIMatchState.style_tags.length() > 0,
                    rx.el.div(
                        rx.el.p(
                            "STYLE",
                            class_name="text-[10px] tracking-[0.4em] uppercase text-stone-500 font-light mb-3",
                        ),
                        rx.el.div(
                            rx.foreach(AIMatchState.style_tags, tag_chip),
                            class_name="flex flex-wrap gap-2",
                        ),
                        class_name="mb-8",
                    ),
                    rx.fragment(),
                ),
                rx.el.button(
                    rx.icon("rotate-ccw", size=12, class_name="mr-3"),
                    "Try Another Image",
                    on_click=AIMatchState.reset_match,
                    class_name="inline-flex items-center px-8 py-3 border border-stone-700 text-stone-200 text-[10px] tracking-[0.4em] uppercase font-light hover:border-amber-200 hover:text-amber-200 transition-all",
                ),
                class_name="flex flex-col justify-center",
            ),
            class_name="grid grid-cols-1 md:grid-cols-2 gap-10 md:gap-12 lg:gap-16 mb-16 md:mb-20",
        ),
        rx.cond(
            AIMatchState.detected_items.length() > 0,
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        "DETECTED PIECES",
                        class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200/70 font-light mb-4",
                    ),
                    rx.el.h3(
                        "Outfit ",
                        rx.el.span("Composition", class_name="italic"),
                        class_name="font-['Cormorant_Garamond'] text-4xl md:text-5xl text-stone-100 font-extralight",
                    ),
                    class_name="mb-10",
                ),
                rx.el.div(
                    rx.foreach(AIMatchState.detected_items, detected_item_card),
                    class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 md:gap-5 mb-16 md:mb-20",
                ),
            ),
            rx.fragment(),
        ),
        rx.cond(
            AIMatchState.matched_products.length() > 0,
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        "CURATED FOR YOU",
                        class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200/70 font-light mb-4",
                    ),
                    rx.el.h3(
                        "From the ",
                        rx.el.span("Atelier", class_name="italic"),
                        class_name="font-['Cormorant_Garamond'] text-4xl md:text-5xl text-stone-100 font-extralight mb-3",
                    ),
                    rx.el.p(
                        "Pieces that echo the essence of your inspiration.",
                        class_name="text-stone-400 font-light tracking-wide max-w-xl",
                    ),
                    class_name="mb-10",
                ),
                rx.el.div(
                    rx.foreach(AIMatchState.matched_products, product_card),
                    class_name="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 md:gap-8",
                ),
            ),
            rx.cond(
                AIMatchState.error_message != "",
                rx.fragment(),
                rx.el.div(
                    rx.el.p(
                        "No matching pieces found in the atelier.",
                        class_name="font-['Cormorant_Garamond'] text-2xl italic text-stone-400 font-light text-center",
                    ),
                    class_name="py-20",
                ),
            ),
        ),
        rx.cond(
            AIMatchState.error_message != "",
            rx.el.div(
                rx.el.p(
                    AIMatchState.error_message,
                    class_name="text-[11px] tracking-[0.25em] uppercase text-amber-200/80 font-light text-center",
                ),
                class_name="mt-12 py-6 border border-amber-200/20 bg-amber-200/5",
            ),
            rx.fragment(),
        ),
    )


def error_state() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "circle-alert",
                size=24,
                class_name="text-amber-200 mb-6 mx-auto",
            ),
            rx.el.p(
                "ANALYSIS UNAVAILABLE",
                class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200 font-light mb-4 text-center",
            ),
            rx.el.p(
                AIMatchState.error_message,
                class_name="font-['Cormorant_Garamond'] text-2xl md:text-3xl text-stone-100 font-light italic text-center mb-8 max-w-xl mx-auto leading-relaxed",
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("rotate-ccw", size=12, class_name="mr-3"),
                    "Try Again",
                    on_click=AIMatchState.reset_match,
                    class_name="inline-flex items-center px-8 py-3 border border-stone-700 text-stone-200 text-[10px] tracking-[0.4em] uppercase font-light hover:border-amber-200 hover:text-amber-200 transition-all",
                ),
                class_name="flex justify-center",
            ),
            class_name="text-center py-16 px-6 border border-amber-200/20 bg-stone-950/40",
        ),
    )


def step_item(num: str, title: str, desc: str) -> rx.Component:
    return rx.el.div(
        rx.el.p(
            num,
            class_name="font-['Cormorant_Garamond'] text-3xl text-amber-200/60 font-light italic w-16",
        ),
        rx.el.div(
            rx.el.h3(
                title,
                class_name="font-['Cormorant_Garamond'] text-xl text-stone-100 font-light mb-2",
            ),
            rx.el.p(
                desc,
                class_name="text-sm text-stone-400 font-light leading-relaxed tracking-wide",
            ),
        ),
        class_name="flex items-start gap-6",
    )


def how_it_works() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("sparkles", size=14, class_name="text-amber-200 mr-3"),
            rx.el.p(
                "HOW IT WORKS",
                class_name="text-[10px] tracking-[0.4em] uppercase text-amber-200 font-light",
            ),
            class_name="flex items-center mb-8",
        ),
        rx.el.div(
            step_item(
                "01",
                "Upload",
                "Share an image — a runway moment, a street style capture, a personal favorite.",
            ),
            step_item(
                "02",
                "Analyse",
                "Gemini vision intelligence reads silhouette, palette, fabric, and mood with editorial precision.",
            ),
            step_item(
                "03",
                "Match",
                "Receive a curated edit of Lumeria pieces that channel the same essence.",
            ),
            class_name="space-y-8",
        ),
        class_name="mt-16",
    )


def upload_view() -> rx.Component:
    return rx.el.div(
        upload_zone(),
        rx.cond(
            AIMatchState.error_message != "",
            rx.el.div(
                rx.el.p(
                    AIMatchState.error_message,
                    class_name="text-[11px] tracking-[0.25em] uppercase text-amber-200/80 font-light text-center",
                ),
                class_name="mt-6 py-4 border border-amber-200/20 bg-amber-200/5",
            ),
            rx.fragment(),
        ),
        how_it_works(),
    )


def ai_match_page() -> rx.Component:
    return rx.el.div(
        rx.el.section(
            rx.el.div(
                rx.el.p(
                    "LUMERIA INTELLIGENCE",
                    class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200/70 font-light mb-6",
                ),
                rx.el.h1(
                    "AI Outfit ",
                    rx.el.span("Match", class_name="italic"),
                    class_name="font-['Cormorant_Garamond'] text-5xl sm:text-6xl md:text-8xl text-stone-100 font-extralight mb-6 md:mb-8",
                ),
                rx.el.p(
                    "Upload any image of an outfit, an editorial, or a moment that moves you. Gemini vision intelligence translates its essence into pieces from the Lumeria atelier.",
                    class_name="text-stone-400 font-light max-w-2xl tracking-wide leading-relaxed text-sm md:text-base mb-10 md:mb-16",
                ),
                rx.el.div(
                    rx.match(
                        AIMatchState.is_analyzing.to_string()
                        + "_"
                        + AIMatchState.has_result.to_string(),
                        ("true_false", loading_state()),
                        ("false_true", result_view()),
                        rx.cond(
                            (AIMatchState.error_message != "")
                            & ~AIMatchState.is_analyzing
                            & ~AIMatchState.has_result
                            & (AIMatchState.uploaded_filename != ""),
                            error_state(),
                            upload_view(),
                        ),
                    ),
                    class_name="max-w-6xl",
                ),
                class_name="max-w-[1600px] mx-auto px-5 md:px-12 py-12 md:py-20",
            ),
        ),
    )
"""AI Outfit Stylist – premium recommendation page for Lumeria."""
import reflex as rx
from lumeria_ai_fashion_mvp.states.stylist_state import (
    StylistState, CITIES, OCCASIONS, GENDERS, STYLES, COLORS, BRANDS,
    WEATHER_OPTIONS,
)


# ── Reusable primitives ────────────────────────────────────────────────────────

def section_label(text: str) -> rx.Component:
    return rx.el.p(
        text,
        class_name="text-[9px] tracking-[0.35em] uppercase text-amber-200/70 font-light mb-4",
    )


def glass_card(*children, extra: str = "") -> rx.Component:
    return rx.el.div(
        *children,
        class_name=f"bg-stone-950/60 backdrop-blur-xl border border-stone-800/60 {extra}",
    )


def pill_btn(label: str, active: bool, on_click) -> rx.Component:
    return rx.el.button(
        label,
        on_click=on_click,
        class_name=rx.cond(
            active,
            "px-4 py-2 text-[10px] tracking-[0.2em] uppercase font-light border transition-all duration-300 bg-amber-200 text-black border-amber-200",
            "px-4 py-2 text-[10px] tracking-[0.2em] uppercase font-light border transition-all duration-300 bg-transparent text-stone-300 border-stone-700 hover:border-amber-200/50 hover:text-amber-200",
        ),
    )


# ── Step 1: Location ───────────────────────────────────────────────────────────

def step_location() -> rx.Component:
    return rx.el.div(
        section_label("Step 01 — Location"),
        rx.el.h2(
            "Where are you styling for?",
            class_name="font-['Cormorant_Garamond'] text-3xl md:text-4xl text-stone-100 font-light italic mb-2",
        ),
        rx.el.p(
            "Your location shapes every outfit choice — weather, culture, occasion.",
            class_name="text-sm text-stone-400 font-light mb-8",
        ),
        # Search input
        rx.el.div(
            rx.el.div(
                rx.icon("map-pin", size=16, class_name="text-amber-200/60"),
                rx.el.input(
                    placeholder="Search city — Goa, Tokyo, Paris...",
                    value=StylistState.city_search,
                    on_change=StylistState.set_city_search,
                    class_name="flex-1 bg-transparent text-stone-100 placeholder-stone-600 text-sm font-light outline-none",
                ),
                class_name="flex items-center gap-3 border border-stone-700 px-5 py-4 bg-stone-950/50 focus-within:border-amber-200/60 transition-colors",
            ),
            # Dropdown
            rx.cond(
                StylistState.show_city_dropdown,
                rx.el.div(
                    rx.foreach(
                        StylistState.filtered_cities,
                        lambda c: rx.el.button(
                            rx.el.div(
                                rx.icon("map-pin", size=12, class_name="text-amber-200/50 flex-shrink-0"),
                                rx.el.span(c, class_name="text-sm text-stone-200 font-light"),
                                class_name="flex items-center gap-3",
                            ),
                            on_click=StylistState.select_city(c),
                            class_name="w-full text-left px-5 py-3 hover:bg-stone-800/60 transition-colors border-b border-stone-800/40 last:border-0",
                        ),
                    ),
                    class_name="border border-stone-700 border-t-0 bg-stone-950 max-h-60 overflow-y-auto",
                ),
                rx.fragment(),
            ),
            class_name="relative",
        ),
        # Quick city picks
        rx.el.div(
            rx.el.p("Popular cities", class_name="text-[9px] tracking-[0.3em] uppercase text-stone-600 mb-3"),
            rx.el.div(
                *[
                    rx.el.button(
                        c,
                        on_click=StylistState.select_city(c),
                        class_name=rx.cond(
                            StylistState.city == c,
                            "px-4 py-2 text-[10px] tracking-[0.15em] uppercase font-light border bg-amber-200 text-black border-amber-200 transition-all",
                            "px-4 py-2 text-[10px] tracking-[0.15em] uppercase font-light border bg-transparent text-stone-400 border-stone-800 hover:border-stone-600 transition-all",
                        ),
                    )
                    for c in ["Goa", "Hyderabad", "Manali", "Mumbai", "Delhi", "Bangalore", "Paris", "Dubai", "Tokyo", "London", "New York"]
                ],
                class_name="flex flex-wrap gap-2",
            ),
            class_name="mt-6",
        ),
        class_name="py-8",
    )


# ── Step 2: Weather ────────────────────────────────────────────────────────────

def weather_badge(icon_name: str, label: str, value: str) -> rx.Component:
    return rx.el.div(
        rx.icon(icon_name, size=18, class_name="text-amber-200/70 mb-2"),
        rx.el.p(value, class_name="text-lg text-stone-100 font-light"),
        rx.el.p(label, class_name="text-[9px] tracking-[0.2em] uppercase text-stone-500"),
        class_name="flex flex-col items-center bg-stone-900/50 border border-stone-800/60 p-4 text-center",
    )


def step_weather() -> rx.Component:
    return rx.el.div(
        section_label("Step 02 — Weather Intelligence"),
        rx.el.h2(
            "Climate-aware styling",
            class_name="font-['Cormorant_Garamond'] text-3xl md:text-4xl text-stone-100 font-light italic mb-2",
        ),
        rx.el.p(
            "We match fabrics, layers and colours to your local weather.",
            class_name="text-sm text-stone-400 font-light mb-8",
        ),
        rx.cond(
            StylistState.city != "",
            rx.el.div(
                # Fetch button
                rx.cond(
                    ~StylistState.weather_fetched,
                    rx.el.button(
                        rx.el.div(
                            rx.icon("cloud", size=16, class_name="text-amber-200"),
                            rx.el.span(f"Fetch weather for {StylistState.city}", class_name="text-sm tracking-[0.1em] text-stone-200"),
                            class_name="flex items-center gap-3 justify-center",
                        ),
                        on_click=StylistState.fetch_weather,
                        class_name="w-full py-4 border border-amber-200/40 hover:border-amber-200 hover:bg-amber-200/5 transition-all duration-300",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon("check-circle", size=14, class_name="text-amber-200"),
                                rx.el.span(f"Live weather for {StylistState.city}", class_name="text-[10px] tracking-[0.2em] uppercase text-amber-200/70"),
                                class_name="flex items-center gap-2 mb-4",
                            ),
                            rx.el.p(
                                StylistState.weather_description,
                                class_name="font-['Cormorant_Garamond'] text-xl text-stone-200 italic mb-6",
                            ),
                            rx.el.div(
                                weather_badge("thermometer", "Temperature", StylistState.weather_temp),
                                weather_badge("droplets", "Humidity", StylistState.weather_humidity),
                                weather_badge("wind", "Wind", StylistState.weather_wind),
                                weather_badge("sun", "UV Index", StylistState.weather_uv),
                                weather_badge("calendar", "Season", StylistState.weather_season),
                                class_name="grid grid-cols-3 md:grid-cols-5 gap-2",
                            ),
                            class_name="border border-stone-800/60 bg-stone-950/60 p-6",
                        ),
                    ),
                ),
                class_name="mb-6",
            ),
            rx.fragment(),
        ),
        # Manual selection
        rx.el.div(
            rx.el.p("Or select manually", class_name="text-[9px] tracking-[0.3em] uppercase text-stone-600 mb-3"),
            rx.el.div(
                *[
                    pill_btn(w, StylistState.weather_manual == w, StylistState.set_manual_weather(w))
                    for w in WEATHER_OPTIONS
                ],
                class_name="flex flex-wrap gap-2",
            ),
            class_name="mt-4",
        ),
        class_name="py-8",
    )


# ── Steps 3-10 (condensed into one clean form) ────────────────────────────────

def select_row(label: str, options: list[str], current_val, on_select) -> rx.Component:
    return rx.el.div(
        section_label(label),
        rx.el.div(
            *[
                rx.el.button(
                    opt,
                    on_click=on_select(opt),
                    class_name=rx.cond(
                        current_val == opt,
                        "px-4 py-2 text-[10px] tracking-[0.15em] uppercase font-light border bg-amber-200 text-black border-amber-200 transition-all",
                        "px-4 py-2 text-[10px] tracking-[0.15em] uppercase font-light border bg-transparent text-stone-400 border-stone-800 hover:border-amber-200/40 hover:text-stone-200 transition-all",
                    ),
                )
                for opt in options
            ],
            class_name="flex flex-wrap gap-2",
        ),
        class_name="mb-8",
    )


def measurements_section() -> rx.Component:
    def meas_input(label: str, placeholder: str, on_change) -> rx.Component:
        return rx.el.div(
            rx.el.p(label, class_name="text-[9px] tracking-[0.2em] uppercase text-stone-500 mb-2"),
            rx.el.input(
                placeholder=placeholder,
                on_change=on_change,
                type="number",
                class_name="w-full bg-stone-900/50 border border-stone-800 px-4 py-3 text-sm text-stone-200 placeholder-stone-700 font-light outline-none focus:border-amber-200/50 transition-colors",
            ),
        )

    return rx.el.div(
        section_label("Step 06 — Body Measurements (Optional)"),
        rx.el.div(
            meas_input("Height (cm)", "e.g. 168", StylistState.set_height),
            meas_input("Weight (kg)", "e.g. 62", StylistState.set_weight),
            meas_input("Chest (cm)", "e.g. 90", StylistState.set_chest),
            meas_input("Waist (cm)", "e.g. 72", StylistState.set_waist),
            meas_input("Hip (cm)", "e.g. 96", StylistState.set_hip),
            class_name="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4",
        ),
        class_name="mb-8",
    )


def multi_select_row(label: str, options: list[str], selected_list, on_toggle) -> rx.Component:
    return rx.el.div(
        section_label(label),
        rx.el.div(
            *[
                rx.el.button(
                    opt,
                    on_click=on_toggle(opt),
                    class_name=rx.cond(
                        selected_list.contains(opt),
                        "px-3 py-2 text-[10px] tracking-[0.1em] uppercase font-light border bg-amber-200 text-black border-amber-200 transition-all",
                        "px-3 py-2 text-[10px] tracking-[0.1em] uppercase font-light border bg-transparent text-stone-400 border-stone-800 hover:border-amber-200/40 transition-all",
                    ),
                )
                for opt in options
            ],
            class_name="flex flex-wrap gap-2",
        ),
        class_name="mb-8",
    )


def budget_section() -> rx.Component:
    return rx.el.div(
        section_label("Step 07 — Budget"),
        rx.el.div(
            rx.el.div(
                rx.el.span("₹500", class_name="text-[10px] text-stone-500"),
                rx.el.span(
                    rx.el.span("Budget: ", class_name="text-stone-400 text-sm"),
                    rx.el.span(f"₹{StylistState.budget:,}", class_name="text-amber-200 text-lg font-light"),
                    class_name="flex items-baseline gap-1",
                ),
                rx.el.span("₹50,000", class_name="text-[10px] text-stone-500"),
                class_name="flex justify-between items-center mb-3",
            ),
            rx.el.input(
                type="range",
                min="500",
                max="50000",
                step="500",
                value=StylistState.budget.to_string(),
                on_change=StylistState.set_budget,
                class_name="w-full accent-amber-200 cursor-pointer",
            ),
            class_name="bg-stone-950/50 border border-stone-800/60 p-6",
        ),
        class_name="mb-8",
    )


def preferences_form() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    "Occasion",
                    class_name="font-['Cormorant_Garamond'] text-xl text-stone-200 font-light mb-1",
                ),
                rx.el.p("Step 03", class_name="text-[9px] tracking-[0.25em] uppercase text-stone-600"),
                class_name="mb-5",
            ),
            rx.el.div(
                *[
                    pill_btn(o, StylistState.occasion == o, StylistState.set_occasion(o))
                    for o in OCCASIONS
                ],
                class_name="flex flex-wrap gap-2",
            ),
            class_name="border border-stone-800/60 bg-stone-950/60 p-6 mb-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h3("Gender", class_name="font-['Cormorant_Garamond'] text-xl text-stone-200 font-light mb-1"),
                    rx.el.p("Step 04", class_name="text-[9px] tracking-[0.25em] uppercase text-stone-600"),
                    class_name="mb-5",
                ),
                rx.el.div(
                    *[pill_btn(g, StylistState.gender == g, StylistState.set_gender(g)) for g in GENDERS],
                    class_name="flex gap-2",
                ),
                class_name="border border-stone-800/60 bg-stone-950/60 p-6",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h3("Age", class_name="font-['Cormorant_Garamond'] text-xl text-stone-200 font-light mb-1"),
                    rx.el.p("Step 05", class_name="text-[9px] tracking-[0.25em] uppercase text-stone-600"),
                    class_name="mb-5",
                ),
                rx.el.input(
                    type="number",
                    placeholder="Your age",
                    on_change=StylistState.set_age,
                    min="13",
                    max="99",
                    class_name="w-full bg-stone-900/50 border border-stone-800 px-4 py-3 text-sm text-stone-200 placeholder-stone-700 font-light outline-none focus:border-amber-200/50 transition-colors",
                ),
                class_name="border border-stone-800/60 bg-stone-950/60 p-6",
            ),
            class_name="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4",
        ),
        measurements_section(),
        budget_section(),
        # Colors
        rx.el.div(
            rx.el.div(
                rx.el.h3("Favourite Colors", class_name="font-['Cormorant_Garamond'] text-xl text-stone-200 font-light mb-1"),
                rx.el.p("Step 08 — multi-select", class_name="text-[9px] tracking-[0.25em] uppercase text-stone-600"),
                class_name="mb-5",
            ),
            rx.el.div(
                *[
                    rx.el.button(
                        rx.el.div(
                            rx.el.div(
                                class_name=rx.cond(
                                    StylistState.favorite_colors.contains(c),
                                    f"w-4 h-4 rounded-full mr-2 ring-2 ring-amber-200 ring-offset-1 ring-offset-stone-950",
                                    f"w-4 h-4 rounded-full mr-2",
                                ),
                                style={"background-color": c.lower() if c.lower() not in ["ivory", "bone", "oatmeal", "champagne", "sand"] else "#f5f0e0"},
                            ),
                            rx.el.span(c, class_name="text-[10px] tracking-[0.1em] uppercase font-light"),
                            class_name="flex items-center",
                        ),
                        on_click=StylistState.toggle_color(c),
                        class_name=rx.cond(
                            StylistState.favorite_colors.contains(c),
                            "px-3 py-2 border bg-amber-200/10 text-amber-200 border-amber-200/60 transition-all",
                            "px-3 py-2 border bg-transparent text-stone-400 border-stone-800 hover:border-stone-600 transition-all",
                        ),
                    )
                    for c in COLORS
                ],
                class_name="flex flex-wrap gap-2",
            ),
            class_name="border border-stone-800/60 bg-stone-950/60 p-6 mb-4",
        ),
        # Brands
        rx.el.div(
            rx.el.div(
                rx.el.h3("Favourite Brands", class_name="font-['Cormorant_Garamond'] text-xl text-stone-200 font-light mb-1"),
                rx.el.p("Step 09 — multi-select", class_name="text-[9px] tracking-[0.25em] uppercase text-stone-600"),
                class_name="mb-5",
            ),
            rx.el.div(
                *[
                    rx.el.button(
                        b,
                        on_click=StylistState.toggle_brand(b),
                        class_name=rx.cond(
                            StylistState.favorite_brands.contains(b),
                            "px-3 py-2 text-[10px] tracking-[0.1em] uppercase font-light border bg-amber-200 text-black border-amber-200 transition-all",
                            "px-3 py-2 text-[10px] tracking-[0.1em] uppercase font-light border bg-transparent text-stone-400 border-stone-800 hover:border-amber-200/40 transition-all",
                        ),
                    )
                    for b in BRANDS
                ],
                class_name="flex flex-wrap gap-2",
            ),
            class_name="border border-stone-800/60 bg-stone-950/60 p-6 mb-4",
        ),
        # Fashion style
        rx.el.div(
            rx.el.div(
                rx.el.h3("Fashion Style", class_name="font-['Cormorant_Garamond'] text-xl text-stone-200 font-light mb-1"),
                rx.el.p("Step 10", class_name="text-[9px] tracking-[0.25em] uppercase text-stone-600"),
                class_name="mb-5",
            ),
            rx.el.div(
                *[pill_btn(s, StylistState.fashion_style == s, StylistState.set_style(s)) for s in STYLES],
                class_name="flex flex-wrap gap-2",
            ),
            class_name="border border-stone-800/60 bg-stone-950/60 p-6 mb-4",
        ),
    )


# ── Generate Button ────────────────────────────────────────────────────────────

def generate_button() -> rx.Component:
    return rx.el.div(
        rx.el.button(
            rx.cond(
                StylistState.is_generating,
                rx.el.div(
                    rx.el.div(
                        rx.el.div(class_name="w-2 h-2 rounded-full bg-black animate-pulse"),
                        rx.el.div(class_name="w-2 h-2 rounded-full bg-black animate-pulse", style={"animation-delay": "0.2s"}),
                        rx.el.div(class_name="w-2 h-2 rounded-full bg-black animate-pulse", style={"animation-delay": "0.4s"}),
                        class_name="flex gap-1.5",
                    ),
                    rx.el.span("Curating your outfits...", class_name="text-sm tracking-[0.2em] uppercase"),
                    class_name="flex items-center gap-4 justify-center",
                ),
                rx.el.div(
                    rx.icon("sparkles", size=18, class_name="text-black"),
                    rx.el.span("Generate AI Outfit Recommendations", class_name="text-sm tracking-[0.2em] uppercase font-medium"),
                    class_name="flex items-center gap-3 justify-center",
                ),
            ),
            on_click=StylistState.generate_recommendations,
            disabled=StylistState.is_generating,
            class_name="w-full py-5 bg-amber-200 hover:bg-amber-100 text-black font-medium tracking-[0.2em] uppercase text-sm transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed",
        ),
        class_name="mt-8",
    )


# ── Loading skeleton ───────────────────────────────────────────────────────────

def loading_skeleton() -> rx.Component:
    def skel(cls: str) -> rx.Component:
        return rx.el.div(class_name=f"bg-stone-800/60 animate-pulse {cls}")

    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(class_name="w-2 h-2 rounded-full bg-amber-200/60 animate-pulse"),
                    rx.el.div(class_name="w-2 h-2 rounded-full bg-amber-200/60 animate-pulse", style={"animation-delay": "0.2s"}),
                    rx.el.div(class_name="w-2 h-2 rounded-full bg-amber-200/60 animate-pulse", style={"animation-delay": "0.4s"}),
                    class_name="flex gap-2 justify-center mb-4",
                ),
                rx.el.p("AI Stylist is curating your perfect outfits...", class_name="font-['Cormorant_Garamond'] text-2xl text-stone-300 italic text-center"),
                class_name="py-12 flex flex-col items-center",
            ),
            class_name="border border-stone-800/60 bg-stone-950/60 mb-6",
        ),
        rx.el.div(
            *[skel("h-80") for _ in range(3)],
            class_name="grid grid-cols-1 md:grid-cols-3 gap-4",
        ),
    )


# ── Outfit Item Card ───────────────────────────────────────────────────────────

CATEGORY_ICONS: dict[str, str] = {
    "top": "shirt",
    "bottom": "ratio",
    "footwear": "footprints",
    "outerwear": "layers",
    "bag": "shopping-bag",
    "watch": "clock",
    "eyewear": "glasses",
    "accessories": "sparkles",
    "jewelry": "gem",
}


def outfit_item_card(item: dict) -> rx.Component:
    icon_name = CATEGORY_ICONS.get(str(item.get("category", "top")), "sparkles")
    return rx.el.div(
        # Image
        rx.el.div(
            rx.el.img(
                src=item.get("image", ""),
                class_name="w-full h-full object-cover group-hover:scale-[1.04] transition-transform duration-700",
                loading="lazy",
            ),
            # Discount badge
            rx.cond(
                item.get("discount", 0) > 0,
                rx.el.div(
                    f"-{item.get('discount', 0)}%",
                    class_name="absolute top-3 left-3 bg-amber-200 text-black text-[9px] tracking-[0.2em] font-medium px-2 py-1",
                ),
                rx.fragment(),
            ),
            # Category tag
            rx.el.div(
                rx.icon(icon_name, size=10, class_name="mr-1"),
                item.get("category", "").upper(),
                class_name="absolute top-3 right-3 flex items-center bg-black/60 backdrop-blur-sm text-[8px] tracking-[0.2em] text-stone-300 px-2 py-1",
            ),
            # Rating
            rx.el.div(
                rx.icon("star", size=10, class_name="text-amber-200 fill-amber-200"),
                rx.el.span(str(item.get("rating", 0)), class_name="text-[10px] text-stone-300 ml-1"),
                class_name="absolute bottom-3 left-3 flex items-center bg-black/60 backdrop-blur-sm px-2 py-1",
            ),
            class_name="relative aspect-square overflow-hidden bg-stone-900",
        ),
        # Details
        rx.el.div(
            rx.el.p(
                str(item.get("brand", "")),
                class_name="text-[8px] tracking-[0.25em] uppercase text-amber-200/60 mb-1",
            ),
            rx.el.h4(
                str(item.get("name", "")),
                class_name="font-['Cormorant_Garamond'] text-base text-stone-100 font-light leading-tight mb-2",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        class_name="w-3 h-3 rounded-full border border-stone-700",
                        style={"background-color": str(item.get("color", "")).lower()},
                    ),
                    rx.el.span(str(item.get("color", "")), class_name="text-[9px] text-stone-500"),
                    class_name="flex items-center gap-1.5",
                ),
                rx.el.span(str(item.get("material", "")), class_name="text-[9px] text-stone-600"),
                class_name="flex items-center justify-between mb-3",
            ),
            rx.el.div(
                rx.el.p(
                    f"₹{item.get('price', 0):,}",
                    class_name="text-sm text-stone-200 font-light",
                ),
                rx.el.p(
                    f"Delivery in {item.get('delivery_days', 3)} days",
                    class_name="text-[8px] tracking-[0.1em] text-stone-600",
                ),
                class_name="flex items-end justify-between",
            ),
            # AI Reason
            rx.el.div(
                rx.icon("sparkles", size=10, class_name="text-amber-200/60 flex-shrink-0 mt-0.5"),
                rx.el.p(
                    str(item.get("reason", "")),
                    class_name="text-[9px] text-stone-500 leading-relaxed",
                ),
                class_name="flex gap-2 mt-3 pt-3 border-t border-stone-800/60",
            ),
            class_name="p-4",
        ),
        class_name="group bg-stone-950/60 border border-stone-800/60 hover:border-stone-700 transition-all duration-300",
    )


# ── Outfit tier tabs ───────────────────────────────────────────────────────────

def tier_tab(label: str, score: int, idx: int) -> rx.Component:
    return rx.el.button(
        rx.el.p(label, class_name="text-[10px] tracking-[0.2em] uppercase font-light"),
        rx.el.p(f"{score}% match", class_name="text-[9px] text-stone-500 mt-0.5"),
        on_click=StylistState.set_active_outfit(idx),
        class_name=rx.cond(
            StylistState.active_outfit_idx == idx,
            "flex-1 py-3 px-4 text-center border-b-2 border-amber-200 text-amber-200 bg-amber-200/5 transition-all",
            "flex-1 py-3 px-4 text-center border-b-2 border-transparent text-stone-500 hover:text-stone-300 transition-all",
        ),
    )


# ── Score card ─────────────────────────────────────────────────────────────────

def match_score_card(score: int, explanation: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    f"{score}%",
                    class_name="font-['Cormorant_Garamond'] text-5xl text-amber-200 font-light leading-none",
                ),
                rx.el.p("Outfit Match Score", class_name="text-[9px] tracking-[0.25em] uppercase text-stone-500 mt-1"),
                class_name="text-center",
            ),
            # Score bar
            rx.el.div(
                rx.el.div(
                    style={"width": f"{score}%"},
                    class_name="h-full bg-gradient-to-r from-amber-400 to-amber-200 transition-all duration-1000",
                ),
                class_name="h-1.5 bg-stone-800 w-full mt-4 overflow-hidden",
            ),
            class_name="mb-4",
        ),
        rx.el.p(
            explanation,
            class_name="text-sm text-stone-400 font-light leading-relaxed",
        ),
        class_name="border border-stone-800/60 bg-stone-950/60 p-6",
    )


# ── Size recommendation card ───────────────────────────────────────────────────

def size_card() -> rx.Component:
    return rx.el.div(
        rx.el.p("AI Size Recommendation", class_name="text-[9px] tracking-[0.3em] uppercase text-amber-200/60 mb-3"),
        rx.el.div(
            rx.el.span(
                StylistState.recommended_size,
                class_name="font-['Cormorant_Garamond'] text-4xl text-stone-100 font-light",
            ),
            rx.el.div(
                rx.el.p(f"{StylistState.size_confidence}% confident", class_name="text-[10px] text-amber-200/70"),
                rx.el.p("Based on your measurements", class_name="text-[9px] text-stone-600"),
                class_name="ml-4",
            ),
            class_name="flex items-center",
        ),
        class_name="border border-stone-800/60 bg-stone-950/60 p-6",
    )


# ── Outfit summary ─────────────────────────────────────────────────────────────

def outfit_summary(outfit: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.p("Total", class_name="text-[9px] tracking-[0.2em] uppercase text-stone-500"),
                rx.el.p(
                    f"₹{outfit.get('total_price', 0):,.0f}",
                    class_name="font-['Cormorant_Garamond'] text-2xl text-stone-100 font-light",
                ),
                class_name="",
            ),
            rx.el.div(
                rx.el.p("You save", class_name="text-[9px] tracking-[0.2em] uppercase text-stone-500"),
                rx.el.p(
                    f"₹{outfit.get('savings', 0):,.0f}",
                    class_name="font-['Cormorant_Garamond'] text-2xl text-amber-200 font-light",
                ),
                class_name="",
            ),
            rx.el.div(
                rx.el.p("Items", class_name="text-[9px] tracking-[0.2em] uppercase text-stone-500"),
                rx.el.p(
                    str(len(outfit.get("items", []))),
                    class_name="font-['Cormorant_Garamond'] text-2xl text-stone-100 font-light",
                ),
                class_name="",
            ),
            class_name="grid grid-cols-3 gap-4",
        ),
        rx.el.div(
            rx.el.p(
                str(outfit.get("style_notes", "")),
                class_name="text-[10px] text-stone-500 font-light leading-relaxed",
            ),
            class_name="mt-4 pt-4 border-t border-stone-800/60",
        ),
        class_name="border border-stone-800/60 bg-stone-950/60 p-6",
    )


# ── Recommendations view ───────────────────────────────────────────────────────

def recommendations_view() -> rx.Component:
    return rx.el.div(
        # Header
        rx.el.div(
            rx.el.div(
                rx.icon("sparkles", size=20, class_name="text-amber-200"),
                rx.el.p("AI OUTFIT STYLIST", class_name="text-[10px] tracking-[0.4em] uppercase text-amber-200 font-light"),
                class_name="flex items-center gap-2 mb-4",
            ),
            rx.el.h2(
                "Your Curated Outfits",
                class_name="font-['Cormorant_Garamond'] text-4xl md:text-5xl text-stone-100 font-light italic mb-3",
            ),
            rx.el.p(
                f"Styled for {StylistState.occasion} · {StylistState.city} · {StylistState.fashion_style}",
                class_name="text-sm text-stone-400 font-light",
            ),
            class_name="mb-8",
        ),

        # Tier tabs
        rx.el.div(
            rx.foreach(
                StylistState.recommendations,
                lambda rec, i: rx.el.button(
                    rx.el.p(str(rec.get("title", "")), class_name="text-[10px] tracking-[0.2em] uppercase font-light"),
                    rx.el.p(f"{rec.get('match_score', 0)}% match", class_name="text-[9px] text-stone-500 mt-0.5"),
                    on_click=StylistState.set_active_outfit(i),
                    class_name=rx.cond(
                        StylistState.active_outfit_idx == i,
                        "flex-1 py-3 px-4 text-center border-b-2 border-amber-200 text-amber-200 bg-amber-200/5 transition-all",
                        "flex-1 py-3 px-4 text-center border-b-2 border-transparent text-stone-500 hover:text-stone-300 transition-all",
                    ),
                ),
            ),
            class_name="flex border-b border-stone-800/60 mb-6",
        ),

        # Active outfit detail
        rx.el.div(
            # Match score + size
            rx.el.div(
                rx.cond(
                    StylistState.active_outfit != {},
                    match_score_card(
                        StylistState.active_outfit.get("match_score", 0),
                        str(StylistState.active_outfit.get("match_explanation", "")),
                    ),
                    rx.fragment(),
                ),
                rx.cond(
                    StylistState.recommended_size != "",
                    size_card(),
                    rx.fragment(),
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6",
            ),

            # Outfit summary
            rx.cond(
                StylistState.active_outfit != {},
                outfit_summary(StylistState.active_outfit),
                rx.fragment(),
            ),

            # Items grid
            rx.el.div(
                rx.el.p(
                    "Complete Outfit Pieces",
                    class_name="text-[9px] tracking-[0.3em] uppercase text-stone-500 mb-4 mt-6",
                ),
                rx.el.div(
                    rx.foreach(
                        StylistState.active_items,
                        outfit_item_card,
                    ),
                    class_name="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-4",
                ),
            ),

            class_name="",
        ),

        # Reset button
        rx.el.div(
            rx.el.button(
                rx.el.div(
                    rx.icon("refresh-cw", size=14),
                    rx.el.span("Start Over", class_name="text-sm tracking-[0.2em] uppercase"),
                    class_name="flex items-center gap-2 justify-center",
                ),
                on_click=StylistState.reset,
                class_name="w-full py-4 border border-stone-700 hover:border-stone-500 text-stone-400 hover:text-stone-200 transition-all duration-300",
            ),
            class_name="mt-10",
        ),
    )


# ── Hero section ───────────────────────────────────────────────────────────────

def stylist_hero() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("sparkles", size=16, class_name="text-amber-200/60"),
                rx.el.p("AI OUTFIT STYLIST", class_name="text-[9px] tracking-[0.45em] uppercase text-amber-200/70 font-light"),
                class_name="flex items-center gap-2 mb-6",
            ),
            rx.el.h1(
                "Your Personal AI Stylist",
                class_name="font-['Cormorant_Garamond'] text-4xl md:text-6xl lg:text-7xl text-stone-100 font-light italic leading-none mb-4",
            ),
            rx.el.p(
                "Tell us about yourself — location, occasion, measurements and taste. Our AI will curate complete outfit combinations, scored and explained for you.",
                class_name="text-base md:text-lg text-stone-400 font-light max-w-2xl leading-relaxed",
            ),
            class_name="max-w-[1400px] mx-auto px-5 md:px-12 py-16 md:py-24",
        ),
        class_name="border-b border-stone-800/40 bg-gradient-to-b from-stone-950 to-black",
    )


# ── Main page ──────────────────────────────────────────────────────────────────

def ai_stylist_page() -> rx.Component:
    return rx.el.div(
        stylist_hero(),
        rx.el.div(
            rx.cond(
                StylistState.has_recommendations,
                # Show results
                recommendations_view(),
                # Show form
                rx.el.div(
                    rx.cond(
                        StylistState.is_generating,
                        loading_skeleton(),
                        rx.el.div(
                            step_location(),
                            rx.el.div(class_name="border-t border-stone-800/40 my-2"),
                            step_weather(),
                            rx.el.div(class_name="border-t border-stone-800/40 my-2"),
                            preferences_form(),
                            generate_button(),
                        ),
                    ),
                ),
            ),
            class_name="max-w-[1400px] mx-auto px-5 md:px-12 py-12",
        ),
    )

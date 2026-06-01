import reflex as rx
from lumeria_ai_fashion_mvp.states.cart_state import CartState, CartItem
from lumeria_ai_fashion_mvp.states.checkout_state import CheckoutState


def field(
    label: str,
    name: str,
    placeholder: str = "",
    type_: str = "text",
    col_span: str = "",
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
            required=True,
            class_name="w-full bg-transparent border border-stone-700 px-4 py-3 text-sm text-stone-100 placeholder-stone-600 focus:outline-none focus:border-amber-200 font-light tracking-wide",
        ),
        class_name=col_span,
    )


def review_row(item: CartItem) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.img(
                src=item["image"], class_name="w-full h-full object-cover"
            ),
            class_name="w-16 aspect-[3/4] overflow-hidden bg-stone-900 shrink-0",
        ),
        rx.el.div(
            rx.el.p(
                item["brand"],
                class_name="text-[9px] tracking-[0.3em] uppercase text-amber-200/70 font-light mb-1",
            ),
            rx.el.p(
                item["name"],
                class_name="font-['Cormorant_Garamond'] text-base text-stone-100 font-light leading-tight mb-1",
            ),
            rx.el.p(
                f"Size {item['size']} · Qty {item['quantity']}",
                class_name="text-[10px] tracking-[0.2em] uppercase text-stone-500 font-light",
            ),
            class_name="flex-1",
        ),
        rx.el.p(
            f"${item['price'] * item['quantity']:,.0f}",
            class_name="text-xs tracking-[0.15em] text-stone-200 font-light",
        ),
        class_name="flex items-start gap-4 py-4 border-b border-stone-800/60",
    )


def address_form() -> rx.Component:
    return rx.el.form(
        rx.el.div(
            rx.el.h3(
                "Contact",
                class_name="font-['Cormorant_Garamond'] text-2xl text-stone-100 font-light italic mb-6",
            ),
            rx.el.div(
                field("Email", "email", "your@email.com", "email"),
                field("Phone", "phone", "+1 555 0100", "tel"),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-6 mb-12",
            ),
            rx.el.h3(
                "Shipping Address",
                class_name="font-['Cormorant_Garamond'] text-2xl text-stone-100 font-light italic mb-6",
            ),
            rx.el.div(
                field("First Name", "first_name", "Sofia"),
                field("Last Name", "last_name", "Aldenburg"),
                field(
                    "Address",
                    "address",
                    "Via Monte Napoleone 8",
                    col_span="md:col-span-2",
                ),
                field("Apartment / Suite", "apartment", "Optional"),
                field("City", "city", "Milano"),
                field("State / Region", "region", "Lombardia"),
                field("Postal Code", "postal", "20121"),
                field("Country", "country", "Italy", col_span="md:col-span-2"),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-6 mb-12",
            ),
            rx.el.h3(
                "Payment",
                class_name="font-['Cormorant_Garamond'] text-2xl text-stone-100 font-light italic mb-6",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon("lock", size=14, class_name="text-amber-200"),
                        rx.el.p(
                            "Secured by Razorpay",
                            class_name="text-[10px] tracking-[0.4em] uppercase text-amber-200 font-light ml-3",
                        ),
                        class_name="flex items-center mb-4",
                    ),
                    rx.el.p(
                        "Razorpay Checkout",
                        class_name="font-['Cormorant_Garamond'] text-2xl text-stone-100 font-light italic mb-2",
                    ),
                    rx.el.p(
                        "Live payment processing will be enabled at launch. Card · UPI · Net Banking · Wallets are all supported through the Razorpay gateway.",
                        class_name="text-sm text-stone-400 font-light leading-relaxed tracking-wide mb-6",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "credit-card",
                                size=18,
                                class_name="text-stone-400",
                            ),
                            class_name="w-12 h-8 flex items-center justify-center border border-stone-700",
                        ),
                        rx.el.div(
                            rx.el.span(
                                "UPI",
                                class_name="text-[10px] text-stone-400 font-light tracking-wider",
                            ),
                            class_name="w-12 h-8 flex items-center justify-center border border-stone-700",
                        ),
                        rx.el.div(
                            rx.icon(
                                "wallet", size=16, class_name="text-stone-400"
                            ),
                            class_name="w-12 h-8 flex items-center justify-center border border-stone-700",
                        ),
                        rx.el.div(
                            rx.icon(
                                "building-2",
                                size=16,
                                class_name="text-stone-400",
                            ),
                            class_name="w-12 h-8 flex items-center justify-center border border-stone-700",
                        ),
                        class_name="flex gap-2",
                    ),
                    class_name="bg-stone-950/60 border border-amber-200/20 p-8",
                ),
                class_name="mb-10",
            ),
            rx.el.button(
                rx.icon("lock", size=12, class_name="mr-3"),
                "Place Order",
                type="submit",
                class_name="w-full inline-flex items-center justify-center px-8 py-5 bg-amber-200 text-black text-[10px] tracking-[0.4em] uppercase font-light hover:bg-stone-50 transition-colors duration-500",
            ),
            rx.el.p(
                "By placing your order you agree to the Lumeria Terms of Service and Privacy Policy.",
                class_name="text-[10px] tracking-[0.2em] uppercase text-stone-500 font-light text-center mt-4",
            ),
        ),
        on_submit=CheckoutState.place_order,
        reset_on_submit=False,
    )


def review_panel() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Order Review",
            class_name="font-['Cormorant_Garamond'] text-2xl md:text-3xl text-stone-100 font-light italic mb-6",
        ),
        rx.el.div(
            rx.foreach(CartState.items, review_row),
            class_name="mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    "Subtotal",
                    class_name="text-[10px] tracking-[0.3em] uppercase text-stone-400 font-light",
                ),
                rx.el.span(
                    f"${CartState.subtotal:,.2f}",
                    class_name="text-sm text-stone-100 font-light",
                ),
                class_name="flex justify-between py-2",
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
                        class_name="text-sm text-amber-200 font-light",
                    ),
                    class_name="flex justify-between py-2",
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
                    class_name="text-sm text-stone-100 font-light",
                ),
                class_name="flex justify-between py-2 border-b border-stone-800",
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
                class_name="flex justify-between items-center pt-5",
            ),
        ),
        class_name="bg-stone-950 border border-stone-800 p-6 md:p-8 md:sticky md:top-32",
    )


def order_confirmation() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("check", size=24, class_name="text-amber-200"),
            class_name="w-16 h-16 border border-amber-200 rounded-full flex items-center justify-center mx-auto mb-8",
        ),
        rx.el.p(
            "ORDER PLACED",
            class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200 font-light mb-6 text-center",
        ),
        rx.el.h2(
            "Thank you for your ",
            rx.el.span("patronage", class_name="italic"),
            class_name="font-['Cormorant_Garamond'] text-5xl md:text-6xl text-stone-100 font-extralight mb-6 text-center",
        ),
        rx.el.p(
            f"Confirmation #{CheckoutState.order_id}",
            class_name="text-stone-400 font-light tracking-wide text-center mb-2",
        ),
        rx.el.p(
            "A confirmation has been sent. Your pieces are being prepared by the atelier.",
            class_name="text-stone-400 font-light tracking-wide text-center mb-12",
        ),
        rx.el.div(
            rx.el.a(
                "Continue Discovering",
                href="/discover",
                class_name="inline-flex items-center justify-center px-10 py-4 bg-amber-200 text-black text-[10px] tracking-[0.4em] uppercase font-light hover:bg-stone-50 transition-colors",
            ),
            class_name="flex justify-center",
        ),
        class_name="max-w-xl mx-auto py-32 px-6",
    )


def checkout_empty() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Your bag is ",
            rx.el.span("empty", class_name="italic"),
            class_name="font-['Cormorant_Garamond'] text-5xl text-stone-100 font-extralight mb-6 text-center",
        ),
        rx.el.p(
            "Add pieces before proceeding to checkout.",
            class_name="text-stone-400 font-light text-center mb-8",
        ),
        rx.el.div(
            rx.el.a(
                "Discover Atelier",
                href="/discover",
                class_name="inline-flex items-center justify-center px-10 py-4 bg-amber-200 text-black text-[10px] tracking-[0.4em] uppercase font-light hover:bg-stone-50 transition-colors",
            ),
            class_name="flex justify-center",
        ),
        class_name="max-w-xl mx-auto py-32 px-6",
    )


def checkout_page() -> rx.Component:
    return rx.el.div(
        rx.cond(
            CheckoutState.placed,
            order_confirmation(),
            rx.cond(
                CartState.is_empty,
                checkout_empty(),
                rx.el.div(
                    rx.el.section(
                        rx.el.div(
                            rx.el.p(
                                "FINAL STEP",
                                class_name="text-[10px] tracking-[0.5em] uppercase text-amber-200/70 font-light mb-6",
                            ),
                            rx.el.h1(
                                "Check",
                                rx.el.span("out", class_name="italic"),
                                class_name="font-['Cormorant_Garamond'] text-5xl sm:text-6xl md:text-7xl text-stone-100 font-extralight",
                            ),
                            class_name="max-w-[1600px] mx-auto px-5 md:px-12 pt-12 md:pt-20 pb-8 md:pb-12",
                        ),
                    ),
                    rx.el.section(
                        rx.el.div(
                            rx.el.div(
                                address_form(),
                                class_name="md:col-span-2",
                            ),
                            rx.el.div(
                                review_panel(),
                                class_name="md:col-span-1",
                            ),
                            class_name="grid grid-cols-1 md:grid-cols-3 gap-10 md:gap-12 lg:gap-16",
                        ),
                        class_name="max-w-[1600px] mx-auto px-5 md:px-12 pb-20 md:pb-32",
                    ),
                ),
            ),
        ),
    )
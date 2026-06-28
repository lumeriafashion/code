import reflex as rx
from lumeria_ai_fashion_mvp.components.nav import navbar
from lumeria_ai_fashion_mvp.components.footer import footer
from lumeria_ai_fashion_mvp.components.home import home_page
from lumeria_ai_fashion_mvp.components.discover import discover_page
from lumeria_ai_fashion_mvp.components.ai_match import ai_match_page
from lumeria_ai_fashion_mvp.components.ai_stylist import ai_stylist_page
from lumeria_ai_fashion_mvp.components.product_detail import product_detail_page
from lumeria_ai_fashion_mvp.components.cart import cart_page
from lumeria_ai_fashion_mvp.components.checkout import checkout_page
from lumeria_ai_fashion_mvp.components.admin import admin_page
from lumeria_ai_fashion_mvp.states.product_state import ProductState
from lumeria_ai_fashion_mvp.states.checkout_state import CheckoutState


def layout(content: rx.Component) -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(content),
        footer(),
        class_name="min-h-screen bg-black font-['DM_Sans']",
    )


def index() -> rx.Component:
    return layout(home_page())


def discover() -> rx.Component:
    return layout(discover_page())


def ai_match() -> rx.Component:
    return layout(ai_match_page())


def product() -> rx.Component:
    return layout(product_detail_page())


def cart() -> rx.Component:
    return layout(cart_page())


def checkout() -> rx.Component:
    return layout(checkout_page())


def admin() -> rx.Component:
    return layout(admin_page())


def ai_stylist() -> rx.Component:
    return layout(ai_stylist_page())


app = rx.App(
    theme=rx.theme(appearance="light"),
    stylesheets=["/lumeria.css"],
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(
            rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""
        ),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=DM+Sans:wght@300;400;500&display=swap",
            rel="stylesheet",
        ),
        rx.el.meta(
            name="viewport",
            content="width=device-width, initial-scale=1, maximum-scale=5",
        ),
    ],
    style={"background": "#000", "color": "#f5f5f4"},
)
app.add_page(
    product,
    route="/product/[product_id]",
    on_load=ProductState.reset_detail,
)
app.add_page(index, route="/")
app.add_page(discover, route="/discover")
app.add_page(ai_match, route="/ai-match")
app.add_page(cart, route="/cart")
app.add_page(checkout, route="/checkout", on_load=CheckoutState.reset_checkout)
app.add_page(admin, route="/admin")
app.add_page(ai_stylist, route="/ai-stylist")
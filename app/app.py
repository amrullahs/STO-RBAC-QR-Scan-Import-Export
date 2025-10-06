import reflex as rx
from app.states.auth_state import AuthState
from app.pages.sign_in import sign_in
from app.components.sidebar import sidebar


def index() -> rx.Component:
    return rx.el.div(
        rx.cond(
            AuthState.is_authenticated,
            rx.el.div(
                sidebar(),
                rx.el.main(
                    rx.el.h1("Dashboard"),
                    rx.el.p(f"Welcome, {AuthState.user['full_name']}!"),
                    class_name="ml-64 p-8",
                ),
                class_name="flex",
            ),
            sign_in(),
        ),
        class_name="font-['Inter'] bg-white",
    )


app = rx.App(
    theme=rx.theme(appearance="light", accent_color="purple", radius="medium"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/", on_load=AuthState.check_auth)
app.add_page(sign_in, route="/sign-in")
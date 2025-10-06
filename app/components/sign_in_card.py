import reflex as rx
from app.states.auth_state import AuthState


def sign_in_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("box-select", size=48, class_name="text-purple-600 mb-4"),
            rx.el.h1("Stock Taking App", class_name="text-3xl font-bold text-gray-800"),
            rx.el.p("Please sign in to continue", class_name="text-gray-500 mt-2"),
            class_name="text-center",
        ),
        rx.el.form(
            rx.el.div(
                rx.el.label("Email", class_name="text-sm font-medium text-gray-700"),
                rx.el.input(
                    type="email",
                    placeholder="user@example.com",
                    name="email",
                    required=True,
                    class_name="w-full px-4 py-2 mt-1 border border-gray-300 rounded-md focus:ring-purple-500 focus:border-purple-500",
                ),
                class_name="w-full",
            ),
            rx.el.div(
                rx.el.label("Password", class_name="text-sm font-medium text-gray-700"),
                rx.el.input(
                    type="password",
                    name="password",
                    required=True,
                    class_name="w-full px-4 py-2 mt-1 border border-gray-300 rounded-md focus:ring-purple-500 focus:border-purple-500",
                ),
                class_name="w-full",
            ),
            rx.el.button(
                "Sign In",
                type="submit",
                class_name="w-full bg-purple-600 text-white py-2 px-4 rounded-md hover:bg-purple-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-purple-500 transition-colors duration-300 font-semibold",
            ),
            class_name="flex flex-col items-center space-y-6 w-full",
            on_submit=AuthState.sign_in,
        ),
        class_name="w-full max-w-md p-8 space-y-8 bg-white rounded-xl shadow-lg border border-gray-200 font-['Inter']",
    )
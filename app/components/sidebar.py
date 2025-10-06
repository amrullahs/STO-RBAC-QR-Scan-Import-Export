import reflex as rx
from app.states.auth_state import AuthState


def sidebar_link(text: str, href: str, icon: str) -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.icon(icon, size=20),
            rx.el.span(text),
            class_name="flex items-center space-x-4 px-4 py-2 text-gray-700 hover:bg-purple-100 hover:text-purple-800 rounded-md transition-colors duration-200",
        ),
        href=href,
        class_name="block",
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.icon("box-select", size=32, class_name="text-purple-600"),
                rx.el.h2("STO App", class_name="text-2xl font-bold text-gray-800"),
                class_name="flex items-center space-x-3 p-4 border-b border-gray-200",
            ),
            rx.el.nav(
                rx.el.div(
                    sidebar_link("Dashboard", "/", "layout-dashboard"),
                    class_name="space-y-1",
                ),
                rx.el.div(
                    rx.el.h3(
                        "STO",
                        class_name="px-4 pt-4 pb-2 text-xs font-semibold text-gray-400 uppercase tracking-wider",
                    ),
                    sidebar_link("STO Periods", "/sto/periods", "calendar-days"),
                    sidebar_link("STO Stations", "/sto/stations", "clipboard-check"),
                    class_name="space-y-1",
                ),
                rx.el.div(
                    rx.el.h3(
                        "Master Data",
                        class_name="px-4 pt-4 pb-2 text-xs font-semibold text-gray-400 uppercase tracking-wider",
                    ),
                    sidebar_link("Items", "/master/items", "package"),
                    sidebar_link("WorkGroups", "/master/workgroups", "users"),
                    sidebar_link("WorkStations", "/master/workstations", "server"),
                    class_name="space-y-1",
                ),
                rx.el.div(
                    rx.el.h3(
                        "System",
                        class_name="px-4 pt-4 pb-2 text-xs font-semibold text-gray-400 uppercase tracking-wider",
                    ),
                    sidebar_link("User Management", "/admin/users", "user-cog"),
                    sidebar_link("Roles", "/admin/roles", "shield-check"),
                    class_name="space-y-1",
                ),
                class_name="flex-grow px-2",
            ),
            rx.el.div(
                rx.el.div(
                    rx.image(
                        src=f"https://api.dicebear.com/9.x/initials/svg?seed={AuthState.user['full_name']}",
                        class_name="w-10 h-10 rounded-full",
                    ),
                    rx.el.div(
                        rx.el.p(
                            AuthState.user["full_name"],
                            class_name="font-semibold text-gray-800 text-sm",
                        ),
                        rx.el.p(
                            AuthState.user["role_name"],
                            class_name="text-xs text-gray-500 capitalize",
                        ),
                        class_name="flex-grow",
                    ),
                    rx.el.button(
                        rx.icon("log-out", size=16),
                        on_click=AuthState.sign_out,
                        class_name="text-gray-500 hover:text-red-600",
                        variant="ghost",
                    ),
                    class_name="flex items-center space-x-3 p-4",
                ),
                class_name="border-t border-gray-200",
            ),
            class_name="flex flex-col h-full",
        ),
        class_name="w-64 bg-gray-50 border-r border-gray-200 fixed top-0 left-0 h-full font-['Inter']",
    )
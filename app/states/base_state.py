import reflex as rx
from typing import TypedDict


class UserData(TypedDict):
    id: int
    username: str
    email: str
    full_name: str
    role_name: str


class BaseState(rx.State):
    user: UserData | None = None

    @rx.var
    def is_authenticated(self) -> bool:
        return self.user is not None

    @rx.event
    def has_role(self, role: str) -> bool:
        return self.user is not None and self.user["role_name"] == role

    @rx.var
    def is_super_admin(self) -> bool:
        return self.has_role("super-admin")

    @rx.var
    def is_admin_sto(self) -> bool:
        return self.has_role("admin-sto")

    @rx.var
    def is_leader(self) -> bool:
        return self.has_role("leader")
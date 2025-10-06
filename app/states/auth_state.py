import reflex as rx
import bcrypt
import jwt
import logging
from datetime import datetime, timedelta, timezone
from sqlalchemy import text
from app.states.base_state import BaseState, UserData
from typing import cast

JWT_SECRET = "super-secret-key-that-is-long-and-secure"
ALGORITHM = "HS256"


class AuthState(BaseState):
    token: str | None = None

    @rx.var
    def is_authenticated(self) -> bool:
        try:
            if not self.token:
                return False
            payload = jwt.decode(self.token, JWT_SECRET, algorithms=[ALGORITHM])
            return payload["exp"] > datetime.now(timezone.utc).timestamp()
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError) as e:
            logging.exception(f"Error decoding token: {e}")
            return False

    @rx.event
    async def sign_in(self, form_data: dict):
        email = form_data.get("email", "").lower()
        password = form_data.get("password", "")
        if not email or not password:
            return rx.toast.error("Email and password are required.")
        async with rx.asession() as session:
            result = await session.execute(
                text(
                    "SELECT users.id, users.username, users.email, users.full_name, users.password_hash, roles.name as role_name FROM users JOIN roles ON users.role_id = roles.id WHERE lower(users.email) = :email"
                ),
                {"email": email},
            )
            user_row = result.first()
        if user_row and bcrypt.checkpw(
            password.encode("utf-8"), user_row.password_hash.encode("utf-8")
        ):
            user_data = cast(
                UserData,
                {
                    "id": user_row.id,
                    "username": user_row.username,
                    "email": user_row.email,
                    "full_name": user_row.full_name,
                    "role_name": user_row.role_name,
                },
            )
            self.user = user_data
            payload = {
                "user_id": self.user["id"],
                "role": self.user["role_name"],
                "exp": datetime.now(timezone.utc) + timedelta(hours=24),
                "iat": datetime.now(timezone.utc),
            }
            self.token = jwt.encode(payload, JWT_SECRET, algorithm=ALGORITHM)
            return rx.redirect("/")
        else:
            return rx.toast.error("Invalid email or password.")

    @rx.event
    def sign_out(self):
        self.user = None
        self.token = None
        return rx.redirect("/sign-in")

    @rx.event
    async def check_auth(self):
        if not self.is_authenticated:
            return rx.redirect("/sign-in")
        elif not self.user:
            try:
                payload = jwt.decode(self.token, JWT_SECRET, algorithms=[ALGORITHM])
                user_id = payload["user_id"]
                async with rx.asession() as session:
                    result = await session.execute(
                        text(
                            "SELECT users.id, users.username, users.email, users.full_name, roles.name as role_name FROM users JOIN roles ON users.role_id = roles.id WHERE users.id = :user_id"
                        ),
                        {"user_id": user_id},
                    )
                    user_row = result.first()
                if user_row:
                    self.user = cast(
                        UserData,
                        {
                            "id": user_row.id,
                            "username": user_row.username,
                            "email": user_row.email,
                            "full_name": user_row.full_name,
                            "role_name": user_row.role_name,
                        },
                    )
                else:
                    return AuthState.sign_out()
            except (jwt.ExpiredSignatureError, jwt.InvalidTokenError) as e:
                logging.exception(f"Error checking auth: {e}")
                return AuthState.sign_out()
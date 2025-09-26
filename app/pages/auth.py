import reflex as rx
from app.components.layout import layout
from app.states.state import AuthState


def auth_form_field(
    placeholder: str, name: str, type: str, value: rx.Var | None = None
) -> rx.Component:
    return rx.el.div(
        rx.el.input(
            placeholder=placeholder,
            name=name,
            type=type,
            default_value=value,
            class_name="w-full p-3 bg-black/30 border border-gray-600 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500",
        ),
        class_name="mb-4",
    )


def login_form() -> rx.Component:
    return rx.el.form(
        auth_form_field(
            placeholder="Email", name="email", type="email", value=AuthState.email
        ),
        auth_form_field(placeholder="Password", name="password", type="password"),
        rx.el.button(
            "Log In",
            type="submit",
            class_name="w-full p-3 bg-blue-600 text-white rounded-lg font-semibold shadow-lg transition-all duration-300 transform hover:scale-105 glow-shadow-hover",
        ),
        on_submit=AuthState.handle_login,
        reset_on_submit=True,
        class_name="w-full",
    )


def signup_form() -> rx.Component:
    return rx.el.form(
        auth_form_field(
            placeholder="Username",
            name="username",
            type="text",
            value=AuthState.username,
        ),
        auth_form_field(
            placeholder="Email", name="email", type="email", value=AuthState.email
        ),
        auth_form_field(placeholder="Password", name="password", type="password"),
        auth_form_field(
            placeholder="Confirm Password", name="confirm_password", type="password"
        ),
        rx.el.button(
            "Sign Up",
            type="submit",
            class_name="w-full p-3 bg-purple-600 text-white rounded-lg font-semibold shadow-lg transition-all duration-300 transform hover:scale-105 glow-shadow-hover",
        ),
        on_submit=AuthState.handle_signup,
        reset_on_submit=True,
        class_name="w-full",
    )


def auth_tab(name: str) -> rx.Component:
    return rx.el.button(
        name.capitalize(),
        on_click=lambda: AuthState.set_tab(name),
        class_name=rx.cond(
            AuthState.current_tab == name,
            "px-6 py-2 text-lg font-semibold text-white border-b-2 border-blue-400 transition-all",
            "px-6 py-2 text-lg font-semibold text-gray-500 hover:text-white transition-all",
        ),
    )


def auth() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    auth_tab("login"),
                    auth_tab("signup"),
                    class_name="flex justify-center border-b border-gray-700 mb-6",
                ),
                rx.cond(
                    AuthState.form_error != "",
                    rx.el.div(
                        AuthState.form_error,
                        class_name="p-3 mb-4 text-center text-white bg-red-500/50 border border-red-600 rounded-lg",
                    ),
                    rx.fragment(),
                ),
                rx.el.div(
                    rx.cond(
                        AuthState.current_tab == "login", login_form(), signup_form()
                    ),
                    class_name="form-transition",
                ),
                class_name="w-full max-w-md p-8 bg-black/40 backdrop-blur-lg border border-gray-700 rounded-2xl shadow-2xl neon-border",
            ),
            class_name="min-h-[calc(100vh-80px)] flex items-center justify-center p-4",
        )
    )
import reflex as rx
from app.states.state import MoodState


def glowing_button(text: str, href: str) -> rx.Component:
    return rx.el.a(
        rx.el.button(
            text,
            class_name="px-6 py-2 bg-blue-500/20 border border-blue-400 text-white rounded-lg shadow-lg transition-all duration-300 transform hover:scale-105 glow-shadow-hover",
        ),
        href=href,
    )


def navbar() -> rx.Component:
    return rx.el.div(
        rx.el.a(
            rx.icon("bot", class_name="w-8 h-8 text-cyan-300"),
            href="/",
            class_name="flex items-center space-x-2",
        ),
        rx.el.div(
            glowing_button("Home", "/"),
            glowing_button("Chat", "/chat"),
            rx.el.div(class_name="w-px h-6 bg-gray-600"),
            glowing_button("Login / Signup", "/auth"),
            class_name="flex items-center space-x-4",
        ),
        class_name="fixed top-0 left-0 right-0 z-50 flex items-center justify-between p-4 glass-morphism-nav",
    )


def layout(child: rx.Component) -> rx.Component:
    return rx.el.main(
        navbar(),
        rx.el.div(child, class_name="pt-20 page-transition"),
        class_name=rx.cond(
            MoodState.current_mood == "happy",
            "font-['Inter'] aurora-background-happy text-white min-h-screen",
            rx.cond(
                MoodState.current_mood == "calm",
                "font-['Inter'] aurora-background-calm text-white min-h-screen",
                rx.cond(
                    MoodState.current_mood == "sad",
                    "font-['Inter'] aurora-background-sad text-white min-h-screen",
                    "font-['Inter'] aurora-background text-white min-h-screen",
                ),
            ),
        ),
    )
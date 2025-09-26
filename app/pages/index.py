import reflex as rx
from app.components.layout import layout


def feature_card(icon: str, title: str, text: str) -> rx.Component:
    return rx.el.div(
        rx.icon(icon, class_name="w-10 h-10 text-cyan-300 mb-4"),
        rx.el.h3(title, class_name="text-xl font-semibold mb-2"),
        rx.el.p(text, class_name="text-gray-400 mb-4 text-sm"),
        rx.el.button(
            "Learn More",
            class_name="mt-auto px-4 py-2 glass-button rounded-lg text-sm font-semibold",
        ),
        class_name="flex flex-col items-start p-6 glass-morphism rounded-2xl h-full reveal-animation",
    )


def index() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "A space to be heard.",
                    class_name="text-5xl md:text-7xl font-bold text-white text-center",
                ),
                rx.el.p(
                    "Engage with an intelligent AI that listens, learns, and supports you in a beautiful, private, and serene digital environment.",
                    class_name="mt-4 text-lg text-gray-300 max-w-2xl text-center",
                ),
                rx.el.div(
                    rx.el.iframe(
                        src="https://my.spline.design/softlypulsatingorb-b54199c09c3725e2e505802d334e12e8/",
                        frame_border="0",
                        width="100%",
                        height="100%",
                    ),
                    class_name="w-full h-96 md:h-[500px] my-12 pointer-events-none",
                ),
                class_name="flex flex-col items-center justify-center text-center px-4",
            ),
            rx.el.div(
                feature_card(
                    "clock",
                    "Always Available",
                    "Your AI companion is here for you 24/7, ready to listen whenever you need it.",
                ),
                feature_card(
                    "shield",
                    "Completely Private",
                    "Your conversations are encrypted and stored securely. Your privacy is our priority.",
                ),
                feature_card(
                    "brain-circuit",
                    "Intelligently Adapts",
                    "Our AI learns from your conversations to provide a more personalized and supportive experience.",
                ),
                class_name="grid md:grid-cols-3 gap-8 max-w-6xl mx-auto px-4 pb-20",
            ),
            class_name="w-full",
        )
    )
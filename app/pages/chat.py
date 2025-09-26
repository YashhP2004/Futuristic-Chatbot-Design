import reflex as rx
from app.components.layout import layout
from app.states.state import ChatState, MoodState


def message_bubble(message: ChatState.messages) -> rx.Component:
    is_user = message["user"] == "You"
    return rx.el.div(
        rx.el.div(
            message["text"], class_name="p-4 rounded-2xl glass-morphism fluid-fade-in"
        ),
        class_name=rx.cond(is_user, "flex justify-end", "flex items-center space-x-3"),
    )


def ai_message_bubble(message: ChatState.messages) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(class_name="w-10 h-10 rounded-full bg-white/10 flex-shrink-0"),
            class_name="breathing-glow",
        ),
        rx.el.div(
            message["text"], class_name="p-4 rounded-2xl glass-morphism fluid-fade-in"
        ),
        class_name="flex items-start space-x-3",
    )


def typing_indicator() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                class_name="w-10 h-10 rounded-full bg-white/10 flex-shrink-0 breathing-glow"
            )
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(class_name="typing-dot"),
                rx.el.div(class_name="typing-dot"),
                rx.el.div(class_name="typing-dot"),
                class_name="flex space-x-1",
            ),
            class_name="p-4 rounded-2xl glass-morphism",
        ),
        class_name="flex items-center space-x-3",
    )


def mood_selector() -> rx.Component:
    return rx.el.div(
        rx.el.p("How are you feeling today?", class_name="text-center text-lg mb-4"),
        rx.el.div(
            rx.foreach(
                MoodState.mood_options,
                lambda mood: rx.el.button(
                    rx.icon(mood[1]),
                    on_click=MoodState.set_mood(mood[0]),
                    class_name=f"p-4 rounded-full glass-button transition-all duration-300 hover:scale-110 hover:shadow-lg {mood[2]}",
                ),
            ),
            class_name="flex justify-center items-center space-x-4",
        ),
        class_name="p-6 rounded-2xl glass-morphism mb-4",
    )


def chat() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.foreach(
                        ChatState.messages,
                        lambda msg: rx.cond(
                            msg["user"] == "You",
                            message_bubble(msg),
                            ai_message_bubble(msg),
                        ),
                    ),
                    rx.cond(ChatState.is_typing, typing_indicator(), rx.el.div()),
                    class_name="flex-grow p-4 space-y-4 overflow-y-auto",
                ),
                rx.cond(MoodState.show_mood_selector, mood_selector(), rx.fragment()),
                rx.el.div(
                    rx.el.form(
                        rx.el.input(
                            placeholder="Type a message...",
                            name="user_input",
                            class_name="flex-grow p-3 bg-black/20 border-none rounded-l-lg text-white placeholder-gray-400 focus:outline-none ring-0",
                        ),
                        rx.el.button(
                            rx.icon("arrow-up", class_name="w-6 h-6"),
                            type="submit",
                            class_name="p-3 glass-button rounded-r-lg font-semibold transition-all duration-300 transform hover:scale-105",
                        ),
                        on_submit=ChatState.handle_submit,
                        reset_on_submit=True,
                        class_name="flex w-full glass-morphism rounded-lg",
                    ),
                    class_name="p-4 border-t border-white/10",
                ),
                class_name="flex flex-col h-[calc(100vh-80px)] max-w-3xl mx-auto bg-black/20 backdrop-blur-lg border-x border-white/10",
            )
        )
    )
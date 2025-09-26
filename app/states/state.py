import reflex as rx
import asyncio
from typing import TypedDict


class Message(TypedDict):
    user: str
    text: str


class MoodState(rx.State):
    current_mood: str = "default"
    show_mood_selector: bool = True
    mood_options: list[list[str]] = [
        ["happy", "smile", "hover:shadow-yellow-300/50"],
        ["sad", "frown", "hover:shadow-blue-300/50"],
        ["calm", "anchor", "hover:shadow-green-300/50"],
        ["excited", "zap", "hover:shadow-orange-300/50"],
    ]

    def set_mood(self, mood: str):
        self.current_mood = mood
        self.show_mood_selector = False


class ChatState(rx.State):
    messages: list[Message] = []
    user_input: str = ""
    is_typing: bool = False

    @rx.event
    def handle_submit(self, form_data: dict):
        user_message = form_data.get("user_input")
        if not user_message:
            return
        self.messages.append({"user": "You", "text": user_message})
        self.user_input = ""
        return ChatState.process_bot_response

    @rx.event(background=True)
    async def process_bot_response(self):
        async with self:
            self.is_typing = True
        await asyncio.sleep(1.5)
        bot_response = "This is a simulated response from your serene AI assistant."
        async with self:
            self.messages.append({"user": "Bot", "text": bot_response})
            self.is_typing = False


class AuthState(rx.State):
    current_tab: str = "login"
    username: str = ""
    email: str = ""
    password: str = ""
    confirm_password: str = ""
    form_error: str = ""

    def set_tab(self, tab: str):
        self.current_tab = tab
        self.form_error = ""
        self._reset_fields()

    def _reset_fields(self):
        self.username = ""
        self.email = ""
        self.password = ""
        self.confirm_password = ""
        self.form_error = ""

    def _validate_signup(self, form_data: dict):
        self.username = form_data.get("username", "")
        self.email = form_data.get("email", "")
        self.password = form_data.get("password", "")
        self.confirm_password = form_data.get("confirm_password", "")
        if not all([self.username, self.email, self.password, self.confirm_password]):
            self.form_error = "All fields are required."
            return False
        if self.password != self.confirm_password:
            self.form_error = "Passwords do not match."
            return False
        self.form_error = ""
        return True

    def handle_signup(self, form_data: dict):
        if self._validate_signup(form_data):
            return rx.redirect("/chat")

    def _validate_login(self, form_data: dict):
        self.email = form_data.get("email", "")
        self.password = form_data.get("password", "")
        if not self.email or not self.password:
            self.form_error = "Email and password are required."
            return False
        self.form_error = ""
        return True

    def handle_login(self, form_data: dict):
        if self._validate_login(form_data):
            return rx.redirect("/chat")
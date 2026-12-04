"""In-memory conversation history for one running chat session."""

from __future__ import annotations


class ConversationMemory:
    """Store successful user/assistant exchanges in their original order."""

    def __init__(self) -> None:
        self._messages: list[dict[str, str]] = []

    def as_messages(self) -> list[dict[str, str]]:
        """Return a copy suitable for an OpenAI-compatible chat request."""
        return [message.copy() for message in self._messages]

    def add_turn(self, user_text: str, assistant_text: str) -> None:
        self._messages.extend(
            [
                {"role": "user", "content": user_text},
                {"role": "assistant", "content": assistant_text},
            ]
        )

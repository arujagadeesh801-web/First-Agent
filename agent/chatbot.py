"""OpenRouter-backed conversational agent."""

from __future__ import annotations

import requests

from agent.memory import ConversationMemory


OPENROUTER_CHAT_URL = "https://openrouter.ai/api/v1/chat/completions"


class AgentError(Exception):
    """A user-safe error raised when the agent cannot get a response."""


class Chatbot:
    def __init__(self, api_key: str, model: str, system_prompt: str, timeout: int = 45) -> None:
        self._api_key = api_key
        self._model = model
        self._system_prompt = system_prompt
        self._timeout = timeout
        self.memory = ConversationMemory()

    def reply(self, user_text: str) -> str:
        """Send the current conversation to OpenRouter and return its reply."""
        messages = [
            {"role": "system", "content": self._system_prompt},
            *self.memory.as_messages(),
            {"role": "user", "content": user_text},
        ]
        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }
        payload = {"model": self._model, "messages": messages}

        try:
            response = requests.post(
                OPENROUTER_CHAT_URL,
                headers=headers,
                json=payload,
                timeout=self._timeout,
            )
        except requests.Timeout as exc:
            raise AgentError("The request timed out. Please try again.") from exc
        except requests.ConnectionError as exc:
            raise AgentError("Could not connect to OpenRouter. Check your network and try again.") from exc
        except requests.RequestException as exc:
            raise AgentError("A network error prevented the request. Please try again.") from exc

        if response.status_code in (401, 403):
            raise AgentError("OpenRouter rejected the API key or access. Check OPENROUTER_API_KEY and account access.")
        if response.status_code == 429:
            raise AgentError("OpenRouter rate limit or quota reached. Please wait or check your account limits.")
        if response.status_code >= 500:
            raise AgentError("OpenRouter is temporarily unavailable. Please try again later.")
        if not response.ok:
            raise AgentError(f"OpenRouter returned HTTP {response.status_code}. Check your model and request settings.")

        try:
            data = response.json()
            answer = data["choices"][0]["message"]["content"]
        except (ValueError, KeyError, IndexError, TypeError) as exc:
            raise AgentError("OpenRouter returned an unexpected response. Please try again.") from exc

        if not isinstance(answer, str) or not answer.strip():
            raise AgentError("The model returned an empty response. Please try again.")

        self.memory.add_turn(user_text, answer)
        return answer.strip()

from datetime import timedelta, timezone

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

# Export .env (including provider API keys) to the environment for Pydantic AI.
load_dotenv()


class Settings(BaseSettings):
    """Runtime settings from environment. Unknown variables (API keys) are ignored."""

    model_config = SettingsConfigDict(extra="ignore")

    max_input_chars: int = 512
    # None = do not send temperature. Reasoning models reject it.
    temperature: float | None = None
    # One card (about 300 words) plus reasoning tokens fits within this.
    # max_output_tokens: int = 2000
    # Gemini Helium counts its thinking here: half its cards failed at 6000.
    max_output_tokens: int = 12000
    # Seconds to wait for the model before giving up and inviting a retry.
    request_timeout: float = 60.0
    supabase_url: str = ""
    supabase_key: str = ""


settings = Settings()

# --- Model ---
# Pydantic AI "provider:model" string. The matching API key goes in .env.
# MODEL_NAME = "google:gemini-3.7-flash"
# MODEL_NAME = "openai:gpt-5.4-mini"
MODEL_NAME = "openai:gpt-6-luna"
# MODEL_NAME = "openai:gpt-6.1-terra"
# MODEL_NAME = "anthropic:claude-haiku-5-5"
# Per-perspective model; perspectives not listed use MODEL_NAME.
# PERSPECTIVE_MODELS = {"love_joy": "openai:gpt-6.1-sol"}
# PERSPECTIVE_MODELS = {"love_joy": "openai:gpt-6.1-terra"}
# PERSPECTIVE_MODELS = {"love_joy": "google:gemini-helium"}
PERSPECTIVE_MODELS = {"love_joy": "openai:gpt-6-luna"}
# PERSPECTIVE_MODELS = {"love_joy": "anthropic:claude-haiku-5-5"}
# PERSPECTIVE_MODELS = {"love_joy": "google:gemini-3.8-flash"}


def model_name(perspective: str) -> str:
    if MODEL_NAME == "test":  # a dry run never calls a real model
        return MODEL_NAME
    return PERSPECTIVE_MODELS.get(perspective, MODEL_NAME)


# Reasoning effort: "minimal", "low", "medium" or "high". None = do not send it.
# REASONING_EFFORT = "low"
# REASONING_EFFORT = None
# REASONING_EFFORT = "medium"
REASONING_EFFORT = "high"
# Per-perspective effort; perspectives not listed use REASONING_EFFORT.
PERSPECTIVE_EFFORT = {"love_joy": "medium"}


def reasoning_effort(perspective: str) -> str | None:
    return PERSPECTIVE_EFFORT.get(perspective, REASONING_EFFORT)

# --- Perspectives: key (DB value, and key in prompts.PROMPT_FILES) -> label. Order is display order. ---
PERSPECTIVES = {
    "willingness": "Willingness + Reason",
    "love_joy": "Love & Joy",
}
# SHOW_WILLINGNESS = False  # False: no Willingness card, and no model call for it
# SHOW_LOVE = False  # False: no Love & Joy card, and no model call for it
# SHOW_WILLINGNESS = True  # False: no Willingness card, and no model call for it
SHOW_WILLINGNESS = False  # False: no Willingness card, and no model call for it
SHOW_LOVE = True  # False: no Love & Joy card, and no model call for it
# SHOW_LOVE = False  # False: no Love & Joy card, and no model call for it

# Saved with every card; history lists only this version.
CARD_VERSION = "v6"

LOCAL_DB = (
    False  # True: show the live card only; nothing is saved to or read from Supabase
)

# True: a second call rewrites each Love & Joy draft the way the client corrects them
# (prompt/dump/love_joy_correct.md). False: show the first draft, one call.
CORRECT_LOVE_JOY = False

CRISIS_RULES = False  # False: drop the Crisis exception section from the prompt (internal testing only)
# CRISIS_RULES = True  # False: drop the Crisis exception section from the prompt (internal testing only)

# --- Card length (words) ---
HOOK_MIN_WORDS = 20
HOOK_MAX_WORDS = 30
EXPANDED_MIN_WORDS = 35
EXPANDED_MAX_WORDS = 50
PRACTISE_MIN_WORDS = 30
PRACTISE_MAX_WORDS = 49
CLOSING_MIN_WORDS = 8
CLOSING_MAX_WORDS = 12
# Per-perspective hook range; perspectives not listed use HOOK_MIN/MAX_WORDS.
HOOK_WORDS = {"love_joy": (25, 30)}


def hook_words(perspective: str | None = None) -> tuple[int, int]:
    return HOOK_WORDS.get(perspective, (HOOK_MIN_WORDS, HOOK_MAX_WORDS))


# Words allowed over any field's max before the validator asks for a retry.
WORD_LIMIT_SLACK = 5
# Per-perspective practise range; perspectives not listed use the two lines above.
PRACTISE_WORDS = {"willingness": (30, 49), "love_joy": (30, 49)}


def practise_words(perspective: str | None = None) -> tuple[int, int]:
    return PRACTISE_WORDS.get(perspective, (PRACTISE_MIN_WORDS, PRACTISE_MAX_WORDS))


# Per-perspective closing range; perspectives not listed use CLOSING_MIN/MAX_WORDS.
CLOSING_WORDS = {"love_joy": (7, 9)}
# Perspectives whose practise and closing maximums are hard limits, with no slack.
STRICT_LIMITS = {"love_joy"}


def closing_words(perspective: str | None = None) -> tuple[int, int]:
    return CLOSING_WORDS.get(perspective, (CLOSING_MIN_WORDS, CLOSING_MAX_WORDS))


def word_slack(perspective: str | None = None) -> int:
    return 0 if perspective in STRICT_LIMITS else WORD_LIMIT_SLACK


# --- History ---
HISTORY_LIMIT = 50
DISPLAY_TZ = timezone(timedelta(hours=5, minutes=30))
DISPLAY_TZ_LABEL = "IST"

# --- UI text ---
APP_TITLE = f"Sacred Self - {CARD_VERSION}"
INPUT_PLACEHOLDER = (
    "My child keeps making the same mistakes despite repeated corrections."
)
SPINNER_TEXT = "Reflecting..."
PRACTISE_LABEL = "Practise"
FEEDBACK_HEADING = "Your feedback"
FEEDBACK_SO_FAR = "Feedback so far"
FEEDBACK_NONE = "No feedback yet."
FEEDBACK_COMMENT_LABEL = "Comment (optional)"
FEEDBACK_SUBMIT_LABEL = "Send feedback"
FEEDBACK_THANKS = "Thanks. Your feedback is saved."
TAB_NEW_LABEL = "New card"
TAB_HISTORY_LABEL = "History"
HISTORY_EMPTY = "No saved cards yet."
HISTORY_OFF = "History is off while LOCAL_DB is True."
FALLBACK_MESSAGE = "I can't help with it."

# --- Error messages ---
ERROR_EMPTY_INPUT = "Please describe your situation first."
ERROR_INPUT_TOO_LONG = "Please keep your message under {max} characters."
ERROR_TIMEOUT = "This is taking longer than expected. Please try again."
ERROR_PARTIAL = "One perspective could not be generated. Please try again."
ERROR_SAVE = "Your card is shown, but it could not be saved."
ERROR_HISTORY = "The history could not be loaded."
ERROR_FEEDBACK = "Your feedback could not be saved. Please try again."
ERROR_GENERIC = "Something went wrong while generating the card. Please try again."
ERROR_NO_PERSPECTIVE = "No perspective is switched on. Turn one on in config.py."

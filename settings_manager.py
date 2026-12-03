
import json
from pathlib import Path

DATA_DIR = Path("data")
SETTINGS_FILE = DATA_DIR / "settings.json"

DEFAULT_SETTINGS = {
    "monthly_budget": 10000.0,
    "monthly_income": 25000.0
}


def load_settings():
    """Load saved financial settings or create defaults."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not SETTINGS_FILE.exists():
        save_settings(DEFAULT_SETTINGS)
        return DEFAULT_SETTINGS.copy()

    try:
        with open(SETTINGS_FILE, "r", encoding="utf-8") as file:
            settings = json.load(file)

        return {
            "monthly_budget": max(
                0.0,
                float(settings.get("monthly_budget", 10000.0))
            ),
            "monthly_income": max(
                0.0,
                float(settings.get("monthly_income", 25000.0))
            )
        }

    except (json.JSONDecodeError, TypeError, ValueError):
        save_settings(DEFAULT_SETTINGS)
        return DEFAULT_SETTINGS.copy()


def save_settings(settings):
    """Save financial settings permanently."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    clean_settings = {
        "monthly_budget": max(
            0.0,
            float(settings["monthly_budget"])
        ),
        "monthly_income": max(
            0.0,
            float(settings["monthly_income"])
        )
    }

    with open(SETTINGS_FILE, "w", encoding="utf-8") as file:
        json.dump(clean_settings, file, indent=4)

    return clean_settings

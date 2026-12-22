import requests
import re
import os
from dotenv import load_dotenv
from google import genai
from models import Country, Holiday

load_dotenv()


class HolidayAPIClient:
    BASE_URL = "https://date.nager.at/api/v3"

    @staticmethod
    def validate_inputs(country_code, year):
        """Validates inputs using Regular Expressions before making network calls."""
        if not re.match(r"^[A-Z]{2}$", country_code.upper()):
            raise ValueError("Country code must be exactly a 2-letter code (e.g., NG, US, GB).")

        if not re.match(r"^\d{4}$", str(year)):
            raise ValueError("Year must be a valid 4-digit number (e.g., 2026).")

    def get_holidays(self, country_code, year):
        """Fetches public holiday events from the Nager.Date API."""
        self.validate_inputs(country_code, year)

        url = f"{self.BASE_URL}/PublicHolidays/{year}/{country_code.upper()}"

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            data = response.json()
            country_obj = Country(country_code)

            for item in data:
                holiday = Holiday(
                    name=item.get("name"),
                    local_name=item.get("localName"),
                    date=item.get("date"),
                    holiday_type="Public" if item.get("global") else "Regional"
                )
                country_obj.add_holiday(holiday)

            return country_obj

        except requests.exceptions.HTTPError:
            raise Exception(f"No records found for country '{country_code}' in the year '{year}'.")
        except requests.exceptions.RequestException:
            raise Exception("Network connection error. Please check your internet connection.")


class CultureGuideGenerator:
    """Manages cultural background extraction using the modern Google GenAI SDK."""

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found. Please check your .env file.")

        self.client = genai.Client(api_key=api_key)
        self.model_name = 'gemini-2.5-flash'

    def generate_guide(self, holiday_name, country_code):
        """Generates a structured cultural guide using the new SDK syntax."""
        prompt = f"""
        Provide a concise cultural and historical breakdown of the holiday '{holiday_name}' in the country '{country_code}'.
        Format your response exactly with these headers:

        [Historical Meaning / Origin:
        (Text description of roots)]

        [Key Cultural Customs / Traditions:
        (Traditional foods, practices)]

        Appropriate Greetings:
        (Common expressions in local language with translations)]

        Keep the tone informative, clean, and highly professional. Do not add conversational intro text.
        """

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
            )
            return response.text
        except Exception as e:
            return f"AI generation encountered an issue. Error details: {e}"

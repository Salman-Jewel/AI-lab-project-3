from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Please check your .env file or Streamlit Secrets."
    )

client = genai.Client(api_key=api_key)


def note_generator(cls, group, hours):
    try:

        prompt = f"""
        You are an expert academic study planner.

        Student Information:
        - Class: {cls}
        - Group: {group}
        - Daily Study Time: {hours} hours

        Task:
        Create a weekly study routine table for a student in Bangladesh.

        Requirements:
        1. Include all subjects for the selected class and group.
        2. Create a routine for 7 days.
        3. Balance difficult and easy subjects.
        4. Include short breaks.
        5. Allocate study time according to the daily available hours.
        6. Format the response as a markdown table.
        7. Write the response in English.
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"❌ Error: {str(e)}"

def question_ans(cls,group,question):
    try:

        prompt = f"""
        You are an expert academic study planner.

        Student class level : {cls}
        Student group : {group}
        Student question:{question}

        Task:
        Create a proper ans based on his class level and group.

        Requirements:
        1. Write the response in English.
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"❌ Error: {str(e)}"

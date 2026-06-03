import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(
    api_key=os.getenv("AIzaSyARmOA-sJ8K172Fy_kVCFBoTSxERmrni_Q")
)

model = genai.GenerativeModel("gemini-2.5-pro")
from google import genai
import os
from analyzer import analyzer
from dotenv import load_dotenv
load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=api_key)
def prompt(question,summary):
    content=client.models.generate_content(
        model="gemini-3.6-flash",
        contents=f"""You are a data analyst hose analyses the given dataframe and summary of the csv as per the question provided and give relevant and best answers as per that dataframe:{summary[0]} summary:{summary[1]} question:{question} rules:Dont include your explanation and markdowns just reply in a natural tone if the answer is not found jsut reply with a smooth tone saying the  details are not found please try again in a smooth way include the values if the question is about averages,means,maximum,minimum such things"""
    )
    return content.text
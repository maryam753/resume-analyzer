from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
client=genai.Client(api_key=os.getenv('GEMINI_API_KEY'))


def get_ats_score(CV_text):
    prompt=f"""analyze this CV and return a JSON response with:
     score (0-100 )
     reason (why this score)
     CV:  {CV_text}   
        
    Retrurn a response with JSON , no extra text"""
    response=client.models.generate_content(model='gemini-2.5-flash',contents=prompt)
    return response.text
    # return '{"score": 72, "reason": "Strong backend skills but missing some keywords"}'

def get_skill(CV_text,job_desc):
    
    prompt=f"""Analyze this CV and return a JSON response with :
  {{
    "found_skills" : ["skill1","skill2"],
    "missing_skills" : ["skill1","skill2"]
  }}
    found_skills=skill presnt in CV
    missing_skills= important tect skills not in CV

    If job_desc is provided below, compare CV skills against job_desc requirements.
    If job_desc is empty, just list general missing skills for the candidate's field.

    CV: {CV_text}
    job description:{job_desc}

    Return a response with JSON ,no extra text"""
    response=client.models.generate_content(model='gemini-2.5-flash',contents=prompt)
    return response.text
    # return '{"found_skills": ["PHP", "Laravel", "MySQL"], "missing_skills": ["Docker", "AWS", "Redis"]}'


def get_suggestion(CV_text):
    prompt=f""" Analyze this CV return a JSON response with 
    {{
    "suggestion" : ["point1","point2","point3"]
    }}
    
    CV: {CV_text}

    Return plain text in suggestions, no markdown, no ** symbols
    Return a response with JSON, no extra text"""
    response=client.models.generate_content(model='gemini-2.5-flash',contents=prompt)
    return response.text
      # return '{"suggestion": ["Add quantifiable achievements", "Use action verbs", "Add LinkedIn URL"]}'

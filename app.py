from flask import Flask
from flask import render_template
from dotenv import load_dotenv
from flask import request
from pdf_parser import extract_text
from gemini_helper import get_ats_score
from gemini_helper import get_skill
from gemini_helper import get_suggestion
from database import init_db,save_analysis,get_history
from datetime import datetime
import os
import json

app=Flask(__name__)
init_db()
load_dotenv()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload' , methods=['POST'])
def upload():
    if request.method=='POST':
        file = request.files['resume']
        filepath=os.path.join('uploads', file.filename)
        file.save(filepath)
        text=extract_text(filepath)
        score=get_ats_score(text)
        score=score.replace('```json','').replace('```','').strip()
        score_data=json.loads(score)
        date = datetime.now().strftime("%Y-%m-%d %H:%M")
        save_analysis(file.filename,score_data['score'],score_data['reason'],date)
        job_desc=request.form.get('job_desc','')
        skills=get_skill(text,job_desc)
        skills=skills.replace('```json','').replace('```','').strip()
        skill_data=json.loads(skills)
        suggestion=get_suggestion(text)
        suggestion=suggestion.replace('```json','').replace('```','').strip()
        suggestion_data=json.loads(suggestion)
        return render_template('result.html',score=score_data['score'], reason=score_data['reason'],found_skill=skill_data['found_skills'],missing_skill=skill_data['missing_skills'],suggestion=suggestion_data['suggestion'])
    
    else:
        return "there is an error in this file ",400
@app.route('/history')
def hsitory():
    data=get_history()
    return render_template('history.html',history=data)


if __name__=='__main__':
    app.run(debug=True)

import pandas as pd
from flask import Flask, render_template, request
#request --> handles data transfer btwn frontend&backend
#render_template --> renders html files

import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
#obj creation for flask app
app = Flask(__name__)

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

df = pd.read_csv('qa_data (1).csv')
context_text = ""
for _,row in df.iterrows():
    context_text += f"Q: {row['question']}\nA: {row['answer']}\n"

def ask_gemini(querry):
    prompt = f"""You are a helpful assistant. Use the following context to answer the question.
    Context:
    {context_text}
    Question: {querry}
 """
    response = model.generate_content(prompt)
    return response.text

#route creation
@app.route('/', methods=['GET', 'POST'])
#@app.route --> route decorator to bind a function to a URL
def home():
    answer = ""
    if request.method == 'POST':
        query = request.form['query']
        answer = ask_gemini(query)
    return render_template('index.html', answer=answer)

#server launch
if __name__ == '__main__':
    app.run()
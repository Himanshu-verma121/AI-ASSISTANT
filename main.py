from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from openai import OpenAI


app = Flask(__name__)

load_dotenv()

# groq

client = OpenAI(
    api_key=os.getenv("API_KEY_GROQ"),
    base_url="https://api.groq.com/openai/v1"
)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    try:
        question = request.form.get('question')

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful personal assistant."
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            temperature=0.7
        )

        answer = response.choices[0].message.content

        return jsonify({"response": answer})

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": str(e)}), 500


@app.route('/summarize', methods=['POST'])
def summarize():
    try:
        email_text = request.form.get('email')

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert email assistant."
                },
                {
                    "role": "user",
                    "content": f"Summarize this email in 2-3 sentences:\n\n{email_text}"
                }
            ],
            temperature=0.3
        )

        summary = response.choices[0].message.content

        return jsonify({"summary": summary})

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("API Key Found:", bool(os.getenv("API_KEY_GROQ")))
    app.run(debug=True)
    
    

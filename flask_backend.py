from ai_job import generate_job_with_ai
from flask import Flask, request, jsonify
from flask_cors import CORS


import first_rag
app = Flask(__name__)
CORS(app)   # taake Flutter se request aa sake (CORS error na aaye)

@app.route("/chat", methods=['POST'])
def chat():
    data = request.get_json()   # Flutter se bheja gaya JSON
    print("Raw JSON:", data)    # pura JSON print hoga

    # sirf message print karna ho to:
    user_message = data.get("message")
    print("User message:", user_message)
    answer=first_rag.hybrid_rag(user_message)
    print(answer)
    
    # ---- Yaha Response dena zaroori hai ----
    return jsonify({"reply": f"{answer}"})

@app.route("/job/generate", methods=["POST"])
def generate_job_post():
    data = request.get_json()
    details = data.get("details")

    prompt = f"""
You are an expert HR copywriter. Create a professional, polished, attractive,
and fully detailed job post using the information below. Write in natural English.

-------------------------
JOB DETAILS
-------------------------
{details}

-------------------------
Write a fully formatted job post with:
- Job Overview
- Responsibilities
- Required Skills
- Qualifications
- Salary Range
- Why Join Us
- How to Apply
-------------------------

Start writing the job post now:
"""

    ai_result = generate_job_with_ai(prompt)

    return jsonify({"job_post": ai_result})


if __name__ == "__main__":
   
    # print("\nQ: Who is Napolean hill")
    print("A:", first_rag.hybrid_rag("Who is nashra" 
    ))
app.run(host="0.0.0.0", port=5000, debug=True)
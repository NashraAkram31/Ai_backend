# from fastapi import FastAPI
# from pydantic import BaseModel
# from langchain_ollama import OllamaLLM

# app = FastAPI()

# llm = OllamaLLM(model="gemma3:1b")


# class JobRequest(BaseModel):
#     title: str
#     company: str
#     type: str
#     category: str
#     description: str
#     responsibilities: str
#     skills: str
#     experience: str
#     education: str
#     salaryMin: str
#     salaryMax: str
#     location: str
#     deadline: str
#     recruiter: str
#     email: str
#     contact: str
#     description :str


# @app.post("/job/generate")
# def generate_job_post(data: JobRequest):

#     prompt = f"""
# You are an expert HR copywriter. Create a professional, polished, attractive, 
# and fully detailed job post using the information below. Write in natural English.

# -------------------------
# JOB INFORMATION
# -------------------------
# Job Title: {data.title}
# Company: {data.company}
# Job Type: {data.type}
# Category: {data.category}
# Location: {data.location}
# Experience Level: {data.experience}
# Education Required: {data.education}
# Skills Required: {data.skills}
# Responsibilities: {data.responsibilities}
# description : {data.description}
# Min Salary: {data.salaryMin}
# Max Salary: {data.salaryMax}
# Application Deadline: {data.deadline}

# -------------------------
# CONTACT INFORMATION
# -------------------------
# Recruiter Name: {data.recruiter}
# Email: {data.email}
# Contact Number: {data.contact}

# -------------------------
# Write a fully formatted job post with:
# - Job Overview
# - Responsibilities
# - Required Skills
# - Qualifications
# - Salary Range
# - Why Join Us
# - Application Deadline
# - How to Apply
# -------------------------

# Start writing the job post now:
# """



#     result = llm.invoke(prompt)
#     return {"job_post": result}



from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="gemma3:1b")  
# ya jo model tum use kar rahi ho

def generate_job_with_ai(prompt: str) -> str:
    try:
        response = llm.invoke(prompt)
        return response
    except Exception as e:
        return f"AI Error: {str(e)}"


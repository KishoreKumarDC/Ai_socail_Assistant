# 🤖 AI Chatbot for Social Platform

A Multi-Platform AI Chatbot System with Cloud & Local LLM Integration, Image Understanding, Telegram Bot Support, and Desktop AI Control.

---

## 📌 Project Overview

This project is a full-stack AI-powered chatbot developed using FastAPI. It supports:

- 💬 Text-based AI chat  
- 🖼 Image-based AI explanation (Multimodal AI)  
- 📱 Telegram Bot integration  
- 🖥 Desktop AI control  
- 🌐 Cloud & Local LLM   
- 🔐 User authentication system  

The system can operate using either cloud-based AI or local AI models.

---

## 🚀 Features

- User Registration & Login  
- Secure Cookie-based Authentication  
- Real-time Chat Interface  
- AI Provider  (Cloud / Local)  
- Image Upload & AI Explanation  
- Telegram Bot Integration  
- Desktop AI Process Launch & Close  
- Public Deployment using ngrok  

---

## 🧠 AI Models Used

### 🌐 Cloud AI
- Provider: Groq
- Model: LLaMA 3.1 8B Instant

### 💻 Local AI
- Provider: Ollama
- Model: TinyLLaMA

### 🖼 Image Captioning
- Model: Salesforce BLIP Image Captioning
- Framework: PyTorch + Transformers

---

## 🏗 System Architecture

### Text Chat Flow

User → Web/Telegram → FastAPI → AI Provider → Response → User  

### Image Chat Flow

User uploads image → BLIP Model → Caption Generated →  
Caption sent to LLaMA → Detailed Explanation → User  

---

## 🛠 Technologies Used

- Python  
- FastAPI  
- Jinja2  
- HTML, CSS, JavaScript  
- PyTorch  
- Transformers  
- Pillow  
- Requests  
- Ngrok  

fastapi → Backend framework

uvicorn → ASGI server to run FastAPI

jinja2 → Template rendering

python-multipart → Required for form data & file uploads

requests → Calling Ollama API

pillow → Image processing (PIL)

torch → PyTorch (for BLIP model)

transformers → HuggingFace models (BLIP)

groq → Groq Cloud API client
---

## 📦 Installation

### 1️⃣ Clone the Repository

```bash
git clone <your-repo-url> https://github.com/KishoreKumarDC/Ai_socail_Assistant.git
cd <project-folder> ai_socail_chatbot

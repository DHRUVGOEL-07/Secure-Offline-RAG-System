# 🚀 Secure Offline RAG System

A **secure and fully offline Retrieval-Augmented Generation (RAG) system** built using FastAPI, Sentence Transformers, and local LLMs.

---

## 🔥 Features

* 📄 Upload PDF documents
* ✂️ Automatic text chunking
* 🔢 Embedding generation
* 💾 Local vector storage
* 🤖 Query using local LLM (offline)
* 🔐 Privacy-focused (no external API calls)

---

## 🏗️ Project Structure

```
secure-offline-rag/
│
├── backend/     
├── frontend/    
├── data/        
├── models/      # Local LLM stored here
├── uploads/     
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
pip install llama-cpp-python
pip install python-multipart
```

---

## 🤖 Model Setup (IMPORTANT)

⚠️ Models are NOT included in this repo due to size limits.

---

### 🔹 Embedding Model (Auto Download)

* Model: `sentence-transformers/all-MiniLM-L6-v2`
* Automatically downloaded on first run

---

### 🔹 LLM Model (Used in this Project)

This project uses:

👉 **Qwen2.5-3B-Instruct (GGUF format)**

Download from:

👉 https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/blob/main/qwen2.5-3b-instruct-q5_k_m.gguf

---

### 📥 Steps

1. Open the link above
2. Download file:

```
Qwen2.5-3B-Instruct-Q5_K_M.gguf
```

3. Place it in:

```
models/llm/
```

---

### 🧠 Configure in Code

Example:

```python
model_path = "models/llm/Qwen2.5-3B-Instruct-Q5_K_M.gguf"
```

---

## 💻 System Requirements

### ✅ Minimum (Works on your laptop)

* RAM: **8 GB**
* CPU: i5 / Ryzen 5 or above
* Storage: ~5 GB free
* OS: Windows / Linux

---

### 🚀 Recommended (Better performance)

* RAM: **16 GB**
* CPU: i7 / Ryzen 7
* GPU: Optional (not required)
* SSD storage

---

### ⚠️ Notes

* First run may be slow (model loading)
* GGUF quantized model (Q5_K_M) is optimized for CPU usage
* No internet required after setup

---

## ▶️ Run the Project

```bash
uvicorn backend.main:app --reload
```

---

## 🌐 Access API

Open:

```
http://127.0.0.1:8000/docs
```

---

## 🧪 How to Use

1. Upload PDF using `/upload`
2. Ask questions using `/query`
3. Get answers from your documents

---

## 🧠 Tech Stack

* FastAPI
* Sentence Transformers
* LLaMA (llama.cpp)
* Python

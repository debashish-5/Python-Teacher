<div align="center">

# PYTHON TEACHER

### Intelligent Python Question Answering System  
Retrieval-Augmented Generation (RAG) powered AI Tutor

---

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_App-000000?style=for-the-badge&logo=flask&logoColor=white)
![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-00ADEF?style=for-the-badge)
![Transformers](https://img.shields.io/badge/HuggingFace-Transformers-FF6F00?style=for-the-badge)
![RAG](https://img.shields.io/badge/Architecture-RAG-purple?style=for-the-badge)

</div>

---

## About The Project

Python Teacher is an AI-powered question-answering web application built using Flask and Retrieval-Augmented Generation (RAG).

It allows users to ask Python-related questions and receive context-aware answers generated using transformer models and FAISS-based semantic search.

The system retrieves relevant knowledge chunks from a pre-built FAISS index and then generates an accurate response using transformer-based language models.

---

## Core Features

- Context-aware Python question answering
- Retrieval-Augmented Generation architecture
- FAISS vector similarity search
- Sentence embedding-based semantic retrieval
- Flask-based web interface
- Pre-indexed Python learning content
- Local deployment ready

---

## Project Structure

```
Python-Teacher/
│
├── main.py
├── my_faiss_index.index
├── chunk_sentences.pkl
├── PyTeacher.ipynb
├── PyTeacher.html
├── static/
│   ├── css/
│   ├── js/
│   ├── assets/
│   └── images/
├── .ipynb_checkpoints/
└── .gitignore
```

---

## System Architecture

```
User Question
      │
      ▼
Flask Application
      │
      ▼
Embedding Model (Sentence Transformers)
      │
      ▼
FAISS Vector Search
      │
      ▼
Relevant Context Retrieval
      │
      ▼
Transformer Model
      │
      ▼
Generated Answer
      │
      ▼
Web Interface Response
```

---

## How It Works

1. User submits a Python-related question.
2. The system converts the question into vector embeddings.
3. FAISS searches for the most relevant content chunks.
4. Retrieved context is passed to a transformer model.
5. The model generates a contextual and focused answer.
6. The answer is returned via the Flask web interface.

---

## Installation

### Prerequisites

- Python 3.8+
- pip

### Step 1: Clone the Repository

```
git clone https://github.com/debashish-5/Python-Teacher.git
cd Python-Teacher
```

### Step 2: Install Dependencies

Create a virtual environment (recommended):

```
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
```

Install required packages:

```
pip install -r requirements.txt
```

If requirements.txt is not available, install manually:

```
pip install flask faiss-cpu sentence-transformers transformers torch
```

### Step 3: Run the Application

```
python main.py
```

Open in browser:

```
http://localhost:5000
```

---

## Example API Endpoint

```python
@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    user_input = data.get('query', '')
    response = answer(user_input)
    return jsonify({'response': response})
```

---

## Technologies Used

- Python
- Flask
- FAISS (Facebook AI Similarity Search)
- Sentence Transformers
- HuggingFace Transformers
- HTML / CSS / JavaScript

---

## Skills Demonstrated

- Retrieval-Augmented Generation (RAG)
- Vector Databases
- NLP & Embeddings
- Transformer-based Text Generation
- Backend Development with Flask
- AI Application Deployment

---

## Future Improvements

- Docker containerization
- Cloud deployment (AWS / GCP / Azure)
- Improved UI with modern frontend framework
- Authentication system
- Model optimization and caching
- Logging and monitoring
- Automated testing

---

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Submit a Pull Request

---

## License

This project is open-source. Add a LICENSE file to define usage terms.

---

## Author

Debashish  
GitHub: https://github.com/debashish-5

---

<div align="center">

Built with Python and modern AI architecture.

</div>

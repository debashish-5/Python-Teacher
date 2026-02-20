from flask import Flask, render_template, request, jsonify
import numpy as np
import faiss    
import pickle
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
from sentence_transformers import SentenceTransformer   

#flask app
app = Flask(__name__,template_folder='.',static_url_path='')


#lets loading the models
print("Loading embedding model...")
sentence_trans = SentenceTransformer("all-MiniLM-L6-v2")
print("Loading chatbot model...")
MODEL_PATH = "VillageChat/saved_models/chatbot"
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForCausalLM.from_pretrained(MODEL_PATH)


chatbot = pipeline(
    "text-generation",
    model = model,
    tokenizer = tokenizer
)

# Load FAISS Index + Data
index = faiss.read_index('my_faiss_index.index')
with open("chunk_sentences.pkl","rb") as f:
    sentences = pickle.load(f)
print("System Ready ✔️")

#Ai answer function
def answer(query):
    # 1. Encode and search
    qry_encode = sentence_trans.encode(query)
    qry_encode_2d = np.array([qry_encode]).astype('float32')
    D, I = index.search(qry_encode_2d, k=3)

    # 2. Build context
    context = " ".join([sentences[i] for i in I[0]])

    # 3. Simplified prompt (Better for keeping output clean)
    prompt = f"Context: {context}\nQuestion: {query}\nAnswer:"

    # 4. Generate (max_new_tokens=200 for a concise answer)
    result = chatbot(prompt, max_new_tokens=200, return_full_text=False)
    
    # 5. Extract text and clean up any accidental repetition
    output = result[0]['generated_text'].strip()
    
    # If the model repeats "Answer:" or "Question:", we split it again
    return output.split("Answer:")[-1].strip()

# # Final Execution
# input_query = input('Enter: ')  # You will see this
# print(answer(input_query))      # You will see ONLY the answer here


@app.route('/')
def home():
    return render_template('PyTeacher.html')
@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    
    # Check if 'query' exists in the incoming JSON
    if not data or 'query' not in data:
        return jsonify({'response': "Error: No query received"}), 400
    
    user_input = data['query']
    
    try:
        response = answer(user_input)
        # Ensure response isn't empty string
        if not response:
            response = "I'm sorry, I couldn't generate an answer."
    except Exception as e:
        response = f"System Error: {str(e)}"
        
    return jsonify({'response': response})


#run app
if __name__ == '__main__':
    app.run(debug=True)



from flask import Flask, request, jsonify, render_template
import joblib
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
import string

app = Flask(__name__)

# Load the trained model and vectorizer
model = joblib.load('model_final.pkl')
vectorizer = joblib.load('vectorizer.pkl')
ps = PorterStemmer()

def transform_text(text):
    text = text.lower()
    tokens = word_tokenize(text)

    filtered_tokens = [
        ps.stem(word) for word in tokens
        if word.isalnum() and word not in stopwords.words('english') and word not in string.punctuation
    ]
    
    return " ".join(filtered_tokens)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        review = data.get('review', '')

        transformed_review = transform_text(review)
        vectorized_review = vectorizer.transform([transformed_review]).toarray()
        prediction = model.predict(vectorized_review)

        result = "Fake Review" if prediction[0] == 0 else "Original Review"
        return jsonify({'prediction': result})

    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
   app.run(debug=True, host='0.0.0.0', port=5000)

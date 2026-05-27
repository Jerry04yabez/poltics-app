# backend/app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from nlp_engine import process_query

# 1. Initialize the Flask application
app = Flask(__name__)

# 2. Enable CORS (Cross-Origin Resource Sharing)
# This is CRUCIAL. Without this, your React app (running on port 3000) 
# will be blocked from talking to your Python server (running on port 5000) by the browser's security rules.
CORS(app)

# 3. Create the API Endpoint
@app.route('/api/chat', methods=['POST'])
def chat():
    # Get the JSON data sent by the React frontend
    data = request.get_json()
    
    # Extract the user's message
    user_message = data.get('message', '')
    
    # Safety check: if empty message is sent
    if not user_message.strip():
        return jsonify({"response": "I didn't hear anything. Could you repeat that?"}), 400

    try:
        # Pass the text to our custom NLP engine!
        bot_response = process_query(user_message)
        
        # Send the response back to React as JSONcd 
        return jsonify({"response": bot_response})
        
    except Exception as e:
        print(f"Server Error: {e}")
        return jsonify({"response": "My servers are a bit overwhelmed right now. Please try again."}), 500

# 4. Run the server
if __name__ == '__main__':
    print("🚀 Starting Election Chatbot API Server on http://localhost:5000...")
    app.run(host = '0.0.0.0',debug=True, port=5000)
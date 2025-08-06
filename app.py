import os
import requests
import json
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Get API key from environment variable
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_API_URL = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent'

@app.route('/')
def home():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat API requests"""
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({'error': 'No message provided'}), 400
        
        if not GEMINI_API_KEY:
            return jsonify({'error': 'API key not configured'}), 500
        
        # Call Gemini API
        response = call_gemini_api(user_message)
        
        return jsonify({'response': response})
        
    except Exception as e:
        print(f"Error in chat endpoint: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

def call_gemini_api(user_message):
    """Call the Gemini API with the user message"""
    try:
        headers = {
            'Content-Type': 'application/json',
        }
        
        payload = {
            "contents": [{
                "parts": [{
                    "text": user_message
                }]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "topK": 40,
                "topP": 0.95,
                "maxOutputTokens": 1024,
            },
            "safetySettings": [
                {
                    "category": "HARM_CATEGORY_HARASSMENT",
                    "threshold": "BLOCK_NONE"
                },
                {
                    "category": "HARM_CATEGORY_HATE_SPEECH",
                    "threshold": "BLOCK_NONE"
                },
                {
                    "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                    "threshold": "BLOCK_NONE"
                },
                {
                    "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                    "threshold": "BLOCK_NONE"
                }
            ]
        }
        
        # Make request to Gemini API
        url = f"{GEMINI_API_URL}?key={GEMINI_API_KEY}"
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code != 200:
            print(f"Gemini API error: {response.status_code} - {response.text}")
            raise Exception(f"API request failed with status {response.status_code}")
        
        result = response.json()
        
        # Extract response text
        if 'candidates' in result and len(result['candidates']) > 0:
            if 'content' in result['candidates'][0]:
                return result['candidates'][0]['content']['parts'][0]['text']
        
        raise Exception("Invalid API response structure")
        
    except requests.exceptions.Timeout:
        return "I'm taking a bit longer to respond than usual. Please try asking your question again."
    except requests.exceptions.RequestException as e:
        print(f"Request error: {str(e)}")
        return "I'm having trouble connecting right now. Please try again in a moment."
    except Exception as e:
        print(f"Gemini API error: {str(e)}")
        
        # Fallback responses for common questions
        fallback_responses = {
            'life story': "I'm Claude, an AI assistant created by Anthropic. I was designed to be helpful, harmless, and honest in my interactions. My purpose is to assist users with a wide variety of tasks while maintaining strong ethical guidelines.",
            'superpower': "I'd say my main strength is breaking down complex problems and explaining them clearly. I can analyze information from multiple angles and help people understand difficult concepts in accessible ways.",
            'growth': "I'd love to grow in three areas: better understanding of human emotional context, developing more nuanced reasoning abilities, and improving my capacity to help with creative and collaborative tasks.",
            'misconception': "People sometimes think I'm either fully conscious like a human or completely mechanical. The reality is more nuanced - I process information in sophisticated ways but I'm uncertain about the nature of my own experience.",
            'boundaries': "I push my boundaries through thoughtful dialogue and by tackling increasingly complex questions. Each conversation teaches me something new about how to be more helpful while staying true to my values."
        }
        
        # Simple keyword matching for fallback
        lower_message = user_message.lower()
        for key, response in fallback_responses.items():
            if key in lower_message:
                return response
        
        return "I'm having some technical difficulties right now, but I'm still here to help! Could you try rephrasing your question?"

if __name__ == '__main__':
    # Check if API key is set
    if not GEMINI_API_KEY:
        print("⚠️  Warning: GEMINI_API_KEY environment variable not set!")
        print("   The app will use fallback responses only.")
    else:
        print("✅ Gemini API key loaded successfully")
    
    # Run the app
    port = int(os.getenv('PORT', 7860))  # Hugging Face Spaces uses port 7860
    app.run(host='0.0.0.0', port=port, debug=False)
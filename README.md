# Claude Voice Bot 🤖🎤

An interactive voice-enabled AI assistant that simulates conversations with Claude, Anthropic's AI assistant. This application features speech recognition, text-to-speech, and a beautiful modern interface.

## Features

- 🎤 **Voice Recognition**: Speak your questions naturally
- 🔊 **Text-to-Speech**: Hear responses in a natural voice
- 💬 **Real-time Chat**: Interactive conversation interface
- 📱 **Responsive Design**: Works on desktop and mobile
- 🎨 **Modern UI**: Beautiful gradient design with smooth animations
- ⚡ **Fast Responses**: Powered by Google's Gemini AI

## Quick Start Questions

The app includes pre-built conversation starters:
- Life Story
- Superpower 
- Growth Areas
- Misconceptions
- Boundaries

## Technology Stack

- **Frontend**: HTML5, CSS3, JavaScript (Web Speech API)
- **Backend**: Flask (Python)
- **AI Model**: Google Gemini 1.5 Flash
- **Speech**: Browser's built-in speech recognition and synthesis

## Local Development

1. Clone this repository
2. Install dependencies: `pip install -r requirements.txt`
3. Set your Gemini API key: `export GEMINI_API_KEY=your_api_key_here`
4. Run: `python app.py`
5. Open `http://localhost:7860`

## Environment Variables

- `GEMINI_API_KEY`: Your Google Gemini API key (required)
- `PORT`: Server port (defaults to 7860)

## Browser Compatibility

- Chrome/Edge: Full support (recommended)
- Firefox: Partial support (no speech recognition)
- Safari: Partial support (limited speech features)

## Security

- API keys are stored securely as environment variables
- No client-side API key exposure
- CORS protection enabled
- Request timeout handling

## Deployment

This app is designed to run on Hugging Face Spaces. The Dockerfile and configuration are included for easy deployment.

---

*Note: This is a simulation of Claude using Google's Gemini model. It's designed to provide helpful, thoughtful responses in Claude's characteristic style.*
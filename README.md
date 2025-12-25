# Gemini API Chatbot

A simple command-line chatbot powered by Google's Gemini 2.5 Flash API. This interactive chat application maintains conversation history and allows natural back-and-forth dialogue with the AI.

## Features

- 💬 Interactive command-line chat interface
- 🧠 Maintains conversation history for context-aware responses
- 🔄 Continuous conversation until you choose to exit
- 🔑 Secure API key management using environment variables

## Prerequisites

- Python 3.7 or higher
- A Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

## Installation

1. **Clone the repository**

   ```bash
   git clone <your-repo-url>
   cd apenai-api
   ```

2. **Create a virtual environment** (recommended)

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Create a `.env` file in the project root:

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your Gemini API key:

   ```
   GEMINI_API_KEY=your_api_key_here
   ```

## Usage

Run the chatbot:

```bash
python app.py
```

Start chatting with Gemini! Type your messages and press Enter. The AI will respond with context from your conversation history.

To exit, type `exit` or `quit`.

### Example Session

```
Your prompt: Hello! What can you help me with?

Gemini: Hello! I'm a helpful assistant. I can help you with a wide variety of tasks...

Your prompt: Tell me a joke

Gemini: Why don't scientists trust atoms? Because they make up everything!

Your prompt: exit
```

## Project Structure

```
apenai-api/
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (not tracked)
├── .env.example       # Environment template
├── .gitignore         # Git ignore rules
├── LICENSE            # MIT License
└── README.md          # This file
```

## How It Works

The application uses the Gemini API's `generateContent` endpoint with conversation history tracking. Each exchange is stored in memory, allowing the AI to maintain context throughout the conversation.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## Acknowledgments

- Powered by [Google Gemini API](https://ai.google.dev/)
- Built with Python and the `requests` library

# AI Software Development Team

## Project Overview

This project is a simple AI chatbot developed using Python and the Ollama framework. The chatbot runs a locally hosted Large Language Model (LLM) without requiring an internet connection for inference. It accepts user input, maintains conversation history during the session, and generates intelligent responses.

## Features

- Interactive AI chatbot
- Runs completely offline using Ollama
- Uses the Llama 3.2 (3B) model
- Maintains conversation context
- Simple Python implementation
- Easy to customize and extend

## Technologies Used

- Python 3.12
- Ollama
- Llama 3.2 (3B)
- Visual Studio Code

## Project Structure

```
AI_software_development_team/
│
├── main.py
├── README.md
└── .venv/
```

## Installation

1. Install Python 3.12
2. Install Ollama
3. Download the Llama 3.2 (3B) model

```
ollama pull llama3.2:3b
```

4. Install the Python package

```
pip install ollama
```

## Run the Project

```
python main.py
```

## Example

```
You: My name is Adhi

AI: Hello Adhi! Nice to meet you.

You: What is my name?

AI: Your name is Adhi.
```

## Future Improvements

- Long-term memory
- GUI using Tkinter or PyQt
- Voice input and speech output
- PDF and document reading
- Web search integration
- Multiple AI model support

## Author

**Aditya Sesetty**

Electronics and Communication Engineering (ECE)

## License

This project is created for educational purposes.

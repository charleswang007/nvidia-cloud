# NVIDIA Cloud API Chat Interface

A Python-based chat interface that integrates with NVIDIA's cloud API to interact with the Llama 4 Maverick model. This project provides a simple command-line interface for asking questions and receiving AI-generated responses.

## Features

- 🤖 **AI Chat Interface**: Interactive command-line chat with NVIDIA's Llama 4 Maverick model
- 🔐 **Secure API Key Management**: Uses environment variables to keep API keys secure
- 💬 **Clean Response Output**: Extracts and displays only the AI's response without metadata
- ⚙️ **Configurable Parameters**: Customizable temperature, max tokens, and other AI parameters
- 🛡️ **Error Handling**: Robust error handling for API responses

## Screenshot

![NVIDIA Cloud Interface](screenshots/nvcloud.png)

## Prerequisites

- Python 3.7+
- NVIDIA API key from [NVIDIA NGC](https://catalog.ngc.nvidia.com/)
- `requests` library
- `python-dotenv` library

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/charleswang007/nvidia-cloud.git
   cd nvidia-cloud
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   # source .venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install requests python-dotenv
   ```

4. **Set up environment variables**:
   - Copy `.env.example` to `.env`
   - Add your NVIDIA API key to the `.env` file:
     ```
     NVIDIA_API_KEY=your_nvidia_api_key_here
     ```

## Usage

Run the chat interface:

```bash
python llama.py
```

The program will prompt you to enter a question, then send it to the NVIDIA API and display the AI's response.

### Example Interaction

```
Enter your question: What is machine learning?
AI: Machine learning is a subset of artificial intelligence that enables computers to learn and improve from experience without being explicitly programmed...
```

## Configuration

The script uses the following default parameters that can be modified in `llama.py`:

- **Model**: `meta/llama-4-maverick-17b-128e-instruct`
- **Max Tokens**: 512
- **Temperature**: 1.00 (controls randomness)
- **Top P**: 1.00 (nucleus sampling)
- **Frequency Penalty**: 0.00
- **Presence Penalty**: 0.00

## Project Structure

```
nvidia-cloud/
├── llama.py           # Main chat interface script
├── .env               # Environment variables (not in repo)
├── .env.example       # Environment variables template
├── .gitignore         # Git ignore file
├── README.md          # Project documentation
└── screenshots/       # Project screenshots
    └── nvcloud.png    # Interface screenshot
```

## Security

- API keys are stored in `.env` file and excluded from version control
- The `.gitignore` file prevents accidental exposure of sensitive information
- Use `.env.example` as a template for required environment variables

## API Reference

This project uses the [NVIDIA NGC API](https://docs.api.nvidia.com/) for accessing the Llama 4 Maverick model. The API provides:

- Chat completions endpoint
- Streaming and non-streaming responses
- Customizable model parameters
- JSON response format

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/charleswang007/nvidia-cloud/issues) page
2. Create a new issue if your problem isn't already reported
3. Provide detailed information about your environment and the issue

---

**Note**: This project requires a valid NVIDIA API key. Visit [NVIDIA NGC](https://catalog.ngc.nvidia.com/) to obtain your API key.
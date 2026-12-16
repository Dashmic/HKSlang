# HKSlang

An AI-powered Cantonese slang and everyday expression learning tool  
Designed for mainland Chinese students studying in Hong Kong to quickly understand and use local Cantonese.

---

## Features

- **Text Lookup**: Search for Cantonese words or sentences and view definitions, Jyutping, and bilingual examples.
- **Keyword Extraction for Long Sentences**: When a longer sentence is entered, the system automatically extracts key Cantonese terms and explains them.
- **Image Recognition**: Upload photos of menus, signs, or chat screenshots to recognize text and look up expressions.
- **Voice Input (Optional)**: Record Cantonese speech and convert it to text for search (powered by SenseVoiceSmall, which has strong support for Cantonese).
- **Personal Notebook**: Save words of interest, with options to pin and star them.
- **Scenario Practice**: Generate realistic Hong Kong daily-life dialogues based on saved vocabulary using AI.
- **Learning Modules**: Introduction to Cantonese, initials, finals, and tones (with visual tone charts).
- **Word of the Day**: A daily recommended common Cantonese expression.
- **Bilingual Interface**: Switch between Simplified and Traditional Chinese.

---

## Requirements

- Python 3.10 or higher (3.11 / 3.12 recommended)
- Internet connection (required for AI definitions and first-time voice model download)
- Works on Windows, macOS, and Linux

---

## Local Setup (First-Time Use)

### 1. Download and Extract

Unzip the project to any folder, for example:

```
D:\HKSlang\HKSlang_Team_Latest
```

Make sure you can see `app.py` and `requirements.txt` in the folder.

### 2. Open a Terminal in the Project Folder

Open the folder in VS Code and open a terminal (`Ctrl + \``), or open PowerShell / Terminal directly in that directory.

### 3. Create and Activate a Virtual Environment (Recommended)

**Windows:**

```powershell
py -m venv .venv
.\.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

After activation, you should see `(.venv)` at the beginning of the command line.

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

If the download is slow, you can use a mirror:

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 5. Run the Application

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

---

## Optional: Enable Voice Recognition

To use voice input, install the additional packages:

```bash
pip install funasr modelscope torch
```

Or with a mirror:

```bash
pip install funasr modelscope torch -i https://pypi.tuna.tsinghua.edu.cn/simple
```

Then restart the app with `streamlit run app.py`.

**Notes:**

- The first time you use voice recognition, the SenseVoiceSmall model (approximately 200–300 MB) will be downloaded automatically. This may take a few minutes.
- After the model is loaded, subsequent recognitions will be much faster.
- The system will automatically use CPU if no dedicated GPU is available.

---

## How to Use

1. **Text Input**: Select “Text”, enter a Cantonese word or sentence, and press Enter.
2. **Long Sentences**: For longer inputs, the app first shows extracted keyword cards, followed by full definitions.
3. **Image Recognition**: Select “Image recognition” and upload a clear image (JPG / PNG / WebP).
4. **Voice Input**: Select “Voice (Cantonese)”, record your speech, and optionally edit the recognized text before searching.
5. **Save to Notebook**: Click “Save to notebook” on any search result.
6. **Scenario Practice**: Go to “My notebook” and click “Generate practice dialogue”.
7. **Learning Modules**: Use the sidebar to access modules on initials, finals, and tones.

---

## Project Structure

```
HKSlang_Team_Latest/
├── app.py                  # Main application
├── voice_input.py          # Voice recognition module
├── image_input.py          # Image recognition module
├── bilingual.py            # Bilingual text resources
├── USTAI.py                # AI API wrapper
├── clean_dictionary.csv    # Cantonese dictionary
├── notebook.json           # User notebook (auto-generated)
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

---

## Deployment

### Local / Server

Simply run `streamlit run app.py`. For background execution, you can use `nohup` or a system service.

### Streamlit Community Cloud

1. Push the project to a public GitHub repository.
2. Connect the repository at [share.streamlit.io](https://share.streamlit.io) and select `app.py`.
3. Add any required API keys (e.g., `HKUST_API_KEY`) in the Secrets settings.

### Docker (Optional)

You can create a `Dockerfile` based on `python:3.11-slim`. After installing dependencies, use:

```dockerfile
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

---

## Frequently Asked Questions

**Q: I get “module not found” errors for streamlit or pandas.**  
A: Make sure the virtual environment is activated (you should see `(.venv)`), then re-run `pip install -r requirements.txt`.

**Q: Voice recognition is slow or keeps spinning.**  
A: The first run downloads and loads the model. Please wait. Subsequent uses will be faster. Ensure `funasr`, `modelscope`, and `torch` are installed.

**Q: AI definitions are not generating.**  
A: Check your internet connection and verify the API configuration in `USTAI.py`.

**Q: How do I switch between Simplified and Traditional Chinese?**  
A: Use the language toggle in the sidebar.

---

## Acknowledgments

Built with Streamlit. Dictionary data is based on the local `clean_dictionary.csv`. Voice recognition uses SenseVoiceSmall from FunAudioLLM.

# AI Website Summarizer

Enter a website URL to scrape its page content and generate a plain-text summary with the OpenRouter API.

## Run locally

### Requirements

- Python 3.10 or later
- An [OpenRouter API key](https://openrouter.ai/keys)
- I have Used Mistral over here, You can opt to any Free AI

### Setup

Run these commands from the repository root:

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install the Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in the **repository root** (the same directory as `requirements.txt`) by copying `.env.example`:

```bash
# macOS / Linux
cp .env.example .env

# Windows PowerShell
Copy-Item .env.example .env
```

Open `.env` and replace the placeholder with your key:

```dotenv
OPENROUTER_API_KEY=your_openrouter_api_key
```

Do not commit `.env` or share your API key. `.env` is ignored by Git; `.env.example` is safe to commit.

### Start the app

From the repository root, with the virtual environment activated and `.env` configured, start the Flask server:

```bash
python api/index.py
```

Open <http://127.0.0.1:5000> in your browser. The Flask app serves both the frontend (`templates/index.html`) and its backend (`POST /process`), so no separate frontend server or second terminal is needed. Enter a URL in the page and select **Summarize**.

## Deployment

The app is deployed on Vercel:

- Live app: <https://ai-website-scrapper.vercel.app>
- Public source repository: <https://github.com/SumithThota/AI-Website-Scrapper>

To deploy your own copy on Vercel, import the GitHub repository as a Vercel project and add `OPENROUTER_API_KEY` under **Project Settings → Environment Variables**. Set it for the environments you use, then redeploy. Do not put the API key in frontend code or commit it to the repository.
## Author: Sumith Thota

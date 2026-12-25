
# Flag Quiz — API Practice Project

A basic project for practicing API integration using the REST Countries `v5` endpoint (`https://api.restcountries.com/countries/v5`).

There are **2 versions** of the game:
- **Terminal / CLI version** (`game.py`): fetches country data, builds 4-option flag questions, and runs directly in the terminal.
- **Streamlit web app** (`app.py`): 

## Setup

1. Get an API key from [REST Countries](https://restcountries.com/).
2. Install dependencies:

```bash
pip install -r requirements.txt

```

## Run the Terminal Version (`game.py`)

Set `API_KEY` in your environment and run `game.py`:

### Bash / Zsh (Linux, macOS, Git Bash)

```bash
export API_KEY="your_api_key_here"
python game.py

```

### Windows CMD

```cmd
set API_KEY=your_api_key_here
python game.py

```

### Windows PowerShell

```powershell
$env:API_KEY="your_api_key_here"
python game.py

```

## Streamlit Version

The Streamlit app (`app.py`) is deployed separately and also linked/hosted in this repo. If you run it locally, set `API_KEY` the same way and run `streamlit run app.py`.


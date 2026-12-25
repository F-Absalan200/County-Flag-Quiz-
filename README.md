
# Flag Quiz — API Practice Project

A basic project for practicing API integration using the REST Countries `v5` endpoint (`https://api.restcountries.com/countries/v5`).

There are **2 versions** of the game:
- **Terminal / CLI version** (`game.py`): fetches country data, builds 4-option flag questions, and runs directly in the terminal.
- **Streamlit web app** (`app.py`): 

## Live Demo

Play the Streamlit version directly in your browser:
- [Flag Quiz on Streamlit](https://countryflagsquiz.streamlit.app/)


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

- **Live demo:** [https://countryflagsquiz.streamlit.app/](https://countryflagsquiz.streamlit.app/)
- **Run locally:** Set `API_KEY` as described above and run `streamlit run app.py`.


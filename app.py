import random
import requests
import os
import streamlit as st

URL = "https://api.restcountries.com/countries/v5"
DEFAULT_QUERIES = [
    "canada", "iran", "germany", "japan", "brazil", "china", "russia",
    "france", "spain", "egypt", "italy", "india"]

def get_api_key():
    key = os.environ.get("API_KEY") or st.secrets.get("API_KEY", "")
    if not key:
        st.error("API_KEY is not set")
        st.stop()
    return key

@st.cache_data(show_spinner="Loading countries...")
def fetch_countries(queries: tuple[str, ...], strict_match: bool) -> list[dict]:
    headers = {"Authorization": f"Bearer {get_api_key()}"}
    allowed = {q.strip().lower() for q in queries if q.strip()}
    countries: dict[str, dict] = {}

    for q in queries:
        data = None
        for attempt in range(2):
            try:
                res = requests.get(URL, params={"q": q}, headers=headers, timeout=(5, 30))
                res.raise_for_status()
                data = res.json()
                break
            except requests.Timeout:
                if attempt == 1:
                    st.toast(f"Request timed out for query '{q}'. Skipping.", icon="⚠️")

        if not data:
            continue


        for obj in data.get("data", {}).get("objects", []):
            name = obj.get("names", {}).get("common")
            flag_url = obj.get("flag", {}).get("url_png")
            if not name or not flag_url:
                continue
            if strict_match and name.lower() not in allowed:
                continue
            countries[name] = {"name": name, "flag": flag_url}

    return list(countries.values())
def build_question(pool: list[dict]) -> tuple[dict, list[str]]:
    answer = random.choice(pool)
    distractors = random.sample(
        [c["name"] for c in pool if c["name"] != answer["name"]],
        k=3,
    )
    options = distractors + [answer["name"]]
    random.shuffle(options)
    return answer, options


def init_state(pool: list[dict], rounds: int) -> None:
    if "round_idx" not in st.session_state:
        st.session_state.round_idx = 1
        st.session_state.score = 0
        st.session_state.answered = False
        st.session_state.feedback = None
        st.session_state.rounds = rounds
        st.session_state.question, st.session_state.options = build_question(pool)
        
def main() ->None:
    st.set_page_config(page_title="Flag Quiz", page_icon="🏳️", layout="centered")
    st.title("Flag Quiz Game")
    
    with st.sidebar:
        rounds = st.number_input("Number of rounds", min_value=1, max_value=20, value=5)
        strict_match = st.checkbox("Strict match (only show selected countries)", value=False)
        raw_queries = st.text_area(
            "Enter country names (comma-separated)",
            value=", ".join(DEFAULT_QUERIES),
            height=110,
        )
        if st.button("Reset Game"):
            for key in ["round_idx", "score", "answered", "feedback", "rounds", "question", "options"]:
                st.session_state.pop(key, None)
            st.cache_data.clear()
            st.rerun()
    queries = tuple(q.strip() for q in raw_queries.split(",") if q.strip())
    
    try:
        pool = fetch_countries(queries, strict_match)
    except requests.RequestException as e:
        st.error(f"Error fetching countries: {e}")
        st.stop()
        
    if len(pool) < 4:
        st.warning("Not enough countries fetched to play the game. Please select more countries or uncheck 'Strict match'.")
        st.stop()
        
    init_state(pool, rounds)
    
    if st.session_state.round_idx > st.session_state.rounds:
        st.success(f"Game Over! Your final score: {st.session_state.score}/{st.session_state.rounds}")
        if st.session_state.score == st.session_state.rounds:
            st.balloons()
        if st.button("Play Again"):
            for key in ["round_idx", "score", "answered", "feedback", "rounds", "question", "options"]:
                st.session_state.pop(key, None)
            st.cache_data.clear()
            st.rerun()
        return
    
    question = st.session_state.question
    st.caption(f"Round {st.session_state.round_idx} of {st.session_state.rounds}  |  Score: {st.session_state.score}")
    st.image(question["flag"], width=320)
    
    cols = st.columns(2)
    for idx, option in enumerate(st.session_state.options):
        col = cols[idx % 2]
        if col.button(option, disabled=st.session_state.answered, use_container_width=True, key=f"opt_{st.session_state.round_idx}_{option}"):
            st.session_state.answered = True
            if option == question["name"]:
                st.session_state.score += 1
                st.session_state.feedback = ("success", "That's correct!")
            else:
                st.session_state.feedback = ("error", f"Wrong answer! The correct answer is: {question['name']}")
            st.rerun()
    
    if st.session_state.feedback:
        level, msg = st.session_state.feedback
        getattr(st, level)(msg)

        if st.button("Next Round", type="primary"):
            st.session_state.round_idx += 1
            st.session_state.answered = False
            st.session_state.feedback = None
            st.session_state.question, st.session_state.options = build_question(pool)
            st.rerun()
            
            
if __name__ == "__main__":
    main()
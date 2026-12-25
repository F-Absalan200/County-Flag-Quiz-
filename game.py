import os
import random
import requests

URL = "https://api.restcountries.com/countries/v5"


def fetch_countries(queries):
    api_key = os.environ.get("API_KEY")
    if not api_key:
        raise RuntimeError("Set the API_KEY environment variable before running the script.")

    headers = {"Authorization": f"Bearer {api_key}"}
    countries = {}

    for q in queries:
        res = requests.get(URL, params={"q": q}, headers=headers, timeout=10)
        res.raise_for_status()
        objects = res.json().get("data", {}).get("objects", [])

        for obj in objects:
            name = obj.get("names", {}).get("common")
            flag_url = obj.get("flag", {}).get("url_png")
            if name and flag_url:
                countries[name] = {
                    "name": name,
                    "flag": flag_url,
                }

    return list(countries.values())


def main():
    queries = ["canada", "iran", "germany", "japan", "brazil", "france", "spain", "egypt", "italy", "india", "mexico", "china", "russia", "australia", "turkey"]
    pool = fetch_countries(queries)
    if len(pool) < 4:
        print("Not enough countries fetched to play the game.")
        return

    score = 0
    rounds = 5

    for r in range(1, rounds + 1):
        answer = random.choice(pool)
        options = random.sample([c for c in pool if c["name"] != answer["name"]], k=3) + [answer]
        random.shuffle(options)

        print(f"\nRound {r} | Flag: {answer['flag']}")
        for i, opt in enumerate(options, start=1):
            print(f"  {i}. {opt['name']}")

        try:
            choice = int(input("Option (1-4): "))
            if 1 <= choice <= 4 and options[choice - 1]["name"] == answer["name"]:
                score += 1
                print("Correct!")
            else:
                print(f"Wrong! Answer: {answer['name']}")
        except ValueError:
            print(f"Invalid input! Answer: {answer['name']}")

    print(f"\nFinal score: {score}/{rounds}")


if __name__ == "__main__":
    main()
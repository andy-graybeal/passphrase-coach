import csv
import getpass
import hashlib
import secrets
import urllib.request
from pathlib import Path
import time

from zxcvbn import zxcvbn
from difflib import get_close_matches



# Find data files beside app.py, even if the program starts elsewhere.
PROJECT_DIR = Path(__file__).parent
FAQ_FILE = PROJECT_DIR / "FAQ.csv"
WORD_FILE = PROJECT_DIR / "eff_large_wordlist.txt"


def is_long_enough(passphrase):
    """Return True when the passphrase has at least 15 characters."""
    return len(passphrase) >= 15


def check_hibp(passphrase):
    """Return True for an HIBP match, False for no match, or None on failure."""
    password_hash = hashlib.sha1(passphrase.encode("utf-8")).hexdigest().upper()
    prefix = password_hash[:5]
    suffix = password_hash[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Passphrase-Coach/1.0",
            "Add-Padding": "true",
        },
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            lines = response.read().decode("utf-8").splitlines()

        for line in lines:
            returned_suffix, count = line.split(":", 1)
            if returned_suffix.upper() == suffix:
                return int(count) > 0

        return False

    except (OSError, ValueError, UnicodeError):
        return None


def show_zxcvbn_feedback(passphrase):
    """Show zxcvbn's estimate and advice without printing the passphrase."""
    result = zxcvbn(passphrase)
    feedback = result["feedback"]

    print("\nzxcvbn estimate")
    print("---------------")
    print(f"Score: {result['score']} out of 4")
    print(f"Estimated guesses: {result['guesses']:,.0f}")

    if feedback["warning"]:
        print(f"Warning: {feedback['warning']}")

    for suggestion in feedback["suggestions"]:
        print(f"Suggestion: {suggestion}")

    if not feedback["warning"] and not feedback["suggestions"]:
        print("No specific concerns to mention.")

def check_passphrase(passphrase):
    """Show length and HIBP results, then any zxcvbn advice."""
    print("\n" + "━" * 40)
    print("Passphrase check results")
    print("" + "-" * 24)

    long_enough = is_long_enough(passphrase)
    hibp_match = check_hibp(passphrase)

    print("\nLength — Is it at least 15 characters?")
    if long_enough:
        print("PASS — at least 15 characters")
    else:
        print("FAIL — fewer than 15 characters")

    print("\nHIBP — Was it found in the breached-password list?")
    if hibp_match is None:
        print("INCOMPLETE — the breach check failed.")
        print(
            "HIBP may be unavailable, or Passphrase Coach may need updating. "
            "Please try again later."
        )
        return

    if hibp_match:
        print("FAIL — exact match found.")
    else:
        print("PASS — no exact match found.")

        if not long_enough:
            print("Choose a longer passphrase. Menu option 3 can generate one for you.")

    show_zxcvbn_feedback(passphrase)

    if hibp_match is None:
        print("\nNext step: The breach check could not be completed. Please try again later.")
    elif hibp_match:
        print("\nNext step: Choose a different passphrase.")
    elif not long_enough:
        print("\nNext step: Choose a longer passphrase of at least 15 characters.")

    print("━" * 40)

def check_entered_passphrase():
    """Privately read a passphrase and check it."""
    passphrase = getpass.getpass("Enter a passphrase to check: ")
    check_passphrase(passphrase)


def load_data(filename):
    """Load FAQ questions and answers from a CSV file."""
    with open(filename, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != ["question", "keywords", "answer"]:
            raise ValueError("FAQ.csv needs question,keywords,answer columns.")

        entries = list(reader)

    if not entries:
        raise ValueError("FAQ.csv has no questions.")

    for entry in entries:
        if not all(entry.values()):
            raise ValueError("FAQ.csv has an incomplete row.")

    return entries


def show_faq_questions(faq):
    """Display the FAQ questions as a numbered list."""
    for number, entry in enumerate(faq, start=1):
        print(f"{number}. {entry['question']}")


def answer_question(text, faq):
    """Find an FAQ answer using its question or listed keywords."""
    question = text.lower().strip()

    for entry in faq:
        if question == entry["question"].lower():
            return entry["answer"]

        keywords = entry["keywords"].lower().split("|")
        for keyword in keywords:
            if keyword.strip() in question:
                return entry["answer"]

    return None


def choose_faq_answer(faq):
    """Let the user select an answer from the numbered FAQ."""
    show_faq_questions(faq)
    selection = input("Choose a number, or press Enter to return: ").strip()

    if not selection:
        return

    try:
        number = int(selection)
        if 1 <= number <= len(faq):
            print("\n" + faq[number - 1]["question"])
            print(faq[number - 1]["answer"])
        else:
            print("That number is not on the list.")
    except ValueError:
        print("Please enter a number from the list.")


def questions_and_faq():
    """Offer browsing or a plain-language question."""
    try:
        faq = load_data(FAQ_FILE)
    except (OSError, ValueError, csv.Error) as error:
        print(f"Could not load the FAQ: {error}")
        return

    print("\n1. Browse the FAQ")
    print("2. Ask a question")
    selection = input("Choose 1 or 2: ").strip()

    if selection == "1":
        choose_faq_answer(faq)
    elif selection == "2":
        question = input("Type your question: ")
        answer = answer_question(question, faq)

        if answer is not None:
            print(answer)
        else:
            print("I could not match that question. Try asking: What is MFA?")
            print("Or choose a question from this list:")
            choose_faq_answer(faq)
    else:
        print("Please choose 1 or 2.")


def load_eff_words(filename):
    """Load EFF's five-dice codes and words from a text file."""
    words = {}

    with open(filename, encoding="utf-8") as file:
        for line in file:
            code, word = line.split()
            words[code] = word

    if len(words) != 7776:
        raise ValueError("The EFF word list should contain 7,776 entries.")

    return words


def roll_five_dice():
    """Return a five-digit code using five virtual dice."""
    code = ""

    for _ in range(5):
        roll = secrets.randbelow(6) + 1
        code += str(roll)

    return code


def generate_passphrase():
    """Generate six EFF words and offer to check the result."""
    try:
        words = load_eff_words(WORD_FILE)
    except (OSError, ValueError) as error:
        print(f"Could not load the EFF word list: {error}")
        return

    chosen_words = []

    for _ in range(6):
        code = roll_five_dice()
        chosen_words.append(words[code])

    passphrase = " ".join(chosen_words)
    print("\nGenerated passphrase idea:", passphrase)

    answer = input("Check this generated passphrase? (y/n): ").strip().lower()
    if answer == "y":
        check_passphrase(passphrase)


def main():
    """Show a forgiving menu until the user chooses Quit."""
    menu_words = {
        "1": "1", "one": "1", "check": "1", "passphrase": "1",
        "2": "2", "two": "2", "questions": "2", "question": "2", "faq": "2",
        "3": "3", "three": "3", "generate": "3", "generator": "3", "dice": "3",
        "4": "4", "four": "4", "quit": "4", "exit": "4", "q": "4",
    }

    names = {
        "1": "Check a passphrase",
        "2": "Questions and FAQ",
        "3": "Generate a passphrase",
        "4": "Quit",
    }

    while True:
        print("\nPassphrase Coach")
        for number, name in names.items():
            print(f"{number}. {name}")

        typed = input("Choose an option: ").strip().lower()
        if typed == bytes.fromhex("64616e61").decode():
            message = bytes.fromhex(
                "5468657265206973206e6f2044616e612c206f6e6c79205a75756c21"
            ).decode()

            time.sleep(3)
            print()
            for character in message:
                print(character, end="", flush=True)
                time.sleep(0.08)
            print()
            continue
        choice = menu_words.get(typed)

        if choice is None and typed:
            matches = get_close_matches(typed, menu_words.keys(), n=1, cutoff=0.75)

            if matches:
                suggested_choice = menu_words[matches[0]]
                confirmation = input(
                    f"Did you mean {suggested_choice}. "
                    f"{names[suggested_choice]}? (y/n): "
                ).strip().lower()

                if confirmation in ("y", "yes"):
                    choice = suggested_choice

        if choice == "1":
            check_entered_passphrase()
        elif choice == "2":
            questions_and_faq()
        elif choice == "3":
            generate_passphrase()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")
if __name__ == "__main__":
    main()
# Passphrase Coach

## The client and the problem
This is to help people who use passwords/passphrases.
The problem is that passwords are too easy to guess with computers.

## Why it matters 
Passwords are too easy for a computer to crack.  This may result in people losing money, data, etc.

AARP reports that “Older adults suffered the greatest financial impact from fraud last year,” citing the FBI’s 2025 Internet Crime Report. That makes cyber safety education especially relevant to the Nelsonville Senior Center. Passphrase Coach focuses on one part of that education, but anyone who uses passwords can benefit from it. [Source: AARP](https://www.aarp.org/money/scams-fraud/fbi-ftc-report-2025-losses/) [www.aarp.org](https://www.aarp.org/money/scams-fraud/fbi-ftc-report-2025-losses/?trk=article-ssr-frontend-pulse_little-text-block\)

NIST says, “NIST guidance recommends that a password should be at least 15 characters long.” Passphrase Coach uses that minimum for its length check. [Source: NIST](https://www.nist.gov/cybersecurity-and-privacy/how-do-i-create-good-password) [www.nist.gov](https://www.nist.gov/cybersecurity-and-privacy/how-do-i-create-good-password)

EFF says, “For disk encryption and your password manager, we recommend selecting a minimum of six words.” Passphrase Coach’s generator follows that six-word approach, choosing words randomly from EFF’s word list. [Source: EFF](https://ssd.eff.org/module/creating-strong-passwords) [ssd.eff.org](https://ssd.eff.org/module/creating-strong-passwords)



## What this tool does

Passphrase Coach helps people choose passphrases without requiring uppercase letters, numbers, or symbols. Its menu lets you:

- Check whether a passphrase is at least 15 characters long.
- Check whether the entire passphrase has an exact match in the Have I Been Pwned (HIBP) breached-password database.
- See zxcvbn’s estimate and advice about recognizable, easy-to-guess patterns. This advice does not create another pass/fail rule.
- Browse the FAQ or ask a plain-language question.
- Generate a six-word passphrase using virtual dice rolls and EFF’s word list.

A result with no HIBP match does not prove that a passphrase has never been exposed.

## About the data

- Questions and answers are loaded from `FAQ.csv`, which can be edited without changing the Python code.
- The generator loads its words from EFF’s dice-based word list.
- For the HIBP lookup, Passphrase Coach hashes the entered passphrase locally. It sends only the first five characters of the hash, then checks the returned hash suffixes locally for an exact match.
- Passphrase Coach does not save the passphrases people enter.

## How to run

1. Install Python if it is not already installed.
2. In a terminal, open the project folder.
3. Install the package listed in `requirements.txt`:

       python -m pip install -r requirements.txt

4. Keep `app.py`, `FAQ.csv`, `eff_large_wordlist.txt`, and `requirements.txt` together in the project folder.
5. Start the program:

       python app.py

## What it looks like when you run it

```bash
Passphrase Coach
1. Check a passphrase
2. Questions and FAQ
3. Generate a passphrase
4. Quit
Choose an option: 1
Enter a passphrase to check:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Passphrase check results
------------------------

Length — Is it at least 15 characters?
PASS — at least 15 characters

HIBP — Was it found in the breached-password list?
PASS — no exact match found.

zxcvbn estimate
---------------
Score: 2 out of 4
Estimated guesses: 34,199,614
Warning: This is similar to a commonly used password.
Suggestion: Add another word or two. Uncommon words are better.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Passphrase Coach
1. Check a passphrase
2. Questions and FAQ
3. Generate a passphrase
4. Quit
Choose an option:
```

### Milestone 3 test results


| What I tried | Expected result | Actual result | Pass or fail |
|---|---|---|---|
| Asked about multifactor authentication with `abotu` in the question | Find the MFA answer despite the unrelated typo | Displayed the MFA answer | Passed |
| Asked `what are passkeys?` | Match the plural keyword | Displayed the passkey answer | Passed |
| Asked an unrelated question | Give an example question and offer FAQ choices | Suggested “What is MFA?” and showed FAQ choices | Passed |
| Generated a passphrase and answered `n` | Show six words and return to the menu | Showed six words and returned to the menu | Passed |
| Generated a passphrase and answered `y` | Check the generated phrase | Displayed Length, HIBP, and zxcvbn results | Passed |
| Entered `banana` at the main menu | Give a friendly error and show the menu again | Printed the menu-choice message and showed the menu again | Passed |
| Checked a 14-character test phrase | Report that it is shorter than 15 characters | Length: FAIL | Passed |
| Checked a 15-character test phrase | Accept the exact length boundary | Length: PASS | Passed |
| Checked a known breached test phrase | Report an exact HIBP match | HIBP: FAIL — exact match found | Passed |
| Browsed the FAQ and selected question 6 | Show the selected question above its answer | Showed question 6 above its answer | Passed |
| Typed `thirteen` as an FAQ number | Request a number without crashing | Printed “Please enter a number from the list” and returned to the menu | Passed |
| Temporarily made `FAQ.csv` unavailable and chose option 2 | Explain the missing file and return to the menu | Printed “Could not load the FAQ” and returned to the menu | Passed |



## Milestones 1–2 historical test results
| What you typed | Expected result | Actual result | Pass or fail |
|---|---|---|---|
| Menu `1`; password `CorrectHorseBatteryStaple` | Passes all three password checks. | Passes all three checks | Passed |
| Menu `1`; password `shortpassword` | Reports fewer than 15 characters. | Fewer than 15 | Passes |
| Menu `1`; password `123456` | Reports fewer than 15 characters and a match in the common-password list. | Reports fewer than 15 characters and a match in the common-password list.| Passed |
| Menu `1`; password `abcdefghijklmaaa` | Reports three identical characters in a row. | eports three identical characters in a row. | Passed |
| Menu `1`; password `aaa` | Reports fewer than 15 characters and three identical characters in a row. | Reports fewer than 15 characters and three identical characters in a row. | Passes |
| Menu `1`; password `PASSWORD` | Reports fewer than 15 characters. |Reports fewer than 15 characters.  | Passed |
| Menu `1`; password `  CorrectHorseBatteryStaple  ` | Passes all three checks. | Passes all three checks. | Passed |
| Menu `1`; password `ThisOneIsNotInTheList` | Passes all three checks; no match in the common-password list. | Passes all three checks; no match in the common-password list| Passed1|
| Menu `1`; blank password (press Enter) | Reports fewer than 15 characters. | Reports fewer than 15 characters. | Passed |
| Menu `4` | Prints “Goodbye!” and exits. | It does print Goodbye! and quits | Passed |


### Fresh-download check

On a Linux VM, I downloaded a fresh ZIP of the `final-release` branch, installed `zxcvbn` from `requirements.txt`, and completed all three client tasks: checking a passphrase, asking an FAQ question, and generating a passphrase. The HIBP lookup completed. The VM needed its Python venv package installed, so I added that troubleshooting step to the User Guide.




## How the program is organized

<details>
<summary>Function map</summary>

```text
main()
├── check_entered_passphrase()
│   └── check_passphrase(passphrase)
│       ├── is_long_enough(passphrase)
│       ├── check_hibp(passphrase)
│       └── show_zxcvbn_feedback(passphrase)
├── questions_and_faq()
│   ├── load_data(FAQ_FILE)
│   ├── choose_faq_answer(faq)
│   │   └── show_faq_questions(faq)
│   └── answer_question(text, faq)
└── generate_passphrase()
    ├── load_eff_words(WORD_FILE)
    ├── roll_five_dice()              (repeated for six words)
    └── check_passphrase(passphrase)  (if the user chooses to check it)
```

</details>

The [program flowchart](flow.md) shows how the menu choices and results connect.


## Service Learning Reflection

Passphrase Coach is a service learning project for my Python class at Hocking College. The assignment imagines a cyber safety workshop at the Nelsonville Senior Center as its client. I built the tool to help participants choose and evaluate passphrases without relying on old rules about capital letters, numbers, or symbols. Although that setting shaped the program, anyone learning to protect an online account could use its checks, FAQ, and six-word generator.

Building Passphrase Coach taught me that security advice must make sense to the person using it. Someone using the program should understand what each result means and what to do next, while staff should be able to update the FAQ without editing Python. This connects to real cybersecurity and IT work: tools need to handle unavailable services and missing files, explain their limits honestly, protect information people enter, and include instructions someone else can follow.
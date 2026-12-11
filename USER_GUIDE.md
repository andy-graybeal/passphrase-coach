# Passphrase Coach: User Guide

Passphrase Coach helps workshop participants check a passphrase, find answers to common questions, and generate a six-word passphrase idea. It reports a length check, a lookup against Have I Been Pwned (HIBP), and zxcvbn's pattern-based estimate. It needs an internet connection for the HIBP lookup.

## Get started

1. Download the project from GitHub and extract the ZIP file.
2. Open a terminal in the extracted `passphrase-coach` folder. The folder should contain `app.py`, `FAQ.csv`, `eff_large_wordlist.txt`, and `requirements.txt`.
3. Set up Python and install the required package. Use the commands for your computer:

   **Windows:**

   ```powershell
   python -m venv .venv
   .venv\Scripts\python.exe -m pip install -r requirements.txt
   .venv\Scripts\python.exe app.py
   ```

   **Linux:**

   ```bash
   python3 -m venv .venv
   .venv/bin/python -m pip install -r requirements.txt
   .venv/bin/python app.py
   ```


4. The numbered menu appears. Type a menu number and press Enter. To start the program again later, open a terminal in the project folder and run the last command for your computer.

## Use the menu

### 1. Check a passphrase

Choose `1` and enter a passphrase when prompted. The characters you type are hidden. The results show whether it is at least 15 characters long, whether HIBP found an exact match, and zxcvbn's estimated guesses and any advice.

For example, a short phrase may show `Length: FAIL`. If HIBP finds an exact match, choose a different passphrase. A result of `HIBP: PASS` means no exact match was found; it does not prove the phrase is safe.

### 2. Questions and FAQ

Choose `2`, then choose `1` to browse numbered questions or `2` to type your own question. For example, ask `What is MFA?` to learn about multifactor authentication. If the program cannot match your question, it suggests an example and shows the questions you can browse.

### 3. Generate a passphrase

Choose `3` to generate six random words from EFF's word list. The generated words appear on the screen. When asked `Check this generated passphrase? (y/n):`, type `y` to see its check results or `n` to return to the menu.

Generate a fresh passphrase for an account. Do not use an example printed in a guide or shared with someone else.

### 4. Quit

Choose `4` to close the program.

## Update the FAQ

Open `FAQ.csv` in a spreadsheet program. Each row has a **question**, **keywords**, and **answer**. Keywords within one cell are separated by `|`, for example `mfa|multifactor|two factor`.

- **Add a question:** Add a new row with all three cells filled in.
- **Change a question or answer:** Edit its row.
- **Remove a question:** Delete its entire row.
- Save the file as **CSV**, keeping the header `question,keywords,answer`. Keep the filename `FAQ.csv` in the project folder. Restart Passphrase Coach to use the updated file.

The generator's words come from `eff_large_wordlist.txt`. Keep that file with the program; it is not the workshop's FAQ.

## Limits and troubleshooting

Passphrase Coach cannot tell whether you reused a passphrase, whether someone knows it, or whether it will be accepted by a particular website. zxcvbn's score and guess count are estimates, not guarantees.

If the breach lookup cannot be completed, check the internet connection and try again later. Do not treat an incomplete lookup as a pass. If the program says it cannot load the FAQ or EFF word list, check that the files are in the project folder and have their original filenames. If setup fails, confirm Python is installed and repeat the installation command for your computer.

On Debian or Ubuntu, if creating `.venv` says `ensurepip` is unavailable, install the `python3-venv` package (or the version-specific package named in the error), then repeat the setup commands.
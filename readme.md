# Passphrase Coach

> [!NOTE]
> Passphrase Coach deliberately differs from three assignment requirements while demonstrating the intended programming skills elsewhere in the tool. [Read the design decisions](#why-passphrase-coach-differs-from-the-assignment).


## The client and the problem
This is to help people who use passwords/passphrases.
The problem is that passwords are too easy to guess with computers.

## Why it matters 
Passwords are too easy for a computer to crack.  This may result in people losing money, data, etc.

NIST SP 800-63B-4: Passwords
AARP: FBI Report Shows Older Adults Hit Hardest by Internet Crime in 2025
https://pages.nist.gov/800-63-4/sp800-63b/passwords
https://journals.ala.org/ltr/article/viewFile/4550/5345

- Use atleast two facts from credible sources here.

## What this tool does
This tool will:
 - Verify that your password passes NIST muster.
 - that it isn't one of the popular 50 passwords
 - that the password doesn't contain repeated characters
 - hasn't been exposed to a breach
 - hold a FAQ
 - suggest a passphrase based on virtual dice throws and a word list of easy to remember and spell from the EFF.

 ## About the data
  - This tool uses a word list based of of Seclists.
  - This tool uses a word list from the EFF.
  - This tool uses qualifiers based off NIST recommendations.
  - When looking up data from an API it changes a password into a hash and only uses the first few characters of that hash.
  - This tool does not store any user information.

  ## How to run
  python app.py
    - insert a sample of running the program and it's output

  Make sure the the word lists are in the same directory as the python script.

## Known Limitations


## Testing
| What you typed                                     | Expected result                                                           | Actual result                                                             | Pass or fail |
| -------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------- | ------------ |
| Menu `1`; password `CorrectHorseBatteryStaple`     | Passes all three password checks.                                         | Passes all three checks                                                   | Passed       |
| Menu `1`; password `shortpassword`                 | Reports fewer than 15 characters.                                         | Fewer than 15                                                             | Passes       |
| Menu `1`; password `123456`                        | Reports fewer than 15 characters and a match in the common-password list. | Reports fewer than 15 characters and a match in the common-password list. | Passed       |
| Menu `1`; password `abcdefghijklmaaa`              | Reports three identical characters in a row.                              | eports three identical characters in a row.                               | Passed       |
| Menu `1`; password `aaa`                           | Reports fewer than 15 characters and three identical characters in a row. | Reports fewer than 15 characters and three identical characters in a row. | Passes       |
| Menu `1`; password `PASSWORD`                      | Reports fewer than 15 characters.                                         | Reports fewer than 15 characters.                                         | Passed       |
| Menu `1`; password `  CorrectHorseBatteryStaple  ` | Passes all three checks.                                                  | Passes all three checks.                                                  | Passed       |
| Menu `1`; password `ThisOneIsNotInTheList`         | Passes all three checks; no match in the common-password list.            | Passes all three checks; no match in the common-password list             | Passed       |
| Menu `1`; blank password (press Enter)             | Reports fewer than 15 characters.                                         | Reports fewer than 15 characters.                                         | Passed       |
| Menu `4`                                           | Prints “Goodbye!” and exits.                                              | It does print Goodbye! and quits                                          | Passed       |


## Design decision: password checks

The project instructions ask Password Coach to reject passwords that are mostly
one repeated character and to check a local list of common passwords. I chose
not to use the repeated-character rule because the purpose of this tool is to
teach current NIST password guidance. NIST says password systems should not
impose additional rules based on character patterns. Password Coach therefore
does not reject a password solely because characters repeat.

I also chose HIBP Pwned Passwords in place of the assignment’s local
common-password list. Password Coach will hash the password locally, send only
the first five characters of its SHA-1 hash to HIBP, and compare the returned
hash suffixes locally. This checks whether the entire password has an exact
match in that database without sending the password itself. The tool requires
an internet connection for this check. If the check cannot be completed, it
will say so rather than report that the password passed.


## Why Passphrase Coach differs from the assignment

Assignment Option 4 asks for three things that I chose to handle differently. My goal is to teach current NIST password guidance, so I want readers to see exactly what the assignment requires and why I changed it.

1. **Local common-password list:** The assignment asks for a local list of at least 50 common passwords. A local list is not contrary to NIST guidance, but checking only 50 passwords offers limited coverage. NIST calls for screening against known common, expected, or compromised passwords. I chose HIBP’s database of exposed passwords for this check. Passphrase Coach hashes the password locally, sends only the first five characters of the hash to HIBP, and compares the returned hash suffixes locally. Neither the password nor its complete hash is sent.

2. **Repeated-character rejection:** The assignment asks the tool to reject passwords made mostly of one repeated character. This is the requirement I disagree with on NIST grounds: it makes a character pattern an automatic reason to reject a password, while NIST says not to impose additional composition rules. I incorporated zxcvbn to instead identify repeated and other recognizable patterns and explain why they may be easy to guess.

3. **Weak, fair, or strong rating:** The assignment asks the tool to assign one of these labels. NIST does not prohibit strength feedback, but I chose not to turn limited checks into a single verdict. Passphrase Coach reports the 15-character result, the HIBP result, and zxcvbn’s advice separately so the user can understand what each one means.

### How I addressed the programming goals

I did not implement those three assignment requirements exactly as written. My interpretation is that they were intended to practice loading data, examining a password, making decisions, and explaining the results. I used those skills elsewhere in Passphrase Coach while keeping its password advice consistent with the NIST guidance I chose to follow.

| Assignment requirement I changed  | Programming goal I inferred                     | Where I demonstrate it                                                                                                                                |
| --------------------------------- | ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Load a local common-password list | Read and handle data files                      | My code loads `FAQ.csv` for questions and answers and reads the EFF word list for passphrase generation.                                              |
| Reject repeated characters        | Examine input and respond to what is found      | My code checks length and acts on the HIBP result. zxcvbn identifies patterns and supplies advice; I do not claim that I wrote its pattern detection. |
| Assign weak, fair, or strong      | Use conditions to choose and explain an outcome | My code reports the length and HIBP outcomes separately, including the case where HIBP cannot complete the check.                                     |

## Why Password Coach uses zxcvbn

Password Coach uses zxcvbn to help explain why a password might be easy to guess. Instead of rewarding a required mix of uppercase letters, numbers, and symbols, zxcvbn looks for patterns such as common words, dates, keyboard sequences, and repeated sequences. This supports the purpose of Password Coach: teaching people to think about predictability rather than following an old complexity checklist.

zxcvbn’s warnings and suggestions are shown as additional guidance. They do not replace Password Coach’s two checks: the password must contain at least 15 characters, and the HIBP check must complete without finding an exact match. Password Coach does not display zxcvbn’s score or estimated cracking time because those figures could suggest more certainty than they provide.

## Other ways to protect your accounts

Password Coach checks a password, but your account security also depends on how you use it.

- **Use a password manager** to generate and store a different password for each account. You only need to remember the manager’s master password.
- **Turn on multifactor authentication (MFA)** when available. It adds another step to signing in.
- **Consider passkeys** when a service offers them. They let you sign in without typing a password and can help protect against phishing.

## Sources and further reading

### NIST
- [NIST SP 800-63B: Passwords](https://pages.nist.gov/800-63-4/sp800-63b.html) — The current guidance behind Password Coach’s length check, screening, and decision not to require a mix of character types.
- [NIST: Strength of Passwords](https://pages.nist.gov/800-63-4/sp800-63b/passwords/) — Explains why composition rules can lead to predictable choices and why estimating the strength of a person’s chosen password is difficult.
### EFF
- [EFF: Dice-Generated Passphrases](https://www.eff.org/dice) — Shows the five-dice lookup method and links to the long word list used for six-word passphrases.
- [EFF: Creating Strong Passwords](https://ssd.eff.org/module/creating-strong-passwords) — Explains random-word passphrases and password managers for readers who want more practical guidance.
- [EFF: Animated guide to making a passphrase with dice](https://ssd.eff.org/module/animated-overview-how-make-super-secure-password-using-dice) — Shows how dice rolls and a word list become a passphrase.
### zxcvbn
- [zxcvbn: Original project](https://github.com/dropbox/zxcvbn) — Explains the pattern-based approach and the feedback it provides.
- [zxcvbn: Python implementation](https://github.com/dwolfhub/zxcvbn-python) — Documents the Python library used by Password Coach.
- [zxcvbn research paper](https://www.usenix.org/conference/usenixsecurity16/technical-sessions/presentation/wheeler) — Describes how the estimator was designed and evaluated.

### xkcd ... of course
- [xkcd: Password Strength](https://xkcd.com/936/) — The “correct horse battery staple” comic. It illustrates memorable passphrases; don’t use its famous example as an actual password.

# Functions
<details>
<summary>Function Map</summary>

```text
main()
├── check_entered_passphrase()
│   └── check_passphrase(passphrase)
│       ├── is_long_enough(passphrase)
│       ├── check_hibp(passphrase)
│       └── show_zxcvbn_feedback(passphrase)
├── questions_and_faq()
│   ├── load_data("FAQ.csv")
│   ├── show_faq_questions()
│   └── answer_question(text)
└── generate_passphrase()
    ├── load_eff_words()
    ├── roll_five_dice()              ← repeat for six words
    └── check_passphrase(passphrase)  ← if the user chooses to check it
```

</details>


```bash
[ec2-user@ip-172-31-31-229 ~]$ ./m2_health.sh
=== Service status ===
nginx: running
sshd: running
=== Free space ===
Filesystem Size Used Avail Use% Mounted on
/dev/nvme0n1p1 8.0G 1.7G 6.3G 22% /
/dev/nvme1n1 960M 40M 921M 5% /srv/data
=== Listening TCP ports ===
State Recv-Q Send-Q Local Address:Port
Peer Address:Port
LISTEN 0 511 0.0.0.0:80
0.0.0.0:*
LISTEN 0 128 0.0.0.0:22
0.0.0.0:*
LISTEN 0 511 [::]:80
[::]:*
LISTEN 0 128 [::]:22
[::]:*
[ec2-user@ip-172-31-31-229 ~]$ id; hostname; date
uid=1000(ec2-user) gid=1000(ec2-user) groups=1000(ec2-user),4(adm),10(wheel),190(systemd-
journal) context=unconfined_u:unconfined_r:unconfined_t:s0-s0:c0.c1023
ip-172-31-31-229.ec2.internal
Fri Nov 20 18:47:23 UTC 2026
[ec2-user@ip-172-31-31-229 ~]$
```



# Flowchart

```mermaid
flowchart TD
    A["Passphrase Coach menu"] --> B["1. Check a passphrase"]
    A --> C["2. Questions and FAQ"]
    A --> D["3. Generate a passphrase"]
    A --> E["4. Quit"]

    B --> F["Check for at least 15 characters"]
    F --> G["Hash locally; send hash prefix to HIBP"]
    G --> H{"HIBP check completed?"}
    H -->|No| I["Breach check failed. HIBP may be unavailable, or Passphrase Coach may need updating. Please try again later."]
    H -->|Yes| J{"15+ characters and no HIBP match?"}
    J -->|Yes| K["Report both checks passed"]
    J -->|No| L["Explain failed check; suggest new dice rolls"]
    K --> M["Show any zxcvbn advice"]
    L --> M

    C --> N["Load FAQ.csv"]
    N --> O{"Browse FAQ or ask a question?"}
    O -->|Browse| P["Show numbered questions"]
    P --> Q["Choose a number"]
    Q --> R["Show answer"]
    O -->|Ask| S["Type a question"]
    S --> T{"FAQ match found?"}
    T -->|Yes| R
    T -->|No| U["Explain no match; show numbered questions"]
    U --> Q

    D --> V["Roll five virtual dice"]
    V --> W["Look up word in EFF list"]
    W --> X{"Six words collected?"}
    X -->|No| V
    X -->|Yes| Y["Show generated passphrase"]
    Y --> Z{"Check this passphrase?"}
    Z -->|Yes| F
    Z -->|No| A
```


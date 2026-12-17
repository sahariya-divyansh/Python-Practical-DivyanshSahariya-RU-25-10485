# Name    : Divyansh Sahariya
# Roll No : RU-25-10485
# Unit    : 1 - Python Fundamentals, Strings & Tuples
# Question: 1.2 - Text Forensics & Password Policy Auditor

import string


def count_sentences(text):
    count = 0
    for ch in text:
        if ch in ".!?":
            count += 1
    # if the last sentence has no full stop, still count it
    if text.strip() and text.strip()[-1] not in ".!?":
        count += 1
    return count


def char_breakdown(text):
    upper = lower = digits = spaces = special = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1
    return upper, lower, digits, spaces, special


def clean_word(word):
    # remove punctuation from both ends of a word
    return word.strip(string.punctuation)


def mask_email(email):
    user, domain = email.split("@", 1)
    if len(user) <= 2:
        return user[0] + "*" * (len(user) - 1) + "@" + domain
    return user[:2] + "*" * (len(user) - 3) + user[-1] + "@" + domain


def mask_phone(phone):
    return "*" * (len(phone) - 4) + phone[-4:]


def check_password(pwd):
    rules = {
        "Length >= 10": len(pwd) >= 10,
        "Upper and lower case": any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
        "At least one digit": any(c.isdigit() for c in pwd),
        "At least one symbol": any(c in string.punctuation for c in pwd),
        "No spaces": " " not in pwd,
    }
    return rules


def strength_label(score):
    if score == 5:
        return "Very Strong"
    elif score == 4:
        return "Strong"
    elif score == 3:
        return "Medium"
    elif score == 2:
        return "Weak"
    else:
        return "Very Weak"


def main():
    print("=" * 50)
    print("     TEXT FORENSICS & PASSWORD POLICY AUDITOR")
    print("=" * 50)

    paragraph = input("Enter a paragraph:\n> ")
    password = input("Enter a password to check: ")

    words = [clean_word(w) for w in paragraph.split()]
    words = [w for w in words if w != ""]

    print("\n----------- TEXT REPORT -----------")
    print("Total words     :", len(words))
    print("Total sentences :", count_sentences(paragraph))
    print("Total characters:", len(paragraph))

    up, low, dig, sp, spec = char_breakdown(paragraph)
    print("\nCharacter breakdown:")
    print(f"  Uppercase : {up}")
    print(f"  Lowercase : {low}")
    print(f"  Digits    : {dig}")
    print(f"  Spaces    : {sp}")
    print(f"  Special   : {spec}")

    # palindrome words (ignoring single letters like 'a' / 'I')
    palindromes = []
    for w in words:
        lw = w.lower()
        if len(lw) > 1 and lw == lw[::-1] and lw not in palindromes:
            palindromes.append(lw)
    print("\nPalindrome words:", palindromes if palindromes else "None found")

    reversed_words = [w[::-1] for w in words]
    print("Reversed words  :", " ".join(reversed_words))

    print("Title case      :", paragraph.title())
    print("First 20 chars  :", paragraph[:20])
    print("Last 20 chars   :", paragraph[-20:])

    # masking emails / phone numbers found in the text
    print("\nMasked preview:")
    found = False
    for w in paragraph.split():
        token = w.strip(".,;:!?()")
        if "@" in token and "." in token.split("@")[-1]:
            print(f"  Email : {token}  ->  {mask_email(token)}")
            found = True
        elif token.isdigit() and len(token) >= 10:
            print(f"  Phone : {token}  ->  {mask_phone(token)}")
            found = True
    if not found:
        print("  No email or phone number in the text.")

    print("\n--------- PASSWORD AUDIT ----------")
    print("Password (masked):", password[0] + "*" * (len(password) - 2) + password[-1]
          if len(password) > 2 else "*" * len(password))
    rules = check_password(password)
    score = 0
    for rule, passed in rules.items():
        status = "PASS" if passed else "FAIL"
        if passed:
            score += 1
        print(f"  [{status}] {rule}")
    print(f"\nStrength score: {score}/5  ({strength_label(score)})")


if __name__ == "__main__":
    main()

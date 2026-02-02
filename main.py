import re
import json

def load_file_contents(path):
    """
    Reads the content of a file safely.
    Returns the file text or an empty string if not found.
    """
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{path}' not found.")
        return ""

def anonymize_email(email):
    """
    Masks the local part of an email for privacy.
    Example: alice.smith@example.com -> a***h@example.com
    """
    try:
        local, domain = email.split('@')
    except ValueError:
        return email
    if len(local) > 1:
        return f"{local[0]}***{local[-1]}@{domain}"
    return f"***@{domain}"

def mask_card_number(card_number):
    """
    Masks all but the last 4 digits of a 16-digit credit card.
    Preserves format with dashes.
    """
    digits_only = re.sub(r'[-\s]', '', card_number)
    if len(digits_only) == 16:
        return f"****-****-****-{digits_only[-4:]}"
    return card_number

def parse_text_data(text):
    """
    Extracts emails, URLs, phone numbers, amounts, cards, timestamps,
    HTML tags, and hashtags from raw text.
    Removes all <script> tags and truncates long hashtags.
    """
    data = {
        "emails": [],
        "urls": [],
        "phone_numbers": [],
        "amounts": [],
        "credit_cards": [],
        "timestamps": [],
        "html_tags": [],
        "hashtags": []
    }

    # ---------------------
    # Extract and mask emails
    # ---------------------
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
    for email in re.findall(email_pattern, text):
        if '..' not in email:
            data["emails"].append(anonymize_email(email))

    # ---------------------
    # Extract URLs (exclude javascript: URLs)
    # ---------------------
    url_pattern = r'https?://[^\s<>"]+'
    for url in re.findall(url_pattern, text):
        if 'javascript:' not in url.lower():
            data["urls"].append(url)

    # ---------------------
    # Extract phone numbers
    # ---------------------
    phone_pattern = r'(\+?\d{1,3}[-\s]?\(?\d{2,4}\)?[-\s]?\d{3,4}[-\s]?\d{3,4})'
    data["phone_numbers"] = re.findall(phone_pattern, text)

    # ---------------------
    # Extract currency amounts
    # ---------------------
    amount_pattern = r'\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?'
    data["amounts"] = re.findall(amount_pattern, text)

    # ---------------------
    # Extract credit cards and mask sensitive info
    # ---------------------
    card_pattern = r'\b(?:\d{4}[-\s]?){3}\d{4}\b'
    for card in re.findall(card_pattern, text):
        data["credit_cards"].append(mask_card_number(card))

    # ---------------------
    # Extract timestamps
    # ---------------------
    time_pattern = r'\b(?:[01]?\d|2[0-3]):[0-5]\d(?:\s?[AP]M)?\b'
    data["timestamps"] = re.findall(time_pattern, text, re.IGNORECASE)

    # ---------------------
    # Extract HTML tags (exclude all <script> tags)
    # ---------------------
    html_pattern = r'<[^>]+>'
    for tag in re.findall(html_pattern, text):
        if not re.match(r'</?script', tag, re.IGNORECASE):
            data["html_tags"].append(tag)

    # ---------------------
    # Extract hashtags and truncate long ones
    # ---------------------
    hashtag_pattern = r'#\w+'
    for tag in re.findall(hashtag_pattern, text):
        if len(tag) > 20:
            tag = tag[:20] + "..."
        data["hashtags"].append(tag)

    return data

def main():
    """
    Main entry point.
    Reads input file, previews content, extracts data, and prints JSON output.
    """
    input_text = load_file_contents("input.txt")


    if not input_text:
        print("No input found. Please make sure 'input.txt' exists and has content.")
        return

    extracted = parse_text_data(input_text)
    print(json.dumps(extracted, indent=4))

if __name__ == "__main__":
    main()


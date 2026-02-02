# Data Extractor from Text Files

## Overview
`main.py` reads a text file (`input.txt`) and extracts:

- Emails (masked for privacy)
- URLs (ignores `javascript:` links)
- Phone numbers (local & international formats)
- Currency amounts (e.g., `$1,234.56`)
- Credit cards (masked, last 4 digits visible)
- Timestamps (24h & AM/PM)
- HTML tags (all `<script>` tags removed)
- Hashtags (long ones truncated for readability)

The extracted data is printed as **formatted JSON**.

---

## Usage
1. Place your input text in a file called `input.txt` in the same folder as `main.py`.  
2. Run the program:

```bash
python3 main.py

# Google Forms Bot

Automated bot to fill out and submit Google Forms with different responses using Selenium.

## Features

- ✅ Automatically fills out Google Forms
- ✅ Supports multiple field types (text, textarea, multiple choice, checkboxes, dropdowns, radio buttons)
- ✅ Submit multiple responses with different data
- ✅ Configurable response data
- ✅ Error handling and logging

## Prerequisites

- Python 3.7+
- Google Chrome browser installed
- Internet connection

## Installation

1. Clone this repository:
```bash
git clone https://github.com/hamalacan-art/both-maker.git
cd both-maker
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

### Step 1: Update the Form URL

Edit `config.py` and update `FORM_URL` with your Google Form link:
```python
FORM_URL = "https://docs.google.com/forms/d/e/YOUR_FORM_ID/viewform"
```

### Step 2: Add Response Data

Edit `config.py` and fill in the `RESPONSES` list with your data:
```python
RESPONSES = [
    {
        "Question 1 Title": "Your Answer 1",
        "Question 2 Title": "Your Answer 2",
    },
    {
        "Question 1 Title": "Different Answer 1",
        "Question 2 Title": "Different Answer 2",
    },
    # Add more responses as needed
]
```

**Tips for filling responses:**
- Use the exact question text as it appears in the form
- For multiple choice/checkboxes, use the option text
- For text fields, use any string value
- For dropdowns, use the option text

## Usage

### Run the bot:
```bash
python forms_bot.py
```

The bot will:
1. Open your Google Form in Chrome
2. Fill out all fields with the first response
3. Submit the form
4. Repeat for each response in the `RESPONSES` list
5. Close the browser when done

### Example Output:
```
[*] Starting Google Forms Bot...
[*] Form URL: https://docs.google.com/forms/d/e/...
[*] Number of submissions: 3

============================================================
[*] Submission 1/3
============================================================
[*] Filling form with data: {...}
[*] Found 5 questions
[✓] Form submitted successfully!

[*] Waiting 2 seconds before next submission...
...
[✓] All submissions completed!
```

## How It Works

1. **Selenium WebDriver**: Opens a real Chrome browser and navigates to your form
2. **Field Detection**: Automatically detects question types:
   - Short answer (text input)
   - Paragraph (textarea)
   - Multiple choice (radio buttons)
   - Checkboxes
   - Dropdown/Select
3. **Auto-Fill**: Matches response data with questions and fills them
4. **Submission**: Clicks the submit button and waits for confirmation
5. **Repeat**: Loops through all responses in the config

## Troubleshooting

### Bot can't find questions
- Google may have updated their CSS selectors
- Right-click on the form → Inspect → Look for question elements
- Update the selectors in `forms_bot.py`

### Form not submitting
- Check that the submit button is visible and clickable
- Increase `WAIT_TIME` in config.py
- Make sure all required fields are filled

### Chrome crashes
- Add more Chrome options to `CHROME_OPTIONS` in config.py
- Try: `"--disable-gpu"`

## Legal Note

Use this bot responsibly:
- Only automate forms you own or have permission to automate
- Don't use to spam or flood forms
- Respect Google Forms' Terms of Service

## License

MIT

# Configuration for Google Forms Bot
# Add your response data here

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSeokXknm9UKwhmo1ZWcvcPyKme1MBx0nJ7Ggxk_398amd4hcQ/viewform?usp=header"

# Different responses to submit (modify with your actual data)
RESPONSES = [
    {
        # Add your form field responses here
        # Example: "name": "John Doe", "email": "john@example.com"
    },
    {
        # Second submission with different data
    },
    {
        # Third submission, etc.
    }
]

# Wait time between submissions (in seconds)
WAIT_TIME = 2

# Chrome driver options
CHROME_OPTIONS = [
    "--no-sandbox",
    "--disable-dev-shm-usage",
]

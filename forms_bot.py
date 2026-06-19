import time
import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from config import FORM_URL, RESPONSES, WAIT_TIME, CHROME_OPTIONS

class GoogleFormBot:
    def __init__(self):
        """Initialize the bot with Chrome driver"""
        options = webdriver.ChromeOptions()
        for option in CHROME_OPTIONS:
            options.add_argument(option)
        
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )
        self.wait = WebDriverWait(self.driver, 10)
    
    def fill_form(self, response_data):
        """
        Fill and submit the form with given response data
        
        Args:
            response_data (dict): Dictionary containing field values to fill
        """
        try:
            print(f"\n[*] Filling form with data: {response_data}")
            
            # Find all form fields
            questions = self.driver.find_elements(
                By.CSS_SELECTOR, 
                '.freebirdFormviewerComponentsQuestionBaseRoot'
            )
            
            print(f"[*] Found {len(questions)} questions")
            
            for idx, question in enumerate(questions):
                try:
                    # Get question text
                    question_text = self._get_question_text(question)
                    print(f"\n[?] Question {idx + 1}: {question_text}")
                    
                    # Detect field type and fill accordingly
                    self._fill_question(question, response_data, question_text)
                    
                except Exception as e:
                    print(f"[!] Error filling question {idx + 1}: {str(e)}")
                    continue
            
            # Submit the form
            self._submit_form()
            print("\n[✓] Form submitted successfully!")
            
        except Exception as e:
            print(f"[!] Error filling form: {str(e)}")
    
    def _get_question_text(self, question):
        """
        Extract question text from question element
        
        Args:
            question: Selenium WebElement of the question
            
        Returns:
            str: Question text
        """
        try:
            # Try to find the question title
            title = question.find_element(By.CSS_SELECTOR, '.M7eMe')
            return title.text
        except:
            try:
                # Alternative selector
                title = question.find_element(By.CSS_SELECTOR, '[role="heading"]')
                return title.text
            except:
                return "Unknown Question"
    
    def _fill_question(self, question, response_data, question_text):
        """
        Detect question type and fill it with appropriate data
        
        Args:
            question: Selenium WebElement of the question
            response_data (dict): Response data dictionary
            question_text (str): The question text
        """
        # Try short answer text field
        try:
            input_field = question.find_element(By.CSS_SELECTOR, 'input[type="text"]')
            value = self._get_response_value(response_data, question_text)
            if value:
                input_field.send_keys(value)
                print(f"[✓] Filled text field with: {value}")
            return
        except:
            pass
        
        # Try paragraph/textarea
        try:
            textarea = question.find_element(By.CSS_SELECTOR, 'textarea')
            value = self._get_response_value(response_data, question_text)
            if value:
                textarea.send_keys(value)
                print(f"[✓] Filled textarea with: {value}")
            return
        except:
            pass
        
        # Try multiple choice / checkboxes
        try:
            options = question.find_elements(
                By.CSS_SELECTOR, 
                '.docssharedWizToggleLabeledContent'
            )
            if options:
                value = self._get_response_value(response_data, question_text)
                if value:
                    for option in options:
                        if value.lower() in option.text.lower():
                            option.click()
                            print(f"[✓] Selected option: {option.text}")
                            return
            return
        except:
            pass
        
        # Try radio buttons
        try:
            radios = question.find_elements(By.CSS_SELECTOR, 'input[type="radio"]')
            if radios:
                value = self._get_response_value(response_data, question_text)
                if value:
                    for idx, radio in enumerate(radios):
                        parent = radio.find_element(By.XPATH, '..')
                        if value.lower() in parent.text.lower():
                            radio.click()
                            print(f"[✓] Selected radio: {parent.text}")
                            return
            return
        except:
            pass
        
        # Try dropdown/select
        try:
            dropdown = question.find_element(By.CSS_SELECTOR, '[role="listbox"]')
            value = self._get_response_value(response_data, question_text)
            if value:
                dropdown.click()
                time.sleep(0.5)
                options = dropdown.find_elements(By.CSS_SELECTOR, '[role="option"]')
                for option in options:
                    if value.lower() in option.text.lower():
                        option.click()
                        print(f"[✓] Selected dropdown option: {option.text}")
                        return
            return
        except:
            pass
        
        print(f"[!] Could not determine field type for: {question_text}")
    
    def _get_response_value(self, response_data, question_text):
        """
        Get response value from data dictionary
        
        Args:
            response_data (dict): Response data dictionary
            question_text (str): Question text to match
            
        Returns:
            str or None: Response value if found
        """
        # Direct lookup
        if question_text in response_data:
            return response_data[question_text]
        
        # Partial match
        for key, value in response_data.items():
            if key.lower() in question_text.lower() or question_text.lower() in key.lower():
                return value
        
        return None
    
    def _submit_form(self):
        """
        Find and click the submit button
        """
        try:
            # Try to find submit button
            submit_button = self.driver.find_element(
                By.CSS_SELECTOR, 
                '[role="button"][aria-label*="Submit"], button[aria-label*="submit"]'
            )
            submit_button.click()
            time.sleep(2)
        except:
            # Try alternative selectors
            try:
                buttons = self.driver.find_elements(By.CSS_SELECTOR, '[role="button"]')
                for btn in buttons:
                    if 'submit' in btn.text.lower() or 'send' in btn.text.lower():
                        btn.click()
                        time.sleep(2)
                        return
            except:
                print("[!] Could not find submit button")
    
    def run(self):
        """
        Main bot execution loop
        """
        try:
            print("[*] Starting Google Forms Bot...")
            print(f"[*] Form URL: {FORM_URL}")
            print(f"[*] Number of submissions: {len(RESPONSES)}")
            
            for idx, response_data in enumerate(RESPONSES, 1):
                print(f"\n{'='*60}")
                print(f"[*] Submission {idx}/{len(RESPONSES)}")
                print(f"{'='*60}")
                
                # Open the form
                self.driver.get(FORM_URL)
                time.sleep(3)  # Wait for form to load
                
                # Fill and submit
                self.fill_form(response_data)
                
                # Wait before next submission
                if idx < len(RESPONSES):
                    print(f"\n[*] Waiting {WAIT_TIME} seconds before next submission...")
                    time.sleep(WAIT_TIME)
            
            print(f"\n{'='*60}")
            print("[✓] All submissions completed!")
            print(f"{'='*60}")
            
        except Exception as e:
            print(f"[!] Fatal error: {str(e)}")
        finally:
            self.driver.quit()
            print("[*] Browser closed")


if __name__ == "__main__":
    if not RESPONSES:
        print("[!] No responses configured in config.py")
        print("[*] Please add response data to RESPONSES list")
        sys.exit(1)
    
    bot = GoogleFormBot()
    bot.run()

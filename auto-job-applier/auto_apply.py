from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

def apply_to_job(url):
    driver = webdriver.Chrome()
    driver.get(url)
    time.sleep(5)  # Wait for page to load

    try:
        # Try different ways to find apply buttons
        apply_button = None

        # Try <a> tags with 'Apply' in them
        links = driver.find_elements(By.XPATH, "//a[contains(text(), 'Apply')]")
        if links:
            apply_button = links[0]
        else:
            # Try <button> with different text options
            buttons = driver.find_elements(By.XPATH, "//button")
            for btn in buttons:
                if 'apply' in btn.text.lower():
                    apply_button = btn
                    break

        if apply_button:
            apply_button.click()
            print("✅ Apply button clicked.")
        else:
            print("❌ No apply button found.")

    except NoSuchElementException:
        print("❌ Apply element not found at all.")

    time.sleep(5)
    driver.quit()

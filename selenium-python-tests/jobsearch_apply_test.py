from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

# Open page
driver.get("https://the-internet.herokuapp.com/login")

wait = WebDriverWait(driver, 10)

# Login
driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

# Wait for success message
message = wait.until(
    EC.presence_of_element_located((By.ID, "flash"))
).text

# Validate
if "secure area" in message.lower():
    print("✅ Login Successful")
else:
    print("❌ Login Failed")

driver.quit()
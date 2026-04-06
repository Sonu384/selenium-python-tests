from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Setup driver (auto manages chromedriver)
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/login")

# Wait setup
wait = WebDriverWait(driver, 10)

# Locate username field and enter data
username = wait.until(
    EC.presence_of_element_located((By.ID, "username"))
)
username.send_keys("tomsmith")

# Locate password field and enter data
password = driver.find_element(By.ID, "password")
password.send_keys("SuperSecretPassword!")

# Click login button
login_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_btn.click()

# Validate login success
success_msg = wait.until(
    EC.presence_of_element_located((By.ID, "flash"))
).text

if "You logged into a secure area!" in success_msg:
    print("✅ Login Successful")
else:
    print("❌ Login Failed")

# Close browser
driver.quit()
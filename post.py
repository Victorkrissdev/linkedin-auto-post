import os
import random
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("LINKEDIN_EMAIL")
PASSWORD = os.getenv("LINKEDIN_PASSWORD")

# Load posts
with open("posts.txt","r",encoding="utf-8") as f:
    posts = [p.strip() for p in f.read().split("---") if p.strip()]

post_text = random.choice(posts)

# Setup Chrome
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

wait = WebDriverWait(driver, 20)

try:

    # LOGIN
    driver.get("https://www.linkedin.com/login")

    wait.until(EC.presence_of_element_located((By.ID,"username"))).send_keys(EMAIL)
    driver.find_element(By.ID,"password").send_keys(PASSWORD)
    driver.find_element(By.XPATH,'//button[@type="submit"]').click()

    # wait for login to complete
    time.sleep(5)

    # go directly to post page
    driver.get("https://www.linkedin.com/feed/")

    # click start post
    start = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH,'//button[contains(.,"Start a post")]')
        )
    )

    start.click()

    # wait for editor
    editor = wait.until(
        EC.presence_of_element_located(
            (By.XPATH,'//div[contains(@class,"ql-editor")]')
        )
    )

    editor.send_keys(post_text)

    time.sleep(2)

    # click post
    post_btn = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH,'//button[contains(.,"Post")]')
        )
    )

    post_btn.click()

    print("✅ Post published successfully!")

    time.sleep(5)

except Exception as e:
    print("❌ Error:", e)

finally:
    driver.quit()

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random
import string
import time

options = Options()

driver = webdriver.Edge(options=options)
driver.maximize_window()

driver.get("http://da.adlynk.in:8000/login")

# Wait until the email box appears
wait = WebDriverWait(driver, 20)

email_box = wait.until(
    EC.presence_of_element_located((By.NAME, "email_address"))
)

password_box = wait.until(
    EC.presence_of_element_located((By.NAME, "password"))
)

email = ''.join(random.choices(string.ascii_lowercase, k=6)) + "@gmail.com"
password = ''.join(random.choices(string.ascii_letters + string.digits, k=10))

email_box.send_keys(email)
password_box.send_keys(password)

print("Random Email :", email)
print("Random Password :", password)

time.sleep(5)

driver.quit()
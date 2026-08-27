from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
url = "https://seleniumbase.io/demo_page"
driver.get(url)
driver.implicitly_wait(10)
selectedId = driver.find_element(By.ID, "myTextInput")
selectedId.click()

wait = WebDriverWait(driver,30)

mylink = wait.until(
    EC.element_to_be_clickable((By.ID,"myLink1"))
)
mylink.click()

###now to send keys to the input 
driver.back()

selectedId.send_keys(Keys.numpad1)
#we can also select our element by css selectors if there is any match string 
element2 = driver.find_element(By.CSS_SELECTOR,"textareaName")
time.sleep(10)
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver = webdriver.Chrome(options = opts)

driver.get("https://testautomationpractice.blogspot.com/")

#polling_frequency is frequent wait.

wait_obj = WebDriverWait(driver, 10)  #it is confined to a particular element only
submit_buttom = wait_obj.until(EC.element_to_be_clickable((By.ID, 'button')))
submit_buttom.click()

date = driver.find_element(By.XPATH, "//input[@id='datepicker']")
driver.implicitly_wait(5)  # only for find_element()
date.send_keys("03/04/2023", Keys.ENTER)

sleep(2)

driver.quit()
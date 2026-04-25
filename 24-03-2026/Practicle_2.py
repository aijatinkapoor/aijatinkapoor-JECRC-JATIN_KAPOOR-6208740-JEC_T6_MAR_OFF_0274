import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from time import sleep

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver = webdriver.Chrome(options = opts)
action = ActionChains(driver)

driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.maximize_window()
sleep(2)

'''#Simple Alert
s_alert = driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']")
s_alert.click()
alert = driver.switch_to.alert
# alert.accept()
alert.dismiss()'''

s_alert = driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']")
s_alert.click()
alert = driver.switch_to.alert
alert.send_keys("abdfc")
alert.accept()
# alert.dismiss()

sleep(2)

driver.quit()
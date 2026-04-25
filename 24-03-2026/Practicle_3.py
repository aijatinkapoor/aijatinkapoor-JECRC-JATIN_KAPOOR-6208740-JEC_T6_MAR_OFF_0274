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

driver.get("https://demo.automationtesting.in/Frames.html")
driver.maximize_window()
sleep(2)

driver.find_element(By.XPATH, "//a[@href='#Multiple']").click()
iframe1 = driver.find_element(By.XPATH, "//iframe[@src='MultipleFrames.html']")
driver.switch_to.frame(iframe1)
sleep(2)

iframe2 = driver.find_element(By.XPATH, "//iframe[@src='SingleFrame.html']")
driver.switch_to.frame(iframe2)


txt = driver.find_element(By.XPATH, "//input[@type='text']")
txt.send_keys("123dsfs")
sleep(2)

driver.switch_to.parent_frame()          #switches to parent frame
driver.switch_to.default_content()      #switch to default frame

driver.quit()
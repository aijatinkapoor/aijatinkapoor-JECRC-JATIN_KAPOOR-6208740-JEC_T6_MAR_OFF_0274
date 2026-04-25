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

parent_window = driver.current_window_handle

driver.get("https://the-internet.herokuapp.com/windows")
driver.maximize_window()
sleep(2)

driver.find_element(By.XPATH, "//a[text()='Click Here']").click()
sleep(2)
all_windows = driver.window_handles

print(len(all_windows))

driver.switch_to.window(all_windows[-1])
sleep(3)

driver.switch_to.window(parent_window)
sleep(3)

driver.switch_to.window.new_window('window')
driver.sleep(3)

driver.quit()
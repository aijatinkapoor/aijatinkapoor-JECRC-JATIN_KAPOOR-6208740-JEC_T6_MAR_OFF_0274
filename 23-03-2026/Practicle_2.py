from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from time import sleep

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver = webdriver.Chrome(options = opts)

driver.get("https://supertails.com/")
driver.maximize_window()
sleep(3)

action = ActionChains(driver)

dog = driver.find_element(By.XPATH, "(//span[contains(text(),'Dogs')])[1]")

action.move_to_element(dog).perform()
sleep(2)

driver.quit()
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver = webdriver.Chrome(options = opts)

driver.get("http://127.0.0.1:5500/23-03-2025/prac.html")
driver.maximize_window()
sleep(3)

action = ActionChains(driver)

present_add =driver.find_element(By.ID, 'presentAddress')
present_add.send_keys('JECRC, Jaipur, RJ')
sleep(2)
present_add.click()
action.key_down(Keys.CONTROL).send_keys("a").perform()
action.key_up(Keys.CONTROL).perform()
action.key_down(Keys.CONTROL).send_keys("c").perform()
action.key_up(Keys.CONTROL).perform()
sleep(3)
parmanent_add = driver.find_element(By.ID, 'permanentAddress')
parmanent_add.click()
action.key_down(Keys.CONTROL).send_keys('v').perform()
sleep(3)

driver.quit()
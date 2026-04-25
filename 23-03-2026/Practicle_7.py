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

driver.get("file:///C:/Users/muska/AppData/Local/Packages/5319275A.WhatsAppDesktop_cv1g1gvanyjgm/LocalState/sessions/E247B187B5D8229B14FC78333509226885DD6056/transfers/2026-12/index1.html")
driver.maximize_window()
sleep(3)

action = ActionChains(driver)

eye_btn = driver.find_element(By.ID, 'eyeBtn')
driver.find_element(By.ID, 'password').send_keys("123455")
sleep(2)

action.click_and_hold(eye_btn).perform()
sleep(4)

driver.quit()
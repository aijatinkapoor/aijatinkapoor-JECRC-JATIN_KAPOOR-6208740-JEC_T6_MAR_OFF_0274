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
folder = os.path.join(os.getcwd(), 'Screenshots')
os.makedirs(folder, exist_ok=True)

driver.get("https://in.pinterest.com/")
driver.maximize_window()
sleep(2)

ele = driver.find_element(By.XPATH, '//*[@id="mweb-unauth-container"]/div/div/div/div[5]/div[2]/div/div/div/div[1]/div/div/div/img')
action.scroll_to_element(ele).perform()
sleep(2)
driver.save_screenshot(f'{folder}/dress.png')
# driver.save_screenshot(f'{folder}/full_page.png')
driver.quit()
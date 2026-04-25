from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver = webdriver.Chrome(options = opts)

driver.get("https://in.pinterest.com/")
driver.maximize_window()
sleep(2)

driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')
sleep(3)

driver.execute_script('window.scrollTo(0, 0);')
sleep(3)

driver.execute_script('window.scrollBy(0, 500)')
sleep(3)

driver.execute_script('window.scrollBy(0, -200)')
sleep(3)

ele = driver.find_element(By.XPATH, '//*[@id="mweb-unauth-container"]/div/div/div/div[5]/div[2]/div/div/div/div[2]/div/div/div/div[3]/button/div/div')
driver.execute_script('arguments[0].scrollIntoView();', ele)
sleep(3)

driver.execute_script('arguments[0].click();', ele)
sleep(3)
driver.quit()
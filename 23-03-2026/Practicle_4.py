from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from time import sleep

# driver = webdriver.Chrome()
# driver.get("https://the-internet.herokuapp.com/drag_and_drop")
# driver.maximize_window()
# sleep(4)
#
# action = ActionChains(driver)
#
# origin_ele = driver.find_element(By.ID, 'column-a')
# target_ele = driver.find_element(By.ID, 'column-b')
#
# action.drag_and_drop(origin_ele, target_ele).perform()
# sleep(2)

############# Mouse Hover
driver = webdriver.Chrome()
driver.get("https://supertails.com/")
driver.maximize_window()
sleep(2)

actions = ActionChains(driver)

# doggo = driver.find_element(By.XPATH, '(//span[contains(text(), "Dogs")])[1]')
# actions.move_to_element(doggo).perform()
# sleep(2)

catto = driver.find_element(By.XPATH, '//div[@data-ganame="Breed 5"]')
actions.scroll_to_element(catto).perform()
sleep(5)

actions.scroll_by_amount(0,-1500).perform()
sleep(5)

driver.quit()
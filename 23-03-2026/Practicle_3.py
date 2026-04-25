from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver = webdriver.Chrome(options = opts)

driver.get("https://demoqa.com/droppable")
driver.maximize_window()
sleep(3)

wait = WebDriverWait(driver,10)
action = ActionChains(driver)

Dragable = wait.until(EC.presence_of_element_located((By.ID, "draggable")))
Dropable = wait.until(EC.presence_of_element_located((By.ID, "droppable")))

action.drag_and_drop(Dragable, Dropable).perform()

op = driver.find_element(By.XPATH, "(//div[@id='droppable']/p)[1]")

assert op.text == 'Dropped!',"Unsuccessful"
print("Successful")

driver.quit()
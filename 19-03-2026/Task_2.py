from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver = webdriver.Chrome(options = opts)


driver.get("https://qavbox.github.io/demo/signup/")

driver.maximize_window()

wait = WebDriverWait(driver, 10)

name = wait.until(EC.presence_of_element_located((By.ID, 'username')))
name.send_keys("Jatin")

email = wait.until(EC.presence_of_element_located((By.ID, 'email')))
email.send_keys("Jatin@1234")

telephone = wait.until(EC.presence_of_element_located((By.ID, 'tel')))
telephone.send_keys("123456789")


profile = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@name='datafile']")))
# profile.click()
profile.send_keys(r"C:\Users\muska\Desktop\Problem_Statements_2.md")

gender = wait.until(EC.element_to_be_clickable((By.XPATH, "//select[@name='sgender']")))
gender_drop_down = Select(gender)
gender_drop_down.select_by_index(1)

experience = wait.until(EC.element_to_be_clickable((By.XPATH, "(//input[@name='experience'])[2]")))
experience.click()

skills = experience = wait.until(EC.element_to_be_clickable((By.XPATH, "(//input[@id='ip'])[2]")))
experience.click()

skills = experience = wait.until(EC.element_to_be_clickable((By.ID, "submit")))
experience.click()

driver.quit()
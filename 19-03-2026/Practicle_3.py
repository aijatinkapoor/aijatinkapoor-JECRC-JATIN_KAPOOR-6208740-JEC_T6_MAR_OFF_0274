from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from time import sleep

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver = webdriver.Chrome(options = opts)

driver.get("")

multi_drop = driver.find_element(By.XPATH, '//select')
select = Select(multi_drop)

if select.is_multiple():
    select.select_by_index(2)
    select.select_by_value('4')
    select.select_by_visible_text('movies', 'music')

sleep(5)
select.deselect_all()
select.deselect_by_index(3)

print(select.first_selected_option)
print(select.all_selected_options)

driver.quit()
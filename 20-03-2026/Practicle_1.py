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

driver.get('http://127.0.0.1:5500/20-03-2026/playlist.html')
sleep(2)

wait = WebDriverWait(driver, 6)
songs_list = driver.find_element(By.ID, 'songs')
select = Select(songs_list)

if select.is_multiple:
    select.select_by_index(2)
    select.select_by_visible_text('Chlorine')
    select.select_by_visible_text('House Of Gold')

print(i.text for i in select.all_selected_options)
print(i.text for i in select.options)

driver.find_element(By.XPATH, '//button[text()="Add to Playlist"]').click()

sleep(2)


driver.quit()
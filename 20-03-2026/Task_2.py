from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from time import sleep

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=opts)

driver.get('http://127.0.0.1:5500/20-03-2026/playlist.html')


artist = driver.find_elements(By.XPATH, "//optgroup[@label='One Direction']/option")
art_songs = [a.text for a in artist]

songs = driver.find_element(By.ID, 'songs')
select = Select(songs)

if select.is_multiple:
    for song in art_songs:
        
        select.select_by_visible_text(song)
        print(song)

driver.find_element(By.XPATH, '//button[text()="Add to Playlist"]').click()

sleep(2)
driver.quit()
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
import pandas as pd
import time


options = Options()
options.add_argument('--lang=id')
options.add_argument('accept-language-id-ID,id')

driver = webdriver.Firefox(options=options)

#  setting url maps yang ingin di scraping pada variable ini
maps_url_setting = 'https://www.google.com/maps/place/Mie+Gacoan+Transyogi+Cileungsi/@-6.4257978,106.9160167,12z/data=!4m10!1m2!2m1!1smie+gacoan!3m6!1s0x2e6995004f380f01:0x5090f7181a0a98b5!8m2!3d-6.4067506!4d106.9752425!15sCgptaWUgZ2Fjb2FuWgwiCm1pZSBnYWNvYW6SAQtub29kbGVfc2hvcJoBI0NoWkRTVWhOTUc5blMwVkpRMEZuU1VSZmNtTXRiR0pCRUFF4AEA-gEECAAQPg!16s%2Fg%2F11w2hnjnc9?entry=ttu&g_ep=EgoyMDI2MDUyMC4wIKXMDSoASAFQAw%3D%3D'
take_setting = 100 # set jumlah data yang ingin discraping

driver.get(maps_url_setting)
time.sleep(5)

try:
    nama_tempat = driver.find_element(By.CLASS_NAME, 'DUwDvf').text.strip()
except:
    nama_tempat = 'Unknown'


try:
    driver.find_element(By.XPATH, "//span[contains(text(), 'Ulasan lainnya') or contains(text(), 'More reviews')]/ancestor::button").click()
    time.sleep(3)
except:
    pass


reviews, seen = [], set()


while len(reviews) < take_setting:
    for c in driver.find_elements(By.CSS_SELECTOR, 'div.jftiEf'):
        user_el = c.find_elements(By.CLASS_NAME, 'd4r55')
        review_el = c.find_elements(By.CLASS_NAME, 'wiI7pd')
        rating_el = c.find_elements(By.CLASS_NAME, 'kvMYJc')

        if not review_el or not review_el[0].text.strip():
            continue

        user = user_el[0].text if user_el else 'Unknown'
        review = review_el[0].text.strip()
        rating = rating_el[0].get_attribute('aria-label').split()[0] if rating_el else 'Unknown'


        if (user, review) not in seen:
            seen.add((user, review))
            reviews.append({
                'nama_tempat': nama_tempat,
                'user': user,
                'review': review,
                'rating': rating
            })
    try:
        driver.execute_script("arguments[0].scrollIntoView();", driver.find_elements(By.CSS_SELECTOR, 'div.jftiEf')[-1])
    except:
        break
    time.sleep(2)

pd.DataFrame(reviews).to_csv('ulasan_gacoan.csv', index=False)
print(f'[INFO] {len(reviews)} ulasan Berhasil disimpan')
driver.quit()
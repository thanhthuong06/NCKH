from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep
# 1. Khai báo biến browser: trình duyệt
service = Service(ChromeDriverManager().install())
browser = webdriver.Chrome(service=service)
# 2. Mở thử 1 trang web
browser.get("https://www.facebook.com/?locale=vi_VN")
# 2a. Điền thông tin vào ô user và pass
txtUser = browser.find_element(By.ID, "email")
txtUser.send_keys("linhthuong251206@gmail.com")
txtPass = browser.find_element(By.ID, "pass")
txtPass.send_keys("Nckh@2025")
# 2b. submit form
txtPass.send_keys(Keys.ENTER)
# 3. Dừng chương trình 10s
sleep(10)
# Đóng trình duyệt
browser.close()

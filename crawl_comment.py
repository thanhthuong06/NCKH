from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from time import sleep
import csv
# 1. Khai báo browser
service = Service(ChromeDriverManager().install())
browser = webdriver.Chrome(service=service)
# 2. Mở url của post
browser.get("https://www.facebook.com/thuongmaiuniversity/posts/pfbid02Z8ygNg9zYPTrYvSCKKdNjZKDmCqGdDkFR1LpQgpjVoLpznCSSiMcJCWBrVHtru6bl")

# 2a. Click menu "Phù hợp nhất" chọn tất cả bình luận để thấy bình luận
sleep(1)
menu = browser.find_element(By.XPATH, "//span[contains(text(), 'Most relevant')]")
menu.click()
# Chọn "Tất cả bình luận"
all_comments = browser.find_element(By.XPATH, "//span[contains(text(), 'All comments')]")
all_comments.click()

#  2b. Tìm tất cả cmt và ghi ra màn hình hoặc file
sleep(15)
comments = browser.find_elements(By.XPATH,"//div[@role='article']//span[@dir='auto']")

# Lưu cmt
with open("comments.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    for c in comments:
        text = c.text.strip()
        if text:  # tránh comment trống
            writer.writerow([text])
print("✅ Đã lưu", len(comments), "bình luận vào file comments.csv")
browser.quit()

import time
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AccountHandler:
    def auto_login(self, driver, email, password):
        try:
            # 1. Truy cập thẳng trang login bằng email
            driver.get("https://tiktok.com")
            wait = WebDriverWait(driver, 15)
            
            # 2. Điền Email
            user_input = wait.until(EC.presence_of_element_located((By.NAME, 'username')))
            user_input.send_keys(email)
            time.sleep(1)
            
            # 3. Điền Password
            pass_input = driver.find_element(By.XPATH, "//input[@type='password']")
            pass_input.send_keys(password)
            
            print(f"[*] Đã điền xong {email}. BÂY GIỜ BẠN HÃY:")
            print("1. Nhấn Login trên trình duyệt.")
            print("2. Giải Captcha (nếu có).")
            print("3. Chờ đợi tool tự nhận diện khi đăng nhập thành công...")

            # 4. Kiểm tra xem đã login thành công chưa
            # Chúng ta sẽ đợi cho đến khi nút "Upload" (Tải lên) xuất hiện - dấu hiệu đã vào trong
            while True:
                try:
                    # Kiểm tra sự xuất hiện của nút Upload (data-e2e='upload-icon')
                    # hoặc kiểm tra xem URL không còn chứa chữ 'login'
                    if "login" not in driver.current_url:
                        # Đợi thêm một chút để avatar hoặc feed hiện ra
                        time.sleep(2)
                        print("[+] Đăng nhập thành công! Bắt đầu chạy tool nuôi...")
                        return True
                except:
                    pass
                time.sleep(2) # Cứ mỗi 2s kiểm tra lại 1 lần
                
        except Exception as e:
            print(f"Lỗi: {e}")
            return False

    def farm_tiktok(self, driver):
        # Code nuôi giữ nguyên như cũ, bắt đầu lướt...
        print("[*] Đang bắt đầu lướt video...")
        driver.get("https://tiktok.com")
        # ... (phần code lướt video của bạn)

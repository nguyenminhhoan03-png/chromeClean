import undetected_chromedriver as uc
from selenium_stealth import stealth
import os
import threading
import time
import random

browser_lock = threading.Lock()

class BrowserEngine:
    def create_driver(self, proxy_str=None, profile_name="default"):
        with browser_lock:
            options = uc.ChromeOptions()
            
            # 1. Cấu hình Profile
            profile_path = os.path.join(os.getcwd(), "profiles", profile_name)
            os.makedirs(profile_path, exist_ok=True)
            options.add_argument(f'--user-data-dir={profile_path}')
            
            # 2. Xử lý Proxy (Giữ nguyên logic "ăn" chắc chắn của bạn)
            if proxy_str and len(proxy_str.split(':')) == 4:
                ip, port, user, pw = proxy_str.split(':')
                # Nạp proxy server
                options.add_argument(f'--proxy-server=http://{ip}:{port}')
                # Tạo extension tự động điền User/Pass
                ext_path = self.create_proxy_auth_extension(ip, port, user, pw, profile_name)
                options.add_argument(f'--load-extension={ext_path}')
                print(f"[OK] Luồng {profile_name} nạp Proxy: {ip}")

            # 3. Chuyển sang giao diện DESKTOP (Fix lỗi thao tác khó trên mobile)
            width, height = 1280, 720
            options.add_argument(f"--window-size={width},{height}")
            # Dùng User-Agent Windows sạch
            options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36')
            
            # Ẩn dấu vết bot
            options.add_argument("--disable-blink-features=AutomationControlled")

            try:
                # Khởi tạo driver với version 147 của máy bạn
                driver = uc.Chrome(options=options, version_main=147, use_subprocess=True)
                driver.set_window_size(width, height)
            except Exception as e:
                print(f"[!] Lỗi: {e}")
                return None
            time.sleep(2)

        # 4. Stealth cấu hình Win32 (Khớp với giao diện Desktop)
        stealth(driver,
            languages=["vi-VN", "vi", "en-US", "en"],
            vendor="Google Inc.",
            platform="Win32",
            webgl_vendor="Intel Inc.",
            renderer="Intel(R) UHD Graphics 620",
            fix_hairline=True,
        )
        return driver

    def create_proxy_auth_extension(self, ip, port, user, pw, profile_name):
        """Giữ nguyên hàm tạo extension fix proxy của bạn"""
        ext_dir = os.path.join(os.getcwd(), 'data', f'proxy_ext_{profile_name}')
        os.makedirs(ext_dir, exist_ok=True)
        manifest_json = '{"version":"1.0.0","manifest_version":2,"name":"Proxy Auth","permissions":["proxy","tabs","unlimitedStorage","storage","<all_urls>","webRequest","webRequestBlocking"],"background":{"scripts":["background.js"]}}'
        background_js = f"""
        var config = {{ mode: "fixed_servers", rules: {{ singleProxy: {{ scheme: "http", host: "{ip}", port: parseInt({port}) }}, bypassList: ["localhost"] }} }};
        chrome.proxy.settings.set({{value: config, scope: "regular"}}, function() {{}});
        chrome.webRequest.onAuthRequired.addListener(function(details) {{ return {{ authCredentials: {{ username: "{user}", password: "{pw}" }} }}; }}, {{urls: ["<all_urls>"]}}, ["blocking"]);
        """
        with open(os.path.join(ext_dir, "manifest.json"), "w", encoding='utf-8') as f: 
            f.write(manifest_json)
        with open(os.path.join(ext_dir, "background.js"), "w", encoding='utf-8') as f: 
            f.write(background_js)
        return os.path.abspath(ext_dir)

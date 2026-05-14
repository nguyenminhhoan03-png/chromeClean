import sys, threading, time, os
from PyQt6.QtWidgets import QApplication
from gui_manager import TikTokGui
from browser_engine import BrowserEngine
from account_handler import AccountHandler

class MainApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.gui = TikTokGui(self.run_process)
        self.engine = BrowserEngine()
        self.handler = AccountHandler()

    def load_data(self, filename):
        path = os.path.join('data', filename)
        if not os.path.exists(path): return []
        with open(path, 'r') as f: return [l.strip() for l in f if l.strip()]

    def task(self, index, proxy, mode, account_info=None):
        profile_name = account_info.split('|')[0] if account_info else f"reg_profile_{index}"
        driver = self.engine.create_driver(proxy_str=proxy, profile_name=profile_name)
        
        if not driver: return

        if mode == "Reg tài khoản mới":
            driver.get("https://tiktok.com")
        else:
            # Chế độ nuôi
            email, password = account_info.split('|')
            if self.handler.auto_login(driver, email, password):
                self.handler.farm_tiktok(driver)

        while True: time.sleep(10)

    def run_process(self):
        mode = self.gui.mode_select.currentText()
        num_threads = int(self.gui.txt_threads.text())
        proxies = self.load_data('proxy.txt')
        accounts = self.load_data('account.txt') if mode != "Reg tài khoản mới" else []

        for i in range(num_threads):
            current_proxy = proxies[i % len(proxies)] if proxies else None
            current_acc = accounts[i] if i < len(accounts) else None
            
            t = threading.Thread(target=self.task, args=(i+1, current_proxy, mode, current_acc))
            t.daemon = True
            t.start()
            time.sleep(5)

    def run(self):
        self.gui.show()
        sys.exit(self.app.exec())

if __name__ == "__main__":
    main = MainApp(); main.run()

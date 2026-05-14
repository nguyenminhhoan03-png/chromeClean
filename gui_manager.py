from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit, QComboBox

class TikTokGui(QWidget):
    def __init__(self, start_callback):
        super().__init__()
        self.start_callback = start_callback
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        # Chọn chế độ
        layout.addWidget(QLabel("Chọn chế độ hoạt động:"))
        self.mode_select = QComboBox()
        self.mode_select.addItems(["Reg tài khoản mới", "Nuôi tài khoản (Login & Surf)"])
        layout.addWidget(self.mode_select)

        layout.addWidget(QLabel("Số lượng trình duyệt muốn mở:"))
        self.txt_threads = QLineEdit("1")
        layout.addWidget(self.txt_threads)

        self.btn_start = QPushButton("BẮT ĐẦU CHẠY")
        self.btn_start.setMinimumHeight(50)
        self.btn_start.setStyleSheet("background-color: #007acc; color: white; font-weight: bold; border-radius: 5px;")
        self.btn_start.clicked.connect(self.start_callback)
        layout.addWidget(self.btn_start)

        self.setLayout(layout)
        self.setWindowTitle('TikTok Multi-Pro: Reg & Farm')
        self.resize(350, 250)
        self.setStyleSheet("QWidget { background-color: #252526; color: white; } QLineEdit, QComboBox { padding: 5px; color: black; }")

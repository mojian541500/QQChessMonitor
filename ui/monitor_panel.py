from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtCore import QTimer, Qt
from core.window_capture import get_window_handle, capture_window
from core.piece_recognizer import load_templates, match_piece
from config import GAME_WINDOW_TITLE, CAPTURE_INTERVAL

class MonitorPanel(QWidget):
    """监控面板类"""
    def __init__(self):
        super().__init__()
        self.hwnd = None
        self.templates = load_templates()
        self.timer = QTimer()
        self._init_ui()

    def _init_ui(self):
        """初始化监控界面"""
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        # 状态标签
        self.status_label = QLabel("📌 未连接到游戏窗口")
        self.status_label.setStyleSheet("font-size: 16px; margin: 20px;")
        layout.addWidget(self.status_label, alignment=Qt.AlignCenter)

        # 识别结果标签
        self.result_label = QLabel("识别结果：无")
        self.result_label.setStyleSheet("font-size: 14px; margin: 10px;")
        layout.addWidget(self.result_label, alignment=Qt.AlignCenter)

        # 按钮布局
        btn_layout = QHBoxLayout()
        self.start_btn = QPushButton("▶️ 开始监控")
        self.stop_btn = QPushButton("⏹️ 停止监控")
        self.stop_btn.setEnabled(False)

        self.start_btn.clicked.connect(self.start_monitor)
        self.stop_btn.clicked.connect(self.stop_monitor)

        btn_layout.addWidget(self.start_btn)
        btn_layout.addWidget(self.stop_btn)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

    def start_monitor(self):
        """启动监控"""
        self.hwnd = get_window_handle(GAME_WINDOW_TITLE)
        if self.hwnd:
            self.status_label.setText("✅ 已连接游戏窗口，正在监控...")
            self.start_btn.setEnabled(False)
            self.stop_btn.setEnabled(True)
            # 启动定时器
            self.timer.timeout.connect(self.capture_and_analyze)
            self.timer.start(CAPTURE_INTERVAL)
        else:
            self.status_label.setText("❌ 未找到游戏窗口，请先启动QQ四国军棋")

    def stop_monitor(self):
        """停止监控"""
        self.timer.stop()
        self.status_label.setText("📌 监控已停止")
        self.result_label.setText("识别结果：无")
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)

    def capture_and_analyze(self):
        """捕获图像并分析"""
        img = capture_window(self.hwnd)
        # 截取棋盘中心区域的棋子（示例，需根据实际棋盘调整坐标）
        piece_img = img[200:250, 200:250]
        # 识别棋子
        piece_name = match_piece(piece_img, self.templates)
        self.result_label.setText(f"识别结果：{piece_name}")
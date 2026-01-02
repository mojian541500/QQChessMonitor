from PyQt5.QtWidgets import QMainWindow, QTabWidget, QWidget, QVBoxLayout
from ui.monitor_panel import MonitorPanel
from ui.battle_report import BattleReport

class MainWindow(QMainWindow):
    """主窗口类"""
    def __init__(self):
        super().__init__()
        self._init_ui()

    def _init_ui(self):
        """初始化主界面"""
        self.setWindowTitle("🎯 QQ四国军棋实时监控分析工具 v1.0")
        self.setGeometry(100, 100, 1200, 800)

        # 创建标签页
        tab_widget = QTabWidget()
        self.monitor_panel = MonitorPanel()
        self.battle_report = BattleReport()

        tab_widget.addTab(self.monitor_panel, "🔍 监控面板")
        tab_widget.addTab(self.battle_report, "📈 战损报表")

        # 设置中心部件
        central_widget = QWidget()
        central_layout = QVBoxLayout(central_widget)
        central_layout.addWidget(tab_widget)
        self.setCentralWidget(central_widget)
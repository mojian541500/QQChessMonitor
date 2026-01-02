from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QHeaderView
from PyQt5.QtCore import Qt

class BattleReport(QWidget):
    """战损报表类"""
    def __init__(self):
        super().__init__()
        self._init_ui()

    def _init_ui(self):
        """初始化报表界面"""
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignTop)

        # 战损表格
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["♟️ 棋子", "📍 位置", "⏱️ 时间"])
        # 自适应列宽
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)

        self.setLayout(layout)

    def update_report(self, casualties):
        """更新战损报表"""
        self.table.setRowCount(len(casualties))
        for row, c in enumerate(casualties):
            self.table.setItem(row, 0, QTableWidgetItem(c["piece"]))
            self.table.setItem(row, 1, QTableWidgetItem(str(c["pos"])))
            self.table.setItem(row, 2, QTableWidgetItem(c["time"]))
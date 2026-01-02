class BattleAnalyzer:
    """战损分析核心类"""
    def __init__(self):
        self.initial_board = {}  # 初始棋盘棋子分布
        self.current_board = {}  # 当前棋盘棋子分布
        self.casualties = []     # 战损记录

    def set_initial_board(self, board):
        """初始化棋盘数据"""
        self.initial_board = board.copy()
        self.current_board = board.copy()
        self.casualties = []
        print(f"✅ 初始化棋盘，棋子总数: {len(board)}")

    def update_board(self, new_board):
        """对比新棋盘，更新战损记录"""
        for pos, piece in self.current_board.items():
            if pos not in new_board or new_board[pos] == "未知":
                self.casualties.append({
                    "pos": pos,
                    "piece": piece,
                    "time": self._get_time()
                })
        self.current_board = new_board.copy()

    def _get_time(self):
        """获取当前时间"""
        import datetime
        return datetime.datetime.now().strftime("%H:%M:%S")

    def get_casualties_report(self):
        """获取战损报表"""
        return self.casualties
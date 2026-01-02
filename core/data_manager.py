class TacticsEngine:
    """战术分析引擎"""
    def __init__(self):
        self.move_history = []  # 走子历史记录

    def add_move(self, from_pos, to_pos, piece):
        """添加走子记录"""
        self.move_history.append({
            "from": from_pos,
            "to": to_pos,
            "piece": piece,
            "time": self._get_time()
        })

    def analyze_tactics(self):
        """简单战术分析"""
        if len(self.move_history) < 3:
            return "📊 数据不足，无法分析战术"
        
        # 统计高等级棋子（司令、军长、师长）移动次数
        high_level_pieces = ["司令", "军长", "师长"]
        high_level_moves = 0
        for move in self.move_history:
            if any(piece in move["piece"] for piece in high_level_pieces):
                high_level_moves += 1
        
        if high_level_moves / len(self.move_history) > 0.5:
            return "📊 对手偏好使用高等级棋子，进攻性强"
        else:
            return "📊 对手偏好使用中低等级棋子，偏向防守"

    def _get_time(self):
        import datetime
        return datetime.datetime.now().strftime("%H:%M:%S")
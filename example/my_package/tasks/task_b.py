"""
任务B - 另一个任务类
"""

class TaskB:
    """任务B：处理乘法"""

    def __init__(self, config):
        self.name = "TaskB"
        self.config = config

    def run(self, a, b):
        return a * b


class TaskBConfig:
    """任务B的配置"""
    def __init__(self):
        self.description = "这是一个乘法任务"
        self.default_values = [3, 4]

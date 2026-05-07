"""
任务A - 一个简单的任务类
"""

class TaskA:
    """任务A：处理加法"""

    def __init__(self, config):
        self.name = "TaskA"
        self.config = config

    def run(self, a, b):
        return a + b


class TaskAConfig:
    """任务A的配置"""
    def __init__(self):
        self.description = "这是一个加法任务"
        self.default_values = [1, 2]

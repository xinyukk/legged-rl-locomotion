"""
简单的任务注册器
模仿 legged_gym 的 task_registry
"""

class TaskRegistry:
    """任务注册表 - 存储所有可用的任务"""

    def __init__(self):
        self._tasks = {}  # 任务名称 -> (任务类, 配置)

    def register(self, name, task_class, config):
        """注册一个新任务"""
        self._tasks[name] = {
            'class': task_class,
            'config': config
        }
        print(f"  ✅ 已注册任务: {name}")

    def get_task(self, name):
        """获取已注册的任务"""
        if name not in self._tasks:
            raise ValueError(f"任务 '{name}' 未注册！可用任务: {list(self._tasks.keys())}")
        task_info = self._tasks[name]
        return task_info['class'], task_info['config']

    def list_tasks(self):
        """列出所有已注册的任务"""
        return list(self._tasks.keys())


# 全局唯一的注册器实例
task_registry = TaskRegistry()

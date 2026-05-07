"""
任务模块初始化文件

关键点：
1. 当这个模块被导入时，所有代码会自动执行
2. 这会触发任务注册到 task_registry 中
3. 这就是为什么 train.py 需要 import 这个模块的原因
"""

print("=" * 60)
print("📦 tasks/__init__.py 开始执行...")
print("=" * 60)

# 步骤1: 导入任务类
from my_package.tasks.task_a import TaskA, TaskAConfig
from my_package.tasks.task_b import TaskB, TaskBConfig

# 步骤2: 导入注册器
from my_package.registry import task_registry

# 步骤3: 注册所有任务（模块导入时自动执行！）
print("\n🔧 开始注册任务...")
task_registry.register("task_a", TaskA, TaskAConfig())
task_registry.register("task_b", TaskB, TaskBConfig())

print("\n✅ 所有任务注册完成！")
print(f"📋 当前已注册的任务: {task_registry.list_tasks()}")
print("=" * 60)

# 步骤4: 定义 __all__（可选，但推荐）
# 这控制了 "from my_package.tasks import *" 会导入什么
__all__ = ['TaskA', 'TaskB', 'TaskAConfig', 'TaskBConfig', 'task_registry']

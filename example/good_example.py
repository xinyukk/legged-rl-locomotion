"""
✅ 规范的写法

改进：
1. 使用 "import my_package.tasks" 代替 "from ... import *"
2. 意图明确：导入模块以触发初始化
3. 不污染命名空间
"""

import my_package.tasks  # ✅ 明确：导入模块触发注册
from my_package.registry import task_registry


def main():
    print("\n" + "="*60)
    print("✅ 规范写法示例")
    print("="*60)

    # 使用注册器获取任务
    TaskClass, config = task_registry.get_task("task_a")
    task = TaskClass(config)

    print(f"\n📝 任务描述: {config.description}")
    print(f"🔢 运行任务: {task.run(5, 3)}")

    print("\n💡 这个写法的优点：")
    print("   - import my_package.tasks 意图明确")
    print("   - 一看就知道是让 tasks 模块初始化")
    print("   - 不污染命名空间")
    print("   - 代码更清晰！")


if __name__ == "__main__":
    main()

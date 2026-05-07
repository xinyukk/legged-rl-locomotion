"""
❌ 不规范的写法（原项目的方式）

问题：
1. 使用 import * 污染命名空间
2. 不清楚为什么需要这行代码
3. 从代码看不出真正目的是触发注册
"""

from my_package.tasks import *  # 😕 为什么要用 *？不明确
from my_package.registry import task_registry


def main():
    print("\n" + "="*60)
    print("❌ 不规范写法示例")
    print("="*60)

    # 使用注册器获取任务
    TaskClass, config = task_registry.get_task("task_a")
    task = TaskClass(config)

    print(f"\n📝 任务描述: {config.description}")
    print(f"🔢 运行任务: {task.run(5, 3)}")

    print("\n💡 这个写法的问题：")
    print("   - from my_package.tasks import * 看起来像是要导入类")
    print("   - 但实际上从未直接使用导入的类")
    print("   - 真正的目的是触发 tasks/__init__.py 的注册代码")
    print("   - 不容易理解！")


if __name__ == "__main__":
    main()

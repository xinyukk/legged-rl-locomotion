"""
✅✅ 最佳实践写法

改进：
1. 使用显式的注册函数
2. 完全控制何时注册
3. 代码意图最清晰
"""

from my_package.registry import task_registry
from my_package.tasks.task_a import TaskA, TaskAConfig
from my_package.tasks.task_b import TaskB, TaskBConfig


def register_all_tasks():
    """显式注册所有任务"""
    print("\n" + "="*60)
    print("🔧 手动注册所有任务...")
    print("="*60)

    task_registry.register("task_a", TaskA, TaskAConfig())
    task_registry.register("task_b", TaskB, TaskBConfig())

    print(f"✅ 注册完成！可用任务: {task_registry.list_tasks()}")
    print("="*60 + "\n")


def main():
    print("\n" + "="*60)
    print("✅✅ 最佳实践示例")
    print("="*60)

    # 显式调用注册函数
    register_all_tasks()

    # 使用注册器获取任务
    TaskClass, config = task_registry.get_task("task_a")
    task = TaskClass(config)

    print(f"\n📝 任务描述: {config.description}")
    print(f"🔢 运行任务: {task.run(5, 3)}")

    print("\n💡 这个写法的优点：")
    print("   - register_all_tasks() 函数名清晰表达意图")
    print("   - 完全控制注册时机")
    print("   - 不依赖隐式的模块导入副作用")
    print("   - 代码最容易理解和维护！")


if __name__ == "__main__":
    main()

"""
演示：import 时 __init__.py 的执行机制
"""

print("=" * 60)
print("🔍 演示 __init__.py 的执行时机")
print("=" * 60)

print("\n📍 第一次导入 my_package.tasks...")
import my_package.tasks  # 第一次导入

print("\n📍 第二次导入 my_package.tasks...")
import my_package.tasks  # 第二次导入（不会重复执行）

print("\n📍 第三次导入 my_package.tasks...")
import my_package.tasks  # 第三次导入（不会重复执行）

print("\n" + "=" * 60)
print("💡 关键观察：")
print("   - '📦 tasks/__init__.py 开始执行' 只出现一次")
print("   - 这是因为 Python 有模块缓存机制")
print("   - 第一次导入后，模块就被缓存了")
print("=" * 60)

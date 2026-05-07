# Python 模块导入与注册机制示例

这个示例演示了 `from module import *` 如何通过触发模块初始化来完成注册。

## 目录结构

```
example/
├── README.md           # 本文件
├── bad_example.py      # ❌ 不规范的写法（原项目的方式）
├── good_example.py     # ✅ 规范的写法
├── best_example.py     # ✅✅ 最佳实践写法
└── my_package/
    ├── __init__.py     # 包初始化文件
    ├── registry.py     # 简单的注册器实现
    └── tasks/
        ├── __init__.py # 触发注册的地方
        ├── task_a.py   # 任务A
        └── task_b.py   # 任务B
```

## 运行示例

```bash
# 不规范写法
python bad_example.py

# 规范写法
python good_example.py

# 最佳实践
python best_example.py
```

# pairwise-image-gen-task-queue

## 领域

应用开发

## 主题

生成任务队列取消与终态

## 说明

任务按取消传播、进度按状态机终态、结果按请求标识。

## 目录

- `ai/__init__.py`
- `ai/imggenq.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_imggenq.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。

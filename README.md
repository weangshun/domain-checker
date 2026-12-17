# domain-checker

检查自己的几个站点到底能不能打开。每个站连测 3 次——测一次通过，不叫没问题。

## 用法

```bash
python3 check.py                      # 测默认的三个站
python3 check.py example.com a.com    # 测指定的站
```

输出每个站的 HTTP 状态码（或失败原因，如连接被重置、超时）。
全部正常退出码为 0，有任何一个不正常退出码为 1，可以挂到 cron 里做监控。

只用 Python 标准库，不需要安装依赖。

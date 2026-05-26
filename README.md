# Banker Algorithm API Service

## 项目基本信息

学生姓名：刘骏鸣  
学号：20241204884  
课程名称：操作系统  
考核题目：AI 助教的银行家算法模拟系统  
实现版本：API 服务演示版

## 项目概述

本项目使用 Python 标准库实现一个轻量级 HTTP 服务，将银行家算法安全性检测封装为接口。程序既可以通过命令行直接输出演示结果，也可以启动本地服务，通过浏览器访问接口查看 JSON 格式结果。

API 版本适合展示算法模块的可复用性。前端页面、测试工具或其他程序都可以通过接口提交资源状态并获得安全性检测结果。

## 功能清单

- 提供内置演示案例
- 计算 Need 矩阵
- 判断系统安全状态
- 返回安全序列
- 返回 blocked 进程列表
- 返回 trace 执行轨迹
- 支持 `GET /demo`
- 支持 `POST /check`

## 项目目录

```text
项目/
├─ src/
│  └─ api_banker_service/
│     ├─ server.py
│     ├─ schemas.py
│     ├─ banker_service.py
│     └─ llm_explainer.py
├─ data/
│  └─ example_state.json
├─ PROMPTS.md
├─ TEST_PLAN.md
└─ 报告数据填写参考.md
```

## 快速运行

进入项目目录：

```powershell
cd "E:\0526代写\刘骏鸣20241204884\项目"
```

命令行查看演示结果：

```powershell
python ".\src\api_banker_service\server.py" --demo
```

启动本地服务：

```powershell
python ".\src\api_banker_service\server.py" --port 8000
```

浏览器访问：

```text
http://127.0.0.1:8000/demo
```

停止服务时，在终端按 `Ctrl+C`。

## 示例结果

内置演示案例的安全序列为：

```text
P1 -> P3 -> P0 -> P2
```

接口返回结果中包含 `safe`、`sequence`、`blocked`、`need` 和 `trace` 字段。其中 `trace` 字段可以作为 AI 助教解释算法过程的输入。

## AI 助教部分

项目中的 `PROMPTS.md` 提供算法解释器和死锁诊断顾问提示词。将接口返回的 trace 字段粘贴到提示词中，可以生成每轮资源比较和进程执行原因的自然语言说明。

---
name: tg-job-filter
description: "规划、实现、审查、测试或运行这个 Telegram 个人账号消息筛选项目，用于发现远程前端工作机会。适用于涉及 Telegram 群/频道监听、`远程`/`前端`/`ai前端` 关键词过滤、Saved Messages 推送、SQLite 去重元数据、Telegram session/消息隐私边界，或维护本仓库 Agent 责任文件的任务。"
---

# TG Job Filter

## 核心工作流

处理本项目任务时，先判断请求属于哪一类：

1. 产品变更：调整筛选关键词、排除词、匹配严格度或推送价值判断。
2. 架构变更：调整模块边界、数据流、存储策略或通知渠道。
3. 实现变更：修改 Python 代码、配置示例或测试。
4. 测试变更：新增样例消息、回归测试或手动验证步骤。
5. 运行变更：更新安装、运行、`.env`、session 或故障排查说明。
6. 安全隐私变更：涉及凭据、session 文件、日志、消息落盘、AI 调用或第三方推送渠道。

编辑前先阅读 `.agents/` 下对应的责任文件。

## 不可破坏的规则

- 默认使用 Telegram 个人账号监听，除非用户明确要求 Bot 方案。
- 命中消息正文推送到 Telegram Saved Messages 或配置中的 Telegram 目标会话。
- SQLite 只保存去重元数据：`chat_id`、`message_id`、`processed_at`。
- 不要把完整消息正文、附件、API 凭据、session 文件或群成员数据写入 SQLite。
- 过滤规则必须保留在 `config.yaml` 里可配置，不要把业务关键词硬编码进 listener。
- 未经用户明确同意，不要增加 AI 判断、OCR、语音解析或非 Telegram 推送渠道。

## 当前业务规则

命中关键词：

- `远程`
- `前端`
- `ai前端`

排除关键词：

- `成人视频`

匹配规则：

- 文本包含任意命中关键词。
- 文本不包含任何排除关键词。

## 代码地图

- `src/config.py`：读取 `config.yaml` 和环境变量相关设置。
- `src/listener.py`：接收 Telegram 消息并串联处理流程。
- `src/filter.py`：返回是否命中以及命中的关键词。
- `src/storage.py`：用 SQLite 去重，只保存元数据。
- `src/notifier.py`：格式化并发送 Telegram 通知。
- `src/main.py`：组装配置、客户端、存储、过滤器、监听器和通知器。

## 验证

代码修改后运行：

```bash
python -m pytest
```

必须保持的最低行为：

- `远程前端岗位招聘` 应命中。
- `ai前端 远程机会` 应命中。
- `普通后端招聘` 不应命中。
- `前端 成人视频` 不应命中。
- 同一个 `chat_id + message_id` 重复处理时不能重复通知。
- 通知文本包含来源、命中关键词、可用时的原消息链接、原文。

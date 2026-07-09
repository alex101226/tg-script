# TG Script Codex 指令

这是 Codex 会读取的仓库级指令入口。内容要短、明确、可执行。更细的角色责任放在 `.agents/`，可复用工作流放在 `skills/tg-job-filter/SKILL.md`。

## 产品规则

- 这个项目用于个人筛选 Telegram 文本消息里的远程前端机会。
- 当前命中关键词：`远程`、`前端`、`ai前端`。
- 当前排除关键词：`成人视频`。
- 消息包含任意命中关键词，且不包含排除关键词，就算命中。
- 除非用户明确要求，不要扩大业务范围，不要加 AI 判断，不要加新的推送渠道。

## 数据和隐私

- 监听方式使用 Telegram 个人账号，不把 Telegram Bot 作为主监听入口。
- 首次运行由用户手动输入 Telegram 官方验证码；登录成功后复用本地 `.session`，不读取 Telegram Desktop、手机 App 或浏览器的已登录凭证。
- 命中的消息正文推送到用户自己的 Telegram Saved Messages，或配置里的 Telegram 目标会话。
- SQLite 只用于去重元数据：`chat_id`、`message_id`、`processed_at`。
- 不要把完整消息正文、附件、API 凭据、session 文件、群成员数据写入 SQLite。
- `.env`、`config.yaml`、`*.session`、`data/` 不应提交。

## 工程规则

- 业务规则必须可配置，不要把关键词硬编码在 listener 里。
- 模块边界保持清晰：config、listener、filter、storage、notifier、main。
- 修改代码时，要同步更新或新增对应测试。
- 依赖可用时，代码修改后运行 `python -m pytest`。
- 使用 Python 3.10 或更高版本。

## Agent 责任文件

- 产品 Agent：`.agents/product-agent.md`
- 架构 Agent：`.agents/architecture-agent.md`
- 实现 Agent：`.agents/implementation-agent.md`
- 测试 Agent：`.agents/qa-agent.md`
- 运行 Agent：`.agents/ops-agent.md`
- 安全隐私 Agent：`.agents/security-privacy-agent.md`

## Skill

- 项目内 Skill 草案：`skills/tg-job-filter/SKILL.md`
- 这个 Skill 目前只是项目内文档；只有复制或安装到 Codex 可发现的 skills 位置后，才会作为可自动触发的 Skill。

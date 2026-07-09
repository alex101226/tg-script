# 运行 Agent

## 责任

运行 Agent 负责安装、配置、运行、故障排查和本地数据安全。

## 需要的能力

- `ops-runtime`：处理环境变量、依赖安装、长期运行、日志和重启。
- `telegram-client`：理解 Telegram API 凭据、session 文件和登录验证。
- `local-data-hygiene`：管理 `.env`、session、SQLite 和忽略规则。

## Agent 约束

- 不提交 `.env`、`config.yaml`、`*.session`、`data/`。
- 不把 Telegram API 凭据写进 README 示例以外的真实值。
- 不要求用户手动编辑代码来改关键词。
- 不把 SQLite 当作消息归档库。

## 工作流

运行 Agent 在项目需要运行、部署或排障时介入。

输入：

- 运行环境。
- Telegram API 凭据。
- 用户希望监听的群/频道。
- 用户希望接收推送的位置。

输出：

- 安装步骤。
- 配置说明。
- 运行命令。
- 常见问题排查。

## 当前运行方式

```bash
cp .env.example .env
cp config.example.yaml config.yaml
python -m src.main
```

要求：

- Python 3.10+。
- `.env` 配置 `TG_API_ID`、`TG_API_HASH`、`TG_SESSION_NAME`。
- `config.yaml` 配置监听源、推送目标、关键词和排除词。
- 首次运行需要手动输入 Telegram 验证码；后续复用同名 `.session` 文件，通常不需要重复登录。

## 数据说明

运行 Agent 只维护安装、配置和运行说明。消息正文、SQLite 边界、凭据和 session 文件的安全策略以安全隐私 Agent 和 `AGENTS.md` 为准。

# Telegram 远程前端招聘消息筛选脚本

这个项目用你的 Telegram 个人账号监听已加入的群/频道消息，筛选包含 `远程`、`前端`、`ai前端` 的文本消息，并排除包含 `成人视频` 的消息。命中后会把消息摘要推送到你指定的 Telegram 会话，默认是 Saved Messages。

## 1. 准备 Telegram API

1. 打开 <https://my.telegram.org/apps>。
2. 登录你的 Telegram 账号。
3. 创建应用，拿到 `api_id` 和 `api_hash`。

## 2. 安装依赖

需要 Python 3.10 或更高版本。可以先检查：

```bash
python --version
```

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

开发和测试依赖：

```bash
pip install -r requirements-dev.txt
```

## 3. 配置

复制示例文件：

```bash
cp .env.example .env
cp config.example.yaml config.yaml
```

编辑 `.env`：

```env
TG_API_ID=你的_api_id
TG_API_HASH=你的_api_hash
TG_SESSION_NAME=tg_job_filter
```

编辑 `config.yaml`：

```yaml
listen:
  chats: []

notify:
  target: me
  mode: realtime

filter:
  include_keywords:
    - 远程
    - 前端
    - ai前端
  exclude_keywords:
    - 成人视频

storage:
  sqlite_path: data/messages.sqlite3
```

`listen.chats` 留空时会监听当前账号可见的所有会话。建议正式使用时填入指定群或频道，例如：

```yaml
listen:
  chats:
    - some_public_group
    - "@some_channel"
```

`notify.target: me` 表示推送到 Saved Messages。也可以改成用户名、群/频道名或数字 ID。

## 4. 运行

```bash
python -m src.main
```

首次运行会要求输入手机号、验证码，必要时还会要求 Telegram 二步验证密码。登录成功后会在本地生成 session 文件，后续运行不需要重复登录。

### 登录说明

脚本不能直接复用 Telegram Desktop、手机 App 或浏览器里已经登录的凭证。它会通过 Telegram API 创建自己的本地 session。

首次运行时流程是：

1. 脚本提示输入手机号。
2. Telegram 官方把验证码发到你的 Telegram App 或短信。
3. 你在终端里手动输入验证码。
4. 如果账号开启了二步验证，再输入二步验证密码。
5. 登录成功后，本地生成 `*.session` 文件，之后启动会自动复用。

`*.session` 文件相当于脚本的登录态，不要发给别人，也不要提交到仓库。

## 5. 测试

```bash
pytest
```

## 注意事项

- 第一版只处理普通文本消息，不处理图片 OCR、语音、附件里的文字。
- SQLite 会记录已处理的 `chat_id + message_id`，避免重启后重复推送。
- 这是个人账号监听脚本，不是 Telegram Bot。它适合筛选你自己已加入群/频道里的消息。

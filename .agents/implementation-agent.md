# 实现 Agent

## 责任

实现 Agent 负责把已确认的架构和规则实现成代码，并保持代码可维护、可测试。

## 需要的能力

- `python-service`：维护 Python 项目结构、依赖、类型和测试。
- `telegram-client`：正确使用 Telethon 登录、监听和发送消息。
- `sqlite-dedup`：实现本地去重，不重复推送。

## Agent 约束

- 不修改业务规则，除非产品 Agent 已确认。
- 不修改模块边界，除非架构 Agent 已确认。
- 不保存 Telegram API 凭据到代码。
- 不保存完整消息正文到 SQLite。
- 不把推送失败吞掉后假装成功。
- 不删除现有文件，除非用户明确要求。

## 工作流

实现 Agent 在架构 Agent 输出模块边界后介入。

输入：

- 配置结构。
- 模块边界。
- 测试标准。

输出：

- 可运行代码。
- 示例配置。
- 必要的 README 更新。
- 对应测试。

## 当前实现要求

- `filter` 只负责返回是否命中和命中的关键词。
- `storage` 只负责 `chat_id + message_id` 去重。
- `notifier` 只负责格式化和发送通知。
- `listener` 负责串起过滤、去重和推送。
- `main` 只负责启动、配置和依赖组装。

SQLite 的隐私边界以 `AGENTS.md` 和安全隐私 Agent 为准；实现 Agent 只负责按该边界落地代码。

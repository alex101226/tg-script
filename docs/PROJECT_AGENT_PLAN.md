# Telegram 筛选业务 Agent 总览

## 目标

把“远程前端招聘消息筛选”拆成清晰的 Agent 协作模型。后续任何实现、调整或排查，都先判断属于哪个 Agent 的责任，再执行对应动作。

## 固定入口

- `AGENTS.md`：Codex 仓库级强约束入口，维护产品、隐私和工程底线。
- `skills/tg-job-filter/SKILL.md`：项目内 Skill 草案，维护任务路由和工作流。
- `.agents/README.md`：Agent 文件索引。

## Agent 映射

| Agent | 责任 |
| --- | --- |
| 产品 Agent | 定义筛选规则、排除规则、推送价值和误报/漏报取舍 |
| 架构 Agent | 定义模块边界、数据流、存储边界和扩展方式 |
| 实现 Agent | 按既定规则和架构实现代码，并维护工程质量 |
| 测试 Agent | 验证命中、排除、去重、通知格式和回归样例 |
| 运行 Agent | 维护安装、配置、运行、session 和排障说明 |
| 安全隐私 Agent | 保护凭据、session、消息正文、SQLite 边界和第三方外发风险 |

## 常见改动归属

- 调整关键词：产品 Agent。
- 调整推送频率：产品 Agent + 架构 Agent；第一版固定为实时推送。
- 增加 AI 判断：产品 Agent + 架构 Agent + 安全隐私 Agent + 实现 Agent + 测试 Agent。
- 增加日报：架构 Agent + 实现 Agent + 运行 Agent。
- 增加飞书/邮件推送：架构 Agent + 安全隐私 Agent + 实现 Agent。
- 排查漏报/误报：测试 Agent + 产品 Agent。

## 执行约定

- 只涉及配置时，不改代码。
- 涉及代码时，必须补或更新测试。
- 涉及运行方式时，同步更新 README。
- 涉及敏感信息或消息外发时，先走安全隐私 Agent。
- 对业务意图不确定时，先确认，不直接扩大功能范围。

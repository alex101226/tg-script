# Agent 责任划分索引

这个目录定义本项目的 Agent 协作方式。每个 Agent 单独一个文件，避免责任混在一起。

## 三层结构

- `需要的能力`：说明这个 Agent 需要哪些专业能力。
- `Agent 约束`：说明这个 Agent 不能越过的边界。
- `工作流`：说明这个 Agent 在业务流程里什么时候介入、交付什么。

## Agent 文件

- [产品 Agent](./product-agent.md)：负责业务筛选规则和推送价值。
- [架构 Agent](./architecture-agent.md)：负责模块边界、数据流和扩展方向。
- [实现 Agent](./implementation-agent.md)：负责代码实现和工程质量。
- [测试 Agent](./qa-agent.md)：负责测试、样例和误报/漏报验证。
- [运行 Agent](./ops-agent.md)：负责安装、配置、运行和故障排查。
- [安全隐私 Agent](./security-privacy-agent.md)：负责账号、凭据、消息内容和本地数据边界。

全局强约束以根目录 `AGENTS.md` 为准；这里不重复维护，避免多处规则不一致。

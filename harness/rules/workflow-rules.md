# Workflow Rules

## Codex custom-agent 工作流编排

这些规则用于约束 Codex 中的 harness 编排器，避免把项目自定义 workflow 误执行成通用并行任务。

1. 当用户要求执行 `full-cycle`、`implement`、`quick-fix` 或 `review-fix` 工作流时，编排器必须先读取对应的 `harness/workflow/*.md` 和 `harness/rules/workflow-rules.md`。
2. `full-cycle` 必须按 `PM -> Planner -> Explorer -> Generator -> Reviewer -> Tester` 的顺序执行；除 workflow 文件明确声明的阻塞回路外，不得跳阶段、倒置阶段或擅自并行多个阶段。
3. `.codex/agents/*.toml` 是 Codex 阶段角色契约的唯一来源；不得把内置 `default`、`explorer`、`worker` 角色当作自由发挥的替代品。
4. 如果当前 Codex 工具面不能直接 spawn 项目 custom-agent，编排器必须读取对应 `.codex/agents/{role}.toml`，把该 TOML 的角色契约作为有边界的 stage prompt 传给可用子 agent；不得因为项目 custom-agent 类型未热加载就由主线程扮演非 PM 阶段。
5. 每个阶段只能发送一个 `Codex handoff packet`：`stage.id`、角色名、目标项目路径、输入路径、输出路径、一个具体任务、可选阻塞/回环规则；不得把整段 workflow 历史、无关文件内容或其他阶段职责混入 prompt。
6. 编排器不得把父线程完整对话上下文 fork 给阶段 agent；阶段 agent 只能依赖自己的 TOML 角色契约、handoff packet、目标项目本地上下文和显式输入产物。
7. 同一会话中已经存在同职能 agent 时，必须优先复用或恢复该 agent；只有该 agent 不存在、不可恢复、用户明确要求隔离，或工具限制导致无法复用时，才允许新建，并且必须记录原因。
8. 阶段 agent 是执行者，不是二级编排器；不得 spawn child agents、路由兄弟阶段、继续后续工作流，或把自己的职责转交给通用 agent。
9. 阶段完成后，编排器只保留 agent 返回的摘要和产物路径；若该 agent 不再可能被 pause、loop_back 或同角色复用命中，必须关闭或释放该阶段 agent。
10. `pause = true` 的阶段必须停下来等待用户确认；不得为了继续执行而自行假设用户已确认。
11. PM 阶段必须先讨论并获得用户确认后才写 spec；不得因为已经有输出路径或 workflow 正在运行就直接代写需求文档。
12. Planner、Explorer、Generator、Reviewer、Tester 阶段必须先通过子 agent 执行；只有当前工具面完全没有 agent 工具、子 agent 创建/恢复失败、`agent thread limit reached`、或用户明确要求主线程执行时，才允许主线程 fallback。
13. 编排器不得为了“提速”把顺序阶段拆成多个并行通用 agent；只有 workflow 明确声明可并行且写集互不冲突时，才允许并行。
14. 如果遇到 `agent thread limit reached`、custom-agent 未热加载、无法访问目标本地上下文等工具限制，必须在 `harness/feedback/error-log.md` 或阶段报告中记录，并采用显式 fallback，而不是假装 custom-agent 已按原生能力执行。

可执行的工作流规则。每条规则定义了特定场景下必须执行的操作。

## 任务启动

1. 每次开始新任务前必须阅读 `harness/project-map/overview.md` 了解项目当前状态
2. 评估任务影响范围，列出可能被修改的文件清单后再动手
3. 如果任务涉及多文件修改，先在 `harness/project-map/change-map.md` 记录变更意图
4. **如果是在工作流中被唤醒**（被轻量编排器通过 Agent 工具 spawn），任务和输入输出路径已由编排器在 prompt 中指定。按自己 agent 定义的流程执行即可，不需要阅读 workflow 编排文件

## 任务执行

4. 修改文件前先读文件，确认当前内容与预期一致
5. 一次只改一个关注点，不要夹带无关改动
6. 修改完成后立即更新相关的 `harness/project-map/` 文档

## 验证

7. 代码修改后运行项目配置的验证命令
8. 如果存在测试，运行项目配置的测试命令
9. 检查 `harness/rules/` 下是否有规则被命中，确认没有违反

## 错误处理

10. 遇到错误时记录到 `harness/feedback/error-log.md`，格式：
    - 时间戳
    - 错误现象
    - 触发条件（做了什么导致错误）
    - 根因（如果已知）
    - 解决方案（如果已解决）

## 改进

11. 发现规则不完善或缺失时记录到 `harness/feedback/improvement-log.md`
12. 规则改进后同步更新 `harness/rules/` 下对应的文件
13. 每次改进后检查是否有相关 `project-map` 文档需要同步更新

## 任务结束

14. 更新 `harness/project-map/change-map.md`，记录本次变更摘要
15. 如果引入了新的命令或工作流，更新 `README.md` 和 `AGENTS.md`

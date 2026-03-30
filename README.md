# Plan-and-Solve Agent

基于 **Plan-and-Solve** 范式的 LLM Agent 实现，先规划后执行。

## 核心思想

Plan-and-Solve 的核心是将任务分为两个阶段：

```
Question → Plan → Execute Step 1 → Execute Step 2 → ... → Final Answer
```

1. **Plan**：LLM 先将复杂问题分解为多个可执行的子步骤
2. **Execute**：按顺序执行每个子步骤，逐步得到最终答案

## 与 ReAct 的区别

| 维度 | ReAct | Plan-and-Solve |
|------|-------|----------------|
| 决策方式 | 每步"思考-行动-观察"循环 | 先规划，再顺序执行 |
| 适应性 | 根据观察动态调整 | 按计划执行，灵活性较低 |
| 适用场景 | 需要实时纠错的任务 | 步骤明确、可预见的任务 |

## 项目结构

- `PlanandSolve_agent.py` — Agent 主入口，协调 Planner 和 Executor
- `Planner.py` — 规划器，将问题分解为步骤列表
- `Executor.py` — 执行器，按顺序执行每个步骤
- `llm_cli.py` — LLM 接口封装

## 工作流程

1. `Planner` 接收问题，调用 LLM 生成行动计划（步骤列表）
2. `Executor` 按顺序执行每个步骤
3. 每个步骤的结果会累积到历史记录中
4. 最后一步的输出作为最终答案

## 快速运行

```bash
pip install openai dotenv
export OPENAI_API_KEY=your_key
python PlanandSolve_agent.py
```

## 可扩展性

- **扩展工具**：可在 `Executor` 中注册自定义工具
- **调整规划策略**：修改 `Planner.py` 中的 `PLANNER_PROMPT_TEMPLATE`
- **添加执行逻辑**：在 `Executor.py` 中扩展步骤执行方式

## 思考

### 1. Plan-and-Solve 的优势

**全局规划能力**

与 ReAct 的步进式决策不同，Plan-and-Solve 在开始执行前就有一个完整的行动计划。这种全局视角使得智能体能够更好地理解任务的整体结构，避免被中间结果带偏。

**执行效率**

由于计划是一次性生成的，执行阶段只需按顺序进行，无需每次都调用 LLM 进行决策（取决于具体实现）。这可以减少总的 LLM 调用次数。

**可解释性强**

用户可以看到完整的执行计划，了解智能体打算如何逐步解决问题。

### 2. Plan-and-Solve 的局限性

**缺乏动态调整能力**

如果某一步执行失败或结果不理想，Plan-and-Solve 缺乏像 ReAct 那样的即时纠错机制。它可能继续按原计划执行，即使该计划已经不再是最优解。

**对问题理解的强依赖**

规划的质量直接取决于 LLM 对问题的理解程度。如果问题表述不清或理解有误，生成的计划可能从一开始就偏离正确方向。

**步骤粒度难以把握**

将问题分解为"恰到好处"的步骤并不容易。步骤太粗会导致执行困难，步骤太细又会增加执行时间和复杂度。

### 3. 调试技巧

- **检查计划输出**：在 `Planner.plan()` 中打印原始 LLM 输出，验证计划是否符合预期
- **验证步骤解析**：确认计划列表是否正确解析，特别是当 LLM 输出格式不标准时
- **分步调试**：可以单独测试 `Planner` 和 `Executor`，验证各自的功能是否正常
- **调整提示词**：如果计划不合理，尝试优化 `PLANNER_PROMPT_TEMPLATE` 中的指令

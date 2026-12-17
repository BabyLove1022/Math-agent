# Moonshine智能体- Kaplansky 零因子猜想研究

本项目用 Moonshine 研究群代数中零因子的最小支撑大小，并通过 13 项专项技能、自动调度和验证机制改进智能体的自主研究流程。

## 项目内容

[Kaplansky 零因子猜想](problem/Problem_Kaplansky.md)问的是：对任意域 $F$ 和无挠群 $G$，群代数 $F[G]$ 中两个非零元素的乘积能否为零？

合并同类项后，系数非零的群元素组成**支撑**。本项目关注一个更具体的问题：当 $a$ 恰有三项时，能否找到非零的 $b$ 使 $ab=0$？

## 研究进展

**公开结果。** [正特征域上的反例](https://arxiv.org/abs/2611.04599)已推翻原猜想的一般形式，但尚不能据此确定零因子的最小支撑大小。[特征零情形仍未解决](https://mathworld.wolfram.com/KaplanskyZero-DivisorConjecture.html)。

**项目进展。** Moonshine 已排除一项和两项的情形。对于三项支撑，智能体将左因子化为 $a=1+\lambda u+\mu v$，再检查 $b+\lambda ub+\mu vb$ 中的各项能否全部抵消。

在具有指数为 3 的交换正规子群的无挠群中，项目已按陪集分组并验证了相关引理。一般三项情形仍待证明，下一步将检查子群非交换时哪些消元步骤仍然成立。

## 仓库结构

- `problem/Problem_Kaplansky.md` 保存原始问题。
- `moonshine-home/projects/kaplansky/workspace/` 保存当前问题、证明蓝图和验证版蓝图。
- `moonshine-home/projects/kaplansky/memory/` 保存研究日志、失败路径与验证结论。
- `moonshine-home/projects/kaplansky/scratch/` 保存结论核对、历史检索和数学实验脚本，`reports/` 保存阶段报告。
- `moonshine-home/skills/installed/` 保存专项技能，`moonshine-home/skills/audit/events.jsonl` 记录技能加载和匹配事件。
- `assets/agents/builtin/research-control-loop/` 保存自主研究智能体的行为指令。
- `app.py` 管理自主续跑与停止条件，`run_agent.py` 处理每轮上下文、总结和归档。
- `skills/manager.py` 负责技能匹配与排序，`agent_runtime/prompt_builder.py` 组装系统提示词。

## 对 Moonshine 的改进

### 1. 新增项目级规则系统

在 `moonshine-home/projects/kaplansky/rules.md` 中，将研究过程中暴露的问题整理成可重复使用的检查规则。

- **目标管理。** 区分原猜想、三项支撑问题和特定群的子问题。实质性修改目标后，同步 `workspace/problem.md`，重新运行 `assess_problem_quality`，避免沿用旧问题的评估结果。
- **验证纪律。** 每次只向 `verify_overall` 提交一条独立命题。依赖暂定结论的推论也标为暂定，引用前核对通过、驳回和撤回记录。
- **数学检查。** 引用定理前核对文献与适用条件。约化时说明保留了哪些假设，群识别时用不变量交叉检查，枚举时明确样本范围和计数方式。
- **阶段报告。** 每次会话结束时记录已完成的工作、失败原因、待核查项和下一步，即使尚未获得项目级结论也保留阶段进展。

### 2. 新增 Kaplansky 专用 skills（详细内容可见moonshine-home/skills/installed下文件）

项目在 `moonshine-home/skills/installed/` 中配置了 13 项技能，按用途分为四类。

| 类别 | Skill | 具体作用 |
|---|---|---|
| 数学推理与计算检查 | `reduction-correctness` | 检查约化、归纳和“不失一般性”的前提，避免把原问题的支撑界直接带入新问题。 |
| 数学推理与计算检查 | `noncommutative-algebra-correctness` | 核对因子顺序、左右乘法和陪集分解方向，检查结论能否传到商群。 |
| 数学推理与计算检查 | `generic-argument-discipline` | 检查一般位置、有限覆盖及小特征下可能失效的步骤。 |
| 数学推理与计算检查 | `group-identification-invariant` | 用元素的阶、交换化和定义关系等信息核对群结构判断。 |
| 数学推理与计算检查 | `computational-enumeration-hygiene` | 区分集合与多重集，独立复核生成器、计数和枚举范围。 |
| 文献检索与研究记忆 | `literature-first-discipline` | 先查已有文献和项目记录，确认定理的假设与当前问题一致。 |
| 文献检索与研究记忆 | `conclusion-signature-dedup` | 按命题条件与结论识别重复记录，标记相互冲突的说法并复核。 |
| 文献检索与研究记忆 | `failed-path-retrieval` | 开辟新方向前检索失败原因，避免在相同前提下重复无效步骤。 |
| 验证流程与研究目标管理 | `verification-submission-discipline` | 一次送审一条独立命题，核对依赖并处理驳回意见。 |
| 验证流程与研究目标管理 | `verification-reconciliation` | 对照验证结论和研究笔记，找出缺乏通过记录的引用。 |
| 验证流程与研究目标管理 | `target-scope-discipline` | 目标变化后重新评估，说明新目标与原问题的关系。 |
| 审核与记录 | `submission-closure` | 本轮声称已证明的引理须当轮送审，未送审时明确标为猜想。 |
| 审核与记录 | `no-deferral-bookkeeping` | 当轮写入研究结果和验证状态，将待审与已通过的结论分开。 |

### 3. 新增研究控制 agent 和行为规则

在 Moonshine 已有的 `research-control-loop` 自主研究流程上，项目补充了专项检查和技能调度规则。每轮开始时，智能体根据当前目标、研究日志、验证状态和障碍，选择证明引理、搜索反例、核查错误或整合结果。

**基于关键词的 Skill 自动调度。** 原流程主要向模型展示技能摘要，由模型决定是否调用 `load_skill_definition` 读取全文。针对缺少主动加载记录的技能，项目保留原有调用方式，并在研究模式下增加以下步骤。

1. `run_agent.py` 汇总用户输入、当前目标、阻碍、待验证事项和失败路径，读取问题文档、两份证明蓝图以及研究日志末尾 4,000 个字符。
2. `skills/manager.py` 为 7 项技能配置触发词，排除 6 项已有主动加载记录的技能。其他新安装且符合条件的技能可从标题和标签提取触发词。
3. `build_skill_auto_injection` 忽略大小写，按命中的不同触发短语数计分。同一短语重复出现只计一次，同分时按技能标识排序。每轮最多选 3 项。例如，`enumeration` 和 `multiset` 都会为枚举检查技能加分。
4. `agent_runtime/prompt_builder.py` 将入选技能的完整操作指令写入系统提示词。程序负责提供指令，后续是否遵循仍需结合工具调用和研究结果核查。

### 4. 新增项目级 AGENTS 和工作规则文件

- `moonshine-home/AGENTS.md` 和 `moonshine-home/CLAUDE.md` 规定全局研究方式、记忆读取顺序和证据优先级。
- `moonshine-home/projects/kaplansky/AGENTS.md` 规定本项目的目标、引理引用条件和暂定结论处理方式。
- `moonshine-home/projects/kaplansky/rules.md` 保存具体研究约束、已知失败路线与下一步优先级。
- `assets/agents/builtin/research-control-loop/AGENT.md` 和 `moonshine-home/agents/builtin/research-control-loop/AGENT.md` 说明智能体在各类研究任务中应查阅哪些技能、执行哪些检查。

### 5. 研究可靠性方面的具体增强

**记忆、验证和研究日志。**

沿用 Moonshine 的分类记忆和研究日志，在项目目录中增加核对、去重与检索步骤。

- `memory/research_log.jsonl` 保存结构化记录，`memory/research_log.md` 便于连续阅读，`memory/by_type/` 按结论、验证、失败路径、反例等类型分类。引用时以 `verified_conclusion.md` 为依据，并核对 `verification.md` 中的复核与撤回信息。
- `scratch/conclusion_dedup.py` 按结论归类，帮助发现同一命题的不同表述。`scratch/retrieve_failed_paths.py` 按关键词查找已失败的路线和不应重复使用的步骤。
- `scratch/reconcile_verification.py` 对照研究笔记中标为已验证的名称与研究日志中的通过记录。`run_agent.py` 在归档流程中调用该脚本，报告不一致项。名称匹配只能核对记录，不能替代数学审查。
- `workspace/problem.md` 保留目标修订历史，`reports/` 汇总阶段成果，`moonshine-home/knowledge/` 保存可复用知识。

**截至 2026 年 12 月 17 日的记录。** 项目有 85 条已验证结论记录和 106 条失败路径记录。前者包含同一命题的多次记载，不能据此推算独立定理数量。`project_result.md` 尚无项目级最终结论。技能审计日志中的 322 条匹配记录有 138 条标为已注入，计数单位是单项技能在一轮中的匹配或注入，不能据此推断执行率或证明成功率。

**自主研究稳定性。**

针对自主研究中可能连续多轮只输出总结的现象，项目同时调整了提示词和程序停止条件。

- **限制总结指令的作用范围。** `run_agent.py` 在强制收尾时明确“禁止调用工具”仅适用于本次总结。`app.py` 在下一轮续跑提示中重申可以使用工具，并要求执行下一项具体研究任务。
- **连续无工具调用保护。** `app.py` 将 `MAX_CONSECUTIVE_NO_TOOL_TURNS` 设为 3。每轮有文字答复且没有 `tool_result` 或 `tool_error` 时，计数加一。收到任一类工具事件则清零。计数达到 3 就停止本次自主运行，即使每轮总结的措辞不同也能触发保护。
- **归档失败时重试。** `run_agent.py` 在归档服务不可用且归档与主模型使用不同服务实例时，改由主模型重试，避免仅因继承了主模型配置就跳过重试。

数学推理方面，项目特别检查证明是否依赖交换性、是否误用了商群性质，以及计算实验的范围能否支持结论。例如，三项消元中若要交换两个因子的顺序，必须先说明它们可交换。遇到暂未核实的步骤，应保留相应假设并标为待验证，不能直接推广到所有无挠群。

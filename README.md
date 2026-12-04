# Math-agent - Kaplansky 零因子猜想研究

本项目主要使用 Moonshine 智能体研究 Kaplansky 零因子猜想，研究过程中对moonshine进行了专项的优化改进。

## 项目内容

设 G 是无挠群，F 是域，F[G] 是群代数。Kaplansky 猜想断言，若 a,b 属于 F[G] 且 ab=0，则 a=0 或 b=0。等价地说，无挠群的群代数应当是整环。

项目重点研究有限支撑零因子，通过支撑结构、群的整数特征标、余集分解、交换化和组合约束缩小问题。

## 研究进展

当前没有解决 Kaplansky 猜想，也没有得到已确认的反例。已经完成的中间工作包括：

- 证明零因子支撑必须落在生成子群中某个特征标公共核的余集内。
- 排除无挠群中支撑大小为 1 或 2 的零因子因子。
- 证明左因子支撑为 3 时，任意同态 G 到 Z 在该支撑上取常值。
- 将 3 元支撑问题压缩到 2 生成、无挠且没有 Z 商的困难群类，并得到长度至少为 5 的正词关系。
- 建立 3 元支撑对应的乘积块、重数、有限集平移轨道和交换化约束。
- 将当前关键组合窗口推进到右因子支撑大小约为 6 的情形。

当前残余问题是，是否存在有限生成、无挠且 Hom(H,Z)=0 的群 H，使某个域 F 上的 F[H] 存在左因子支撑大小为 3 的非平凡零因子。这个问题只是 Kaplansky 猜想的一个残余分支。

## 仓库结构

- problem/Problem_Kaplansky.md：原始问题。
- moonshine-home/projects/kaplansky/workspace/：当前问题和研究蓝图。
- moonshine-home/projects/kaplansky/memory/：研究日志、失败路径和验证结论。
- moonshine-home/skills/installed/：项目专用 skills。
- assets/agents/builtin/research-control-loop/：长程数学研究 agent。

## 对 Moonshine 的改进

### 1. 新增项目级规则系统

在 moonshine-home/projects/kaplansky/rules.md 中加入了专门针对 Kaplansky 研究的规则：

- 将全局猜想与当前残余目标分开，明确当前只研究 3 元支撑零因子分支。
- 规定 verified 结论只能以 memory/by_type/verified_conclusion.md 为准。
- 要求在引用验证结果前运行 verification reconciliation。
- 禁止把多个独立命题捆绑在一次 verify_overall 中。
- 任何依赖 provisional 结论的结果都必须继续标记为 provisional。
- 要求跟踪结论从 draft、submitted、passed 或 rejected 到 retracted 的完整生命周期。
- 要求计算枚举声明适用范围，明确区分控制组、可指标群和 flat 类。
- 要求每次研究会话结束时保存阶段报告。
- 要求在已知定理、群识别、商群和特征标论证前先完成相应检查。
- 限制一个会话内研究目标的重复收窄，并要求重新进行问题质量评估。

### 2. 新增 Kaplansky 专用 skills（详细内容可在moonshine-home/skills/installed下文件夹中查看）

本地 moonshine-home/skills/installed/ 中新增或安装了以下上游 README 未列出的项目专用 skills：

- reduction-correctness：检查约化、下降、归纳和 WLOG 步骤，要求说明转移保持的性质，避免把对另一因子的支撑界错误带入约化结论。
- noncommutative-algebra-correctness：检查非交换环和群代数中的左右不对称、模分解方向、字符核以及整环性不能随意下降到商群等问题。
- generic-argument-discipline：检查一般位置、有限覆盖、整数格到有理或实向量空间的提升，以及小特征下的退化。
- computational-enumeration-hygiene：要求使用真实集合而不是多重集，独立验证生成器、计数和 WLOG 约化。
- literature-first-discipline：在使用序性、可指标性、amenable 群和群代数整环判据等已知定理前，先查阅文献、项目记忆和已有资料。
- group-identification-invariant：在断言群表示、同构、有限阶、无穷阶、循环性或无挠性前，附带交换化、阶、Euler 示性数、relator 完整性或非 proper power 等不变量检查。
- failed-path-retrieval：开始新的研究方向前检索相关 failed path，并把其中的 do-not-reuse 结论作为负约束。
- conclusion-signature-dedup：根据命题或定理的 conclusion signature 去重研究记录，识别冲突，避免堆积表述不同但内容重复的结论。
- verification-submission-discipline：每次验证提交最小的独立命题，检查输入结论是否已验证，并处理 rejected、retracted 和 provisional 状态。
- verification-reconciliation：将验证状态统一到 verified conclusion 记录，发现账本漂移时主动降级结论。
- target-scope-discipline：在目标修改时重新进行质量评估，同步 canonical problem 文件，并记录研究范围是在推进还是重新收窄。

### 3. 新增研究控制 agent 和行为规则

本地 assets/agents/builtin/research-control-loop/AGENT.md 和 moonshine-home/agents/builtin/research-control-loop/AGENT.md 将 Moonshine 从一次性问答扩展为长程数学研究 agent：

- 每轮开始时读取当前问题、研究日志、验证状态、阻碍和下一步行动。
- 根据当前状态选择问题设计、引理证明、反例构造、失败诊断、验证或研究整合。
- 将 skills 作为方法手册，将 tools 作为可审计操作。
- 对约化、非交换代数、一般位置、枚举、文献事实和群识别设置强制检查门。
- 规定未经对应 gate 通过的命题只能标为 conjecture、blueprint 或 provisional。
- 通过 project memory、research log、verification digest 和失败路径实现跨会话延续。

### 4. 新增项目级 AGENTS 和工作规则文件

- moonshine-home/AGENTS.md 和 moonshine-home/CLAUDE.md 规定 Moonshine 的研究身份、记忆读取方式、证据优先级和研究模式工作方式。
- moonshine-home/projects/kaplansky/AGENTS.md 规定 Kaplansky 项目的局部研究方向、验证引用规范、单命题验证和 provisional 依赖规则。
- moonshine-home/projects/kaplansky/rules.md 保存具体数学目标、已知失败路线、下一步优先级和研究流程 gates。

这些文件形成了全局规则、项目规则和研究 agent 指令的分层结构。

### 5. 记忆、验证和研究日志的扩展

本地 Kaplansky 项目使用了比上游基础运行目录更细的研究状态管理：

- research_log.jsonl 保存机器可检索的 typed records。
- research_log.md 提供人类可读的连续研究记录。
- memory/by_type/ 按 verified conclusion、failed path、counterexample、research note 和 project result 分类。
- memory/verification.jsonl 和 reconciler 用于核对验证状态。
- workspace/problem.md 记录当前问题的正式版本和历史修订。
- reports/ 用于保存每个研究阶段的整合报告。
- knowledge/ 保存可复用结论和审计事件。

### 6. 研究可靠性方面的具体增强

- 防止把旧的 quality gate 结果错误地沿用到已修改的问题表述。
- 防止把一次捆绑验证的部分通过误读为全部结论通过。
- 防止把错误的单边序性论证当作群代数整环性定理。
- 防止把商群结论、abelianization 信息或字符常值性错误地升级为 flatness 结论。
- 防止把多重集枚举、重复记录或失败路线当成新证明。
- 防止把 provisional 结论写入 verified conclusion ledger。

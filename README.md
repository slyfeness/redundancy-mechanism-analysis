# LedgerCredit

最新更新：[2026-11-30 全项目索引](docs/UPDATE_20261130.md) · [各阶段端到端建链](e2e/) · [M2.2.3](m223/code/)

LedgerCredit 为长程工具调用轨迹构建逐步证据账本，用于分析搜索进展和冗余，并计算组相对的步级强化学习优势。

| 内容 | 入口 |
| --- | --- |
| Stage 划分、状态账本和早期冗余 Judge | [源码](src/redundancy_judge) · [接口](docs/interfaces.md) |
| M1/M2 v6.1，支持判定与证据账本 | [账本源码](ledger-grpo/src/ledger_grpo/ledgercredit) · [全量与修正版摘要](probe_m1m2/m1m2_impl/m2_v61_fix/REPORT.md) |
| M3–M7 v1，冗余信号和步级优势 | [优势计算](ledger-grpo/src/ledger_grpo/ledgercredit/m3m7.py) · [离线评测](probe_m1m2/m1m2_impl/m3m7_impl/REPORT.md) |
| Ledger-GRPO，原生 token 对齐及步级信用训练接口 | [使用说明](ledger-grpo/README.md) · [credit 包](ledger-grpo/src/ledger_grpo/credit) · [v2.2 规格](docs/CREDIT_V22.md) |
| 早期链抽取版本、规则诊断及评审摘要 | [历史链抽取](scripts/chain_extractor) · [M1–M7 实验脚本与摘要](probe_m1m2/m1m2_impl) |
| M2.2.2 建链、机制识别、两条信用分配路线 | [源码](m222/code) · [提示词与评分器](m222/reference) |
| 项目实际使用的 10 条理想链、人工标注和 C/K/R 评分 | [脱敏逐步版](docs/ideal-chain/IDEAL_REFERENCE_10.md) · [标注与复核指南](docs/IDEAL_CHAIN.md) |
| 开发集与 V31 验收结果 | [M2.2.2 报告](docs/M222_RESULTS.md) |

当前流程先由 Q0 和 R0 拆解条件和角色，再用 T 解析工具意图、D 提取句级证据、Q 跟踪反应和押注、P 核查前提。G 独立标注证据与参考答案的关系。程序核对引用、更新账本并派生机制，路线 A/B 分别将这些机制投影到步级信用。M2.2.2 的 V 请求为零。

M2.2.2 在 160 条开发轨迹上通过验收。10 条人工理想链的角色命中为 81/106，两遍角色一致为 104/106，C↔R 判反为 0。新增 50 条独立留出还在等待完整的防泄漏校验。路线 A/B 报告的是离线步级优势，策略训练收益尚未验证。

## 源码来源

公开版汇总了既有建链、评测和训练实现。M1/M2 与 M3–M7 来自已公开的 `feat/ledger-m1m2`。原生步级信用接口来自 `feat/credit-v21`，该分支也包含旧版训练路径。早期链抽取代码来自 `feat/chain-extractor`。历史诊断中的定点样例编号使用替代标识，供阅读和合成输入验证。

## 本地验证

Python 3.10+。先在虚拟环境中安装所需依赖，再从本目录运行。

```sh
python -m pip install -r requirements.lock
python -m pytest
python -m unittest discover -s m222/code -p 'test_*.py'
```

公开发布使用独立提交历史。真实评测题、参考答案、原始检索返回、原始轨迹、逐条人工标注、GPU 服务回执和模型权重仍由原有受控存储管理。复跑真实实验需自行提供有权使用的输入与回执。评分器和建链脚本的公开副本通过环境变量接收数据路径，七份提示词沿用实验原文。

# LedgerCredit

LedgerCredit 为长程工具调用轨迹构建逐步证据账本，用于分析搜索进展和冗余，并计算组相对的步级强化学习优势。

| 内容 | 入口 |
| --- | --- |
| Stage 划分、状态账本和早期冗余 Judge | [源码](src/redundancy_judge) · [接口](docs/interfaces.md) |
| Ledger-GRPO、原生 token 映射与训练接入 | [使用说明](ledger-grpo/README.md) |
| M2.2.2 建链、机制识别、两条信用分配路线 | [源码](m222/code) · [提示词与评分器](m222/reference) |
| 项目实际使用的 10 条理想链、人工标注和 C/K/R 评分 | [脱敏逐步版](docs/ideal-chain/IDEAL_REFERENCE_10.md) · [标注与复核指南](docs/IDEAL_CHAIN.md) |
| 开发集与 V31 验收结果 | [M2.2.2 报告](docs/M222_RESULTS.md) |

当前流程先由 Q0 和 R0 拆解条件和角色，再用 T 解析工具意图、D 提取句级证据、Q 跟踪反应和押注、P 核查前提。G 独立标注证据与参考答案的关系。程序核对引用、更新账本并派生机制，路线 A/B 分别将这些机制投影到步级信用。M2.2.2 的 V 请求为零。

M2.2.2 在 160 条开发轨迹上通过验收。10 条人工理想链的角色命中为 81/106，两遍角色一致为 104/106，C↔R 判反为 0。新增 50 条独立留出还在等待完整的防泄漏校验。路线 A/B 报告的是离线步级优势，策略训练收益尚未验证。

## 本地验证

Python 3.10+。先在虚拟环境中安装所需依赖，再从本目录运行。

```sh
python -m pip install -r requirements.lock
python -m pytest
python -m unittest discover -s m222/code -p 'test_*.py'
```

公开发布使用独立提交历史。真实评测题、参考答案、原始检索返回、原始轨迹、逐条人工标注、GPU 服务回执和模型权重仍由原有受控存储管理。复跑真实实验需自行提供有权使用的输入与回执。评分器和建链脚本的公开副本通过环境变量接收数据路径，七份提示词沿用实验原文。

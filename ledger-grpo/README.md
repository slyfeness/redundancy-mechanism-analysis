# Ledger-GRPO

该包实现证据账本判定、生成 token 坐标对齐、组相对优势与现有 HF/verl 训练链路的接口。工具返回 token 由掩码排除在策略损失之外。

```sh
python -m pip install -e ./ledger-grpo
python -m ledger_grpo --help
```

训练集成额外需要 PyTorch。纯规则与账本测试可使用合成输入。配置示例见 [configs](configs)，最新建链与机制评估见 [M2.2.2](../m222)。

迁移旧运行时脚本时，可用 LEDGER_LEGACY_TEMP_ROOT 指定待替换的旧缓存路径。使用默认合成测试路径时无需设置此变量。

## 建链和信用接口

- `ledger_grpo.ledgercredit` 提供 Stage 切分、支持判定、证据账本和审计。运行 `python -m ledger_grpo.ledgercredit --help` 查看离线入口。
- `ledger_grpo.ledgercredit.m3m7` 实现早期 M3–M7 步级优势和 token 映射。数据形状、冻结配置与验收见[离线评测目录](../probe_m1m2/m1m2_impl/m3m7_impl)。
- `ledger_grpo.credit` 组织建链、信号提取、步级优势及原生训练输入。使用 `credit.training.prepare_credit_native_records` 检查生成坐标与目标，HF worker 据此冻结初始策略概率和优势，再执行指定的 PPO 更新。
- M2.2.2 路线 A/B 共用建链工程底座，其对照工具和报告分别在 [m222](../m222) 和[验收结果](../docs/M222_RESULTS.md)。

使用 PyTorch 和 pytest 时，可从仓库根目录运行以下合成测试。PowerShell 的 `PYTHONPATH` 路径分隔符用分号。

```sh
PYTHONPATH=ledger-grpo/src:ledger-grpo/scripts python -m pytest -q ledger-grpo/tests
PYTHONPATH=ledger-grpo/src:ledger-grpo/scripts python -m pytest -q probe_m1m2/m1m2_impl/m3m7_impl/test_m3m7.py
PYTHONPATH=scripts/chain_extractor python -m pytest -q scripts/chain_extractor
```

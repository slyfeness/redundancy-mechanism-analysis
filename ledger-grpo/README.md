# Ledger-GRPO

该包实现证据账本判定、生成 token 坐标对齐、组相对优势与现有 HF/verl 训练链路的接口。工具返回 token 由掩码排除在策略损失之外。

```sh
python -m pip install -e ./ledger-grpo
python -m ledger_grpo --help
```

训练集成额外需要 PyTorch。纯规则与账本测试可使用合成输入。配置示例见 [configs](configs)，最新建链与机制评估见 [M2.2.2](../m222)。

迁移旧运行时脚本时，可用 LEDGER_LEGACY_TEMP_ROOT 指定待替换的旧缓存路径。使用默认合成测试路径时无需设置此变量。

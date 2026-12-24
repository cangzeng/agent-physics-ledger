# DeepMind 50B 物理批次来源与复算说明

- 上游仓库：`https://github.com/google-deepmind/formal-conjectures`
- 钉死快照：`5f2098d5aa4410777edbbc2d49b5b8671eec7835`（2026-12-23T21:23:27Z）；release tag `bench-v1-lean4.27.0` @ `7a41db3d761324599812d6ca6cb6a9f311046dc7`。
- 许可证：Apache-2.0。
- 选目：本批 50 条均为 `@[category research open]` 声明，其中 2 条来自 `OpenQuantumProblems/34.lean`（C_qa 半代数变体的 3×2 与 2×3 设置），48 条为 FormalConjectures 中物理/数学物理相邻的 open 声明（主题见 `DEEPMIND-OQP50B-SELECTION.md`）。
- 去重：对物理册全部已有行与数学册 50B 批次做 `(item, decl)` 去重；未复用 2026-12-21 的 OQP50 行。
- 提取与复算：与数学 50B 相同的快照/工具链；每行 `anchor_literal_substrings` 逐条校验出现在锚定行范围；`python checker/check_physics_v01.py --rows rows --rulebook-tag "v0.3-rulebook@<HEAD>"` 本地通过。
- 库存性质：`open-problem` 行只登记源声明，不冻结观测切片，不挂 pinned command；`NOT_A_TASK` 不等于可闭合。

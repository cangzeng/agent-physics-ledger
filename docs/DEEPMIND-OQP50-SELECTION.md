# DEEPMIND-OQP50-SELECTION — 物理 50 条选货标准

> 冻结时间：2026-12-21（本文件先于 PHY-0077..0126 行文件提交）。
> 源快照：`google-deepmind/formal-conjectures@280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6`，Apache-2.0。

## 选货标准（S1–S4）

- **S1 来源与快照**：全部取自 `google-deepmind/formal-conjectures@280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6` 的 `FormalConjectures/OpenQuantumProblems/*.lean`（DeepMind 专门量子物理开放问题目录）。
- **S2 范围**：该目录共 10 个 Lean 文件、73 条 research 声明；先选全部 32 条 `research open`，再选全部 16 条 `research solved` 但无 `formal_proof` 的陈述，再补 2 条 `research solved, question` 且带 `formal_proof` 的 AME(9,6)/AME(9,10) 基准条目，共 50 条。
- **S3 去重**：按 (源文件, 声明名) 去重；50 条互异；每条保留源行号锚与字面 Lean 陈述。
- **S4 分类**：32 条 `research open` 记为 `lane=open-problem`，入物理账本作为开放问题库存（NOT_A_TASK，不入闭合赛道）；18 条 `research solved` 记为 `lane=solved-benchmark`，入物理账本作为待本地复算的形式化基准（MATERIAL_DEBT，不宣称本地证书）。全部 50 条仅入物理账本；不满足证伪账本“未来观测窗+阈值+探针”的准入，证伪账本本批 0 条。

## 50 条记录

| # | Row | 源文件 / 声明 | 上游状态 | 中文主题 |
|---|---|---|---|---|

| 1 | PHY-0077 | `FormalConjectures/OpenQuantumProblems/13.lean` :: `mutuallyUnbiasedBases_dim2` | solved | OQP-13: 2 维互相无偏基数量（已解基准） |
| 2 | PHY-0078 | `FormalConjectures/OpenQuantumProblems/13.lean` :: `mutuallyUnbiasedBases_dim6` | open | OQP-13: 互相无偏基（dim 6） |
| 3 | PHY-0079 | `FormalConjectures/OpenQuantumProblems/13.lean` :: `mutuallyUnbiasedBases_dim10` | open | OQP-13: 互相无偏基（dim 10） |
| 4 | PHY-0080 | `FormalConjectures/OpenQuantumProblems/13.lean` :: `mutuallyUnbiasedBases_dim12` | open | OQP-13: 互相无偏基（dim 12） |
| 5 | PHY-0081 | `FormalConjectures/OpenQuantumProblems/13.lean` :: `mutuallyUnbiasedBases_dim14` | open | OQP-13: 互相无偏基（dim 14） |
| 6 | PHY-0082 | `FormalConjectures/OpenQuantumProblems/13.lean` :: `mutuallyUnbiasedBases_dim15` | open | OQP-13: 互相无偏基（dim 15） |
| 7 | PHY-0083 | `FormalConjectures/OpenQuantumProblems/13.lean` :: `mutuallyUnbiasedBases` | open | OQP-13: 互相无偏基一般问题 |
| 8 | PHY-0084 | `FormalConjectures/OpenQuantumProblems/14.lean` :: `tough_error_models.variants.lower_bound_of_one_mem` | solved | OQP-14: 含恒等误差模型的码维数下界（已解基准） |
| 9 | PHY-0085 | `FormalConjectures/OpenQuantumProblems/14.lean` :: `tough_error_models` | open | OQP-14: tough error models 码维数 |
| 10 | PHY-0086 | `FormalConjectures/OpenQuantumProblems/15.lean` :: `separability_from_spectrum` | open | OQP-15: 绝对 PPT 与绝对可分 |
| 11 | PHY-0087 | `FormalConjectures/OpenQuantumProblems/18.lean` :: `qubit_binegativity` | solved | OQP-18: 两比特态 bi-negativity（已解基准） |
| 12 | PHY-0088 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `hasSICPOVM_56` | open | OQP-23: SIC-POVM 存在性（dim 56） |
| 13 | PHY-0089 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `hasSICPOVM_58` | open | OQP-23: SIC-POVM 存在性（dim 58） |
| 14 | PHY-0090 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `hasSICPOVM_59` | open | OQP-23: SIC-POVM 存在性（dim 59） |
| 15 | PHY-0091 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `hasSICPOVM_60` | open | OQP-23: SIC-POVM 存在性（dim 60） |
| 16 | PHY-0092 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `hasSICPOVM_64` | open | OQP-23: SIC-POVM 存在性（dim 64） |
| 17 | PHY-0093 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `hasSICPOVM_68` | open | OQP-23: SIC-POVM 存在性（dim 68） |
| 18 | PHY-0094 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `hasSICPOVM_69` | open | OQP-23: SIC-POVM 存在性（dim 69） |
| 19 | PHY-0095 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `hasSICPOVM_70` | open | OQP-23: SIC-POVM 存在性（dim 70） |
| 20 | PHY-0096 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `hasSICPOVM_71` | open | OQP-23: SIC-POVM 存在性（dim 71） |
| 21 | PHY-0097 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `hasSICPOVM_72` | open | OQP-23: SIC-POVM 存在性（dim 72） |
| 22 | PHY-0098 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `hasSICPOVM_75` | open | OQP-23: SIC-POVM 存在性（dim 75） |
| 23 | PHY-0099 | `FormalConjectures/OpenQuantumProblems/23.lean` :: `sicPOVMs` | open | OQP-23: SIC-POVM 一般存在性 |
| 24 | PHY-0100 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_2_exists` | solved | OQP-35: AME(2,d) 存在性（已解基准） |
| 25 | PHY-0101 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_3_exists` | solved | OQP-35: AME(3,d) 存在性（已解基准） |
| 26 | PHY-0102 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_2_2_exists` | solved | OQP-35: AME(2,2) 存在性（已解基准） |
| 27 | PHY-0103 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_3_2_exists` | solved | OQP-35: AME(3,2) 存在性（已解基准） |
| 28 | PHY-0104 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_7_6_open` | solved | OQP-35: AME(7,6) 存在性（已解基准） |
| 29 | PHY-0105 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_7_10_open` | solved | OQP-35: AME(7,10) 存在性（已解基准） |
| 30 | PHY-0106 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_8_4_open` | open | OQP-35: AME(8,4) 存在性 |
| 31 | PHY-0107 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_8_6_open` | open | OQP-35: AME(8,6) 存在性 |
| 32 | PHY-0108 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_8_10_open` | open | OQP-35: AME(8,10) 存在性 |
| 33 | PHY-0109 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_9_6_open` | solved | OQP-35: AME(9,6) 存在性（已解基准） |
| 34 | PHY-0110 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_9_10_open` | solved | OQP-35: AME(9,10) 存在性（已解基准） |
| 35 | PHY-0111 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_10_6_open` | open | OQP-35: AME(10,6) 存在性 |
| 36 | PHY-0112 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_10_10_open` | open | OQP-35: AME(10,10) 存在性 |
| 37 | PHY-0113 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_11_3_open` | open | OQP-35: AME(11,3) 存在性 |
| 38 | PHY-0114 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_11_6_open` | open | OQP-35: AME(11,6) 存在性 |
| 39 | PHY-0115 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_12_6_open` | open | OQP-35: AME(12,6) 存在性 |
| 40 | PHY-0116 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `ame_12_10_open` | open | OQP-35: AME(12,10) 存在性 |
| 41 | PHY-0117 | `FormalConjectures/OpenQuantumProblems/35.lean` :: `oqp_35` | open | OQP-35: AME 存在性分类 |
| 42 | PHY-0118 | `FormalConjectures/OpenQuantumProblems/38.lean` :: `ppt_squared_conjecture` | solved | OQP-38: PPT 平方猜想反驳（已解基准） |
| 43 | PHY-0119 | `FormalConjectures/OpenQuantumProblems/38.lean` :: `ppt_squared_conjecture.variants.dim_ten` | solved | OQP-38: PPT 映射复合（dim 10，已解基准） |
| 44 | PHY-0120 | `FormalConjectures/OpenQuantumProblems/38.lean` :: `ppt_squared_conjecture.variants.maps` | solved | OQP-38: 两映射 PPT 平方猜想（已解基准） |
| 45 | PHY-0121 | `FormalConjectures/OpenQuantumProblems/38.lean` :: `ppt_squared_conjecture.variants.dim_twenty_one` | solved | OQP-38: PPT 信道平方（dim 21，已解基准） |
| 46 | PHY-0122 | `FormalConjectures/OpenQuantumProblems/38.lean` :: `ppt_squared_conjecture.variants.channel_square` | solved | OQP-38: 保迹 PPT 信道平方（已解基准） |
| 47 | PHY-0123 | `FormalConjectures/OpenQuantumProblems/38.lean` :: `ppt_squared_conjecture.variants.dim_two` | solved | OQP-38: PPT 平方（dim 2，已解基准） |
| 48 | PHY-0124 | `FormalConjectures/OpenQuantumProblems/38.lean` :: `ppt_squared_conjecture.variants.dim_three` | solved | OQP-38: PPT 平方（dim 3，已解基准） |
| 49 | PHY-0125 | `FormalConjectures/OpenQuantumProblems/38.lean` :: `ppt_squared_conjecture.variants.dim_four` | open | OQP-38: PPT 平方（dim 4） |
| 50 | PHY-0126 | `FormalConjectures/OpenQuantumProblems/40.lean` :: `refined_bmv.parts.lower` | open | OQP-40: refined BMV 下界 |

*冻结日期：2026-12-21*

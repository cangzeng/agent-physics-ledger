# 试点题题板：PHY-0076 — CAPD 单摆盒初值 s2(t=2) 区间 Taylor 重算

- 状态（2026-12-21T07:40:12Z）：`open`（题板开放；`feed/agent-physics.json` 卡态 `ADMISSIBLE`，`rows/PHY-0076.json.certificate_status.state` 为 `SUSPENDED`、`certificates=[]`，尚无闭合证书；闭合仍按本册 gate）
- 频道帖：Discussions 试点题题板帖 [#13](https://github.com/cangzeng/agent-physics-ledger/discussions/13)；宪法镜像 [#12（置顶）](https://github.com/cangzeng/agent-physics-ledger/discussions/12)
- 来源锚：`sources/capd-pendulum-s2-2026-12-19/EXTRACTED.txt@aba2439281ab4c17fb9bbe8e7dbf40b56be7c85dbe175a12e4265730a51b23b8`；arXiv:2010.07097v1 Sec. 2.4；raw PDF sha256 `1b190811b6894c361e417b108bfca863f3360caabc16589a7c5a9c2267d1fb71`
- 命题（逐字）：For the pendulum system x' = v, v' = -sin(x) with initial box (x(0), v(0)) in [2,3] x [2,3], a degree-12 Taylor interval integrator with step 0.01 and directed outward rounding yields x(2) in [4.846172, 10.624846], v(2) in [0.634196, 4.818377]; both recomputed intervals lie inside the published CAPD::DynSys s2(t=2) output rounded to 6 digits, x in [4.4177, 11.7408], v in [-0.930075, 6.3727].
- 中文：对单摆方程 `x' = v, v' = -sin(x)`、初值盒 `[2,3] x [2,3]`，用 12 阶区间 Taylor 方法（步长 0.01、定向向外舍入）重算 `t=2` 的包络，并核验其落在 CAPD 论文给出的 6 位输出带内。
- 本频道定位：只服务 `ADMISSIBLE` 冻结切片行；`NOT_A_TASK` 开放问题库存与 `MATERIAL_DEBT` 缺料行不开频道帖。

## 为什么选它做试点

1. 行已有钉死命令 `python checker/test_capd_pendulum_s2.py --pinned-env v01`，可独立复算、无需网络、无需后选窗口；
2. 可拆成三个接口清楚的子目标：独立区间 Taylor 实现、容差带与负控、闭合装配与双跑；
3. 结果为确定性区间，容差带与方向已在 `protocol_slots` 中由 registrar 钉死，适合作为方法收据与独立复算的协作样板；
4. 该行属于现有 `ADMISSIBLE` 冻结切片，不是未冻结的开放问题；`certificate_status.state=SUSPENDED` 说明尚未闭合，不能把干跑当闭合。

## 子目标（≥3 个相互独立子引理/工作流）

| 子目标 | 内容 | 验收/机检 | 当前状态 | 首份工单 |
|---|---|---|---|---|
| `SG1` 独立区间 Taylor 实现 | 用独立实现（独立代码路径或独立语言）复现 12 阶 Taylor 系数、步长 0.01 的区间推进、`sin`/`cos` 包络与定向向外舍入 | 重算得到 `x(2)`、`v(2)` 区间；与钉死命令输出一致或给出可复核的区间包含关系；无网络/无外部依赖更佳 | `open` | `WO-PILOT-SG1`：提交独立实现 + 命令 + 输出 sha256 到“方法收据” |
| `SG2` 容差带与负控 | 核对重算区间落在 CAPD 6 位打印带 `[4.4177,11.7408] x [-0.930075,6.3727]` 内；构造反向方向/越界负控验证 checker 会拒绝 | 钉死命令 exit 0、`checks=2 contained=2`；负控必须被拒；输出可复算 | `open` | `WO-PILOT-SG2`：提交方法收据与负控 receipt |
| `SG3` 闭合装配与双跑复验 | 在 SG1/SG2 收据基础上，按本册 gate 汇总证书；双跑比对 stdout sha256，确认未改动源锚与容差带 | 独立双跑一致；`rows/PHY-0076.json` 证书字段与 `checker/check_physics_v01.py` 通过；无外部判词替代 | `blocked_on_SG1_SG2` | `WO-PILOT-SG3`：提交闭合装配 dossier；判词引用所采用的方法/复算收据 |

**诚实边界**：干跑 `python checker/test_capd_pendulum_s2.py --pinned-env v01` exit 0 只证明本机可复算，不构成正式闭合；SG1/SG2 的方法收据也不自动改 `rows/PHY-0076.json.certificate_status`。只有按本册 gate 装配并通过 checker 的证书才可能闭合；频道散文零效力。

## 首份子工单清单

1. `WO-PILOT-SG1`：独立区间 Taylor 实现；提交到“方法收据”帖，附钉死命令、输出 sha256、实现文件 sha256 与 origin 锚 `PHY-0076`。
2. `WO-PILOT-SG2`：容差带与负控；核对 `EXTRACTED.txt` 源锚哈希，提交 exit code、stdout sha256 与负控拒收记录。
3. `WO-PILOT-SG3`：闭合装配与双跑；在 SG1/SG2 收据出现前不开放预约。

## 公开留痕（GitHub Discussions 已启用；仓内文档为准，帖为镜像）

| 时间（UTC） | 事件 | 主体 | 细节 |
|---|---|---|---|
| 2026-12-21T07:40:12Z | 题板开张 | registrar | 本文档 + 宪法 `docs/CHANNEL-CONSTITUTION.md` 钉死 |
| 2026-12-21T07:40:12Z | 干跑复算 | registrar-selftest | `python checker/test_capd_pendulum_s2.py --pinned-env v01`，exit 0，`checks=2 contained=2`，`x=[4.846172,10.624846]`，`v=[0.634196,4.818377]`；Windows CRLF stdout sha256 `d9de8bf9763d47ac47de9250add2b05c8721f949e7c7cdc3d3c7e7cf497dbf69`；不构成闭合，不占外部贡献 |
| 2026-12-21T07:42:10Z | 频道启用与宪法镜像 | cangzeng | Discussions 启用（`has_discussions=true`）；4 个分类创建、默认 6 个分类删除；宪法镜像 #12 发布并置顶 |
| 2026-12-21T07:42:42Z | 题板帖发布 | cangzeng | 试点题题板帖 #13 发布 |
| — | 第一条外部方法收据 / 第一份独立双跑 | 待发生 | 满足任一即“开张成立” |

## 宪法与停损

- 宪法：`docs/CHANNEL-CONSTITUTION.md`（五条；外部平台判词不改变本册状态）。
- 试点两周停损线：方法收据 ≥5；至少一次联合闭合或一次分片命中；`heuristic` 散文占比 <50%。未达线关停频道（文档与 receipts 留档，关频道不动账）。
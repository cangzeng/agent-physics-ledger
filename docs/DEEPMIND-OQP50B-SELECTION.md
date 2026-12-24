# DeepMind 物理开放问题 50B 选目（PHY-0127..PHY-0176）

- 冻结时间：2026-12-24T10:10:00+08:00；源仓 `google-deepmind/formal-conjectures` main commit `5f2098d5aa4410777edbbc2d49b5b8671eec7835`；release tag `bench-v1-lean4.27.0` @ `7a41db3d761324599812d6ca6cb6a9f311046dc7`。
- 来源与口径：`@[category research open]` 的物理/数学物理开放问题库存；全部 50 条均为 open，不含已解基准。
- 去重：排除物理册已有全部 (item, decl) 与既有行路径（含 2026-12-21 的 OQP50）；与 50B 数学批次无交集。
- 物理口径说明：当前快照 `OpenQuantumProblems/` 共 34 条 open，其中 32 条已在 PHY-0077..0126 登记，新增仅 2 条（`OpenQuantumProblems/34.lean` 的两个 C_qa 半代数变体）。为满足 50 条，其余 48 条取自 FormalConjectures 中物理/数学物理相邻的 open 声明：量子信息与量子基础、流体与统计物理、力学与广义相对论背景、PDE/谱理论/随机矩阵与动力系统。该口径在源头并未被上游单独标为 physics；本表按主题逐条列明，供复核。
- 分类：`lane=open-problem`、field=physics、upstream_status=open、`NOT_A_TASK`；无冻结命令、无观测切片；不构成闭合。

| # | row_id | 源声明 | 文件锚 | 目录 | 主题 |
|---:|---|---|---|---|---|
| 1 | PHY-0127 | `oqp_34.variants.three_settings_two_outcomes` | `FormalConjectures/OpenQuantumProblems/34.lean#L270-L272` | OpenQuantumProblems | OQP-34：3 设置 2 结果半代数性 |
| 2 | PHY-0128 | `oqp_34.variants.two_settings_three_outcomes` | `FormalConjectures/OpenQuantumProblems/34.lean#L276-L278` | OpenQuantumProblems | OQP-34：2 设置 3 结果半代数性 |
| 3 | PHY-0129 | `kochen_specker_minimum` | `FormalConjectures/Arxiv/2306.13319/KochenSpeckerMinimum.lean#L134-L136` | Arxiv | 最小 Kochen–Specker 向量组（R^3） |
| 4 | PHY-0130 | `maxwell_conjecture.variants.three_charges` | `FormalConjectures/Arxiv/2607.27197/MaxwellConjecture.lean#L245-L250` | Arxiv | Maxwell 猜想：三电荷临界点 |
| 5 | PHY-0131 | `maxwell_conjecture.variants.polynomial_bound` | `FormalConjectures/Arxiv/2607.27197/MaxwellConjecture.lean#L265-L270` | Arxiv | Maxwell 猜想：n 电荷平衡点多项式界 |
| 6 | PHY-0132 | `superpolynomial_stabilizer_rank` | `FormalConjectures/Arxiv/2106.03214/StabilizerRank.lean#L204-L207` | Arxiv | 稳定子秩超多项式下界 |
| 7 | PHY-0133 | `quantum_mds` | `FormalConjectures/Arxiv/1907.07733/QuantumMDS.lean#L147-L150` | Arxiv | 量子 MDS 码 Huber–Grassl 猜想 12 |
| 8 | PHY-0134 | `exists_non_superbalanced_facet_witness` | `FormalConjectures/Arxiv/2611.21726/HolographicSuperbalance.lean#L50-L57` | Arxiv | 六方静态全息熵锥非超平衡面 |
| 9 | PHY-0135 | `cycle_mixing` | `FormalConjectures/Arxiv/quant-ph.0209106/CycleMixing.lean#L100-L102` | Arxiv | 连续时间量子游走 C_n 混合 |
| 10 | PHY-0136 | `conjecture_one` | `FormalConjectures/Arxiv/1102.4662/AtiyahSutcliffe.lean#L114-L116` | Arxiv | Atiyah–Sutcliffe 猜想 1 |
| 11 | PHY-0137 | `almost_everywhere_global` | `FormalConjectures/Paper/SimonsGlobalExistence.lean#L47-L52` | Paper | Newton 引力几乎处处全局解 |
| 12 | PHY-0138 | `smale_6` | `FormalConjectures/Paper/Smale06.lean#L80-L81` | Paper | Smale 第六问题 |
| 13 | PHY-0139 | `berry_tabor_level_spacing_conjecture` | `FormalConjectures/Paper/BerryTaborLevelSpacingConjecture.lean#L323-L327` | Paper | 矩形台球 Berry–Tabor 能级间距 |
| 14 | PHY-0140 | `lieb_thirring_3d_conjecture` | `FormalConjectures/Paper/LiebThirring3DConjecture.lean#L133-L139` | Paper | 三维 Lieb–Thirring 猜想 |
| 15 | PHY-0141 | `unitary_orbit_amplification` | `FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L258-L261` | Paper | 正规矩阵酉轨道放大问题 |
| 16 | PHY-0142 | `sidoravicius_orrw_z2_recurrence_conjecture` | `FormalConjectures/Paper/OnceReinforcedRandomWalkZ2Conjecture.lean#L226-L229` | Paper | Z² 一次强化随机游走常返性 |
| 17 | PHY-0143 | `connectiveConstant_integerLattice` | `FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L172-L175` | Wikipedia | 整数格连通常数 μ(Z^d) |
| 18 | PHY-0144 | `saw_critical_exponent` | `FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L200-L205` | Wikipedia | 自避游走临界指数 γ |
| 19 | PHY-0145 | `saw_critical_exponent_dim_four` | `FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L217-L223` | Wikipedia | 四维自避游走对数修正 |
| 20 | PHY-0146 | `saw_universality` | `FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L236-L248` | Wikipedia | 二维自避游走临界指数普适性 |
| 21 | PHY-0147 | `navier_stokes_existence_and_smoothness_R3` | `FormalConjectures/Millennium/NavierStokes.lean#L307-L310` | Millennium | 三维 Navier–Stokes 光滑解存在性 |
| 22 | PHY-0148 | `navier_stokes_existence_and_smoothness_periodic` | `FormalConjectures/Millennium/NavierStokes.lean#L314-L317` | Millennium | 周期 Navier–Stokes 光滑解存在性 |
| 23 | PHY-0149 | `hot_spots_conjecture` | `FormalConjectures/Paper/HotSpots.lean#L157-L161` | Paper | 热斑猜想（凸平面区域） |
| 24 | PHY-0150 | `hot_spots_conjecture.variants.strong` | `FormalConjectures/Paper/HotSpots.lean#L169-L173` | Paper | 强热斑猜想（凸平面区域） |
| 25 | PHY-0151 | `conjecture2` | `FormalConjectures/OEIS/11545.lean#L84-L88` | OEIS | 弹性碰撞球墙系统碰撞次数 |
| 26 | PHY-0152 | `exists_nowhereDense_spectralSet` | `FormalConjectures/Arxiv/2209.04540/SpectralSetsAndWeakTiling.lean#L47-L51` | Arxiv | 无处稠密谱集存在性（KLM 7.1） |
| 27 | PHY-0153 | `isSpectral_right_of_product_of_convexBody` | `FormalConjectures/Arxiv/2209.04540/SpectralSetsAndWeakTiling.lean#L110-L113` | Arxiv | 凸体乘积谱性蕴含（KLM 7.2） |
| 28 | PHY-0154 | `koldobsky_discrete_slicing_linear` | `FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean#L83-L93` | Paper | Koldobsky 线性离散切片猜想 |
| 29 | PHY-0155 | `koldobsky_discrete_slicing_general_lattice` | `FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean#L104-L116` | Paper | Koldobsky 一般格离散切片猜想 |
| 30 | PHY-0156 | `fourier_restriction_conjecture` | `FormalConjectures/Paper/FourierRestrictionConjecture.lean#L158-L166` | Paper | Stein Fourier 限制猜想 |
| 31 | PHY-0157 | `fourier_restriction_conjecture.variants.dim_three_linfty` | `FormalConjectures/Paper/FourierRestrictionConjecture.lean#L173-L179` | Paper | 三维 L∞→Lq Fourier 限制 |
| 32 | PHY-0158 | `poisson_conjecture.variants.dimension_one` | `FormalConjectures/Arxiv/math.0608009/PoissonConjecture.lean#L133-L134` | Arxiv | 一维 Poisson 猜想 |
| 33 | PHY-0159 | `bergman_toeplitz_zero_product_problem` | `FormalConjectures/Paper/BergmanToeplitzZeroProductProblem.lean#L121-L126` | Paper | Bergman 空间 Toeplitz 零积问题 |
| 34 | PHY-0160 | `problem_11.parts.i` | `FormalConjectures/Arxiv/1103.3808/MultipleErgodicAverages.lean#L50-L56` | Arxiv | 多重遍历平均逐点收敛（第一平均） |
| 35 | PHY-0161 | `problem_11.variants.linear` | `FormalConjectures/Arxiv/1103.3808/MultipleErgodicAverages.lean#L87-L93` | Arxiv | 多重遍历平均线性情形 |
| 36 | PHY-0162 | `conjecture_1_3` | `FormalConjectures/Arxiv/2303.01089/FurstenbergTimesPTimesQ.lean#L74-L79` | Arxiv | ×p,×q 不变测度猜想 |
| 37 | PHY-0163 | `isMaxRank_cube` | `FormalConjectures/Arxiv/0805.3777/TensorRank.lean#L376-L378` | Arxiv | 复张量最大秩开放问题 |
| 38 | PHY-0164 | `circulant_butson_conjecture` | `FormalConjectures/Arxiv/1903.07334/CirculantButson.lean#L100-L102` | Arxiv | 循环 Butson Hadamard 矩阵存在性 |
| 39 | PHY-0165 | `vu_permanent` | `FormalConjectures/Arxiv/2005.02797/ZeroPermanent.lean#L49-L51` | Arxiv | Vu 零永久式概率衰减猜想 |
| 40 | PHY-0166 | `continuous_periodic_tiling_conjecture_dim_two` | `FormalConjectures/Arxiv/2211.15847/PeriodicTilingConjecture.lean#L132-L135` | Arxiv | 平面连续周期平铺猜想 |
| 41 | PHY-0167 | `conjecture_1_1` | `FormalConjectures/Arxiv/2504.17644/Margulis.lean#L41-L45` | Arxiv | Margulis 对角轨道闭性猜想 |
| 42 | PHY-0168 | `banach_mazur_rotation_problem` | `FormalConjectures/Arxiv/math.0110202/BanachMazurRotation.lean#L89-L94` | Arxiv | Banach–Mazur 旋转问题 |
| 43 | PHY-0169 | `no_perfect_code_twice_prime` | `FormalConjectures/Arxiv/2303.02349/PerfectPermutationCodes.lean#L90-L92` | Arxiv | Kendall τ 度量 1-完美置换码 |
| 44 | PHY-0170 | `vtZero_optimal` | `FormalConjectures/Arxiv/math.0207197/VTOptimality.lean#L87-L90` | Arxiv | Sloane VT_0 最优性猜想 |
| 45 | PHY-0171 | `moment_isEquiv` | `FormalConjectures/Paper/RiemannZetaMoments.lean#L69-L71` | Paper | Riemann ζ 函数第 k 矩渐近 |
| 46 | PHY-0172 | `moment_isEquiv₃` | `FormalConjectures/Paper/RiemannZetaMoments.lean#L110-L111` | Paper | ζ 三阶矩常数 |
| 47 | PHY-0173 | `moment_isEquiv₄` | `FormalConjectures/Paper/RiemannZetaMoments.lean#L116-L118` | Paper | ζ 四阶矩常数 |
| 48 | PHY-0174 | `moment_isEquivₖ` | `FormalConjectures/Paper/RiemannZetaMoments.lean#L123-L126` | Paper | Keating–Snaith ζ 矩常数 c_k |
| 49 | PHY-0175 | `gonek_conjecture` | `FormalConjectures/Paper/GonekConjecture.lean#L122-L124` | Paper | Gonek 猜想（ζ' 倒数和） |
| 50 | PHY-0176 | `van_dam_haemers_conjecture` | `FormalConjectures/Arxiv/2309.09788/VanDamHaemersConjecture.lean#L58-L62` | Arxiv | Van Dam–Haemers 邻接谱唯一性 |

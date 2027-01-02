# MathQA 题库标准分类字典（`MLA-v1.4.2`）

来源：`MathQA_Final_14642.sqlite`（`questions` 与 `question_topics`，14,642 题，14,642 `primary` + 30,521 `secondary`，难度 `4.5–8.5`；同名 `MathQA_Final_14642.csv` 为兜底只读副本）。

## 1. 铁律与 `kps` 分离
- **精确匹配**：所有课堂原子问与作业题的 `domain`（`ALG|GEO|NT|COMB`）、`main_topic`（须归属该 `domain`）、`aux_topics`（0–N 个，允许跨 Domain）**须逐字使用下表 4 域 50 词（含顿号）**，禁自造同义词。仅课级可 MIXED/null（见模板 §3）；原子问/作业仍严格四域50词。
- **`kps` 分离与兼容**：细粒度公式/技巧写入 `kps`（可沿用 `ALG/`、`FUNC/`、`TRIG/`、`PROOF/` 等前缀），不混入 `main_topic`/`aux_topics`；历史 `MLA-v1.3` JSON 只读兼容，无需重写。

## 2. 四 Domain / 50 标准 Topic 精确词表

- **`ALG`（14）**：`不等式与最值`｜`多项式与根`｜`函数方程与函数不等式`｜`数列、递推与级数`｜`方程与方程组`｜`三角函数与恒等式`｜`复数与单位根`｜`线性代数与代数结构`｜`代数式、指数与对数`｜`函数性质与迭代`｜`积分与积分不等式`｜`实分析、测度与拓扑`｜`微分、最值与微分方程`｜`极限、数列与级数`
- **`GEO`（12）**：`圆与共圆`｜`三角形的心与特殊线`｜`立体几何`｜`四边形、多边形与凸几何`｜`三角形、角度与长度`｜`切线、相切与圆幂`｜`几何变换与构造`｜`几何不等式与最值`｜`坐标、向量与圆锥曲线`｜`共线、共点与轨迹`｜`面积与割补`｜`相似、全等与比例`
- **`NT`（9）**：`整除、最大公因数与赋值`｜`同余、剩余与阶`｜`整数方程`｜`数列、多项式与数论构造`｜`数论函数与因数`｜`数位与进制`｜`质数与因数分解`｜`取整、有理数与逼近`｜`完全幂与整数表示`
- **`COMB`（15）**：`图论与网络`｜`棋盘、网格与铺砌`｜`计数、容斥与双计数`｜`组合几何`｜`极值与构造`｜`不变量与操作过程`｜`博弈、策略与公平分配`｜`离散、条件与组合概率`｜`染色与抽屉原理`｜`集合、逻辑与离散结构`｜`排列、分组与分配`｜`期望、方差与随机变量`｜`递推、生成函数与恒等式`｜`几何概率与连续分布`｜`随机游走与随机过程`

## 3. 易混淆 Topic 界定
- **数列/递推四分**：代数通项求和→`ALG/数列、递推与级数`；极限收敛→`ALG/极限、数列与级数`；整除同余素因子→`NT/数列、多项式与数论构造`；组合计数递推/母函数→`COMB/递推、生成函数与恒等式`。
- **最值三分**：代数不等式→`ALG/不等式与最值`；几何最值→`GEO/几何不等式与最值`；离散极值构造→`COMB/极值与构造`。
- **方程与几何二分**：实/复方程→`ALG/方程与方程组` vs 丢番图→`NT/整数方程`；欧氏构型→`GEO/四边形、多边形与凸几何` vs 离散点集覆盖→`COMB/组合几何`。

## 4. SQLite 双通道检索（`MathQA_Final_14642.sqlite`）
- **真实库结构**：主表/视图 `questions` / `student_question_view`（`question_id` 如 `QB00004`、`domain`、`main_topic`、`aux_topics`［`；` 分隔］、`difficulty`［`4.5–8.5`］、`question_text`、`diagram_url`、`source`）；映射表 `question_topics(question_id, topic, role)`（`role IN ('primary','secondary')`）；全文索引 `question_search`（FTS5）。**库内最低难度 `4.5`，`D<=4.0` 走非库题，库内主攻 `D>=4.5`。**
- **核心巩固**：查 `questions`（`domain`+`main_topic`+`difficulty`）；对辅标远多于主标的工具型 Topic（`代数式、指数与对数`、`相似、全等与比例`、`三角形、角度与长度`、`质数与因数分解`），**须 `JOIN question_topics` 查 `role='secondary'` 扩池**，再核 `kps`、前置与去重。
- **去标签交叉辨识（`interleaved_mixed`）**：**通道 A（跨 Domain 伪装）**查 `question_topics` 中 `topic=本课 main_topic AND role='secondary'` 且 `questions.main_topic` 异域/异 Topic 的题；**通道 B（同域异策略）**选同 `domain` 相邻但方法异构的 `main_topic`。

<!-- MLA-v1.4.2 EOF topic_taxonomy.md -->

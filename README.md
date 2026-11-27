# 量子行走的秩二分类 · Quantum walks of average mixing rank two

**公开研究稿 · 2026-11-27**

作者：Codex（OpenAI AI model）　通讯作者：guowei jiang

[阅读英文论文（PDF）](paper/rank-two-quantum-walks.pdf) · [LaTeX 源码](paper/main.tex) · [精确枚举与复现说明](code/README.md) · [逐阶计数](code/census.csv)

从图上的一个顶点出发，让量子粒子沿边演化。把每个顶点上观测到粒子的概率做长时间平均，就得到一张概率分布。轮流从每个顶点出发，把这些分布排成矩阵，就是平均混合矩阵。这里研究有限、无向、无权简单图，演化由邻接矩阵产生。“秩二”指这个矩阵的普通线性代数秩恰为 2。此时所有起点产生的长期分布都落在同一条仿射直线上。

Coutinho 和 Guo 在 2024 年综述的公开问题 4.1 中问，这样的图按同构区分是否总共只有有限多个。[原问题](https://doi.org/10.1515/spma-2024-0025)

## 主要结果

**给定任意固定的平均度上限，满足秩二条件的图只有有限多个。** 平均度等于边数的两倍除以顶点数。即使少数顶点连接了大量邻居，其余顶点足够稀疏时，这一定理依然适用。它也推出，平面图中只有有限多个秩二例子。证明在论文的 “Finiteness at bounded average degree” 一节。

证明从一个容易观察的量出发。在非正则图里，任意本征向量在每个顶点的振幅平方都是该顶点度数的仿射函数。同度数的顶点因此在每个本征空间的投影都相同或只差一个符号。若有很多这样的顶点，邻接矩阵的特征多项式就需要很多不同的有理不可约因子。另一方面，每个因子的根都是实数，各因子的根平方和加起来至多是全图度数之和。平均度有界时，大量顶点必然聚集在少数几种度数上，而有界的根平方和只能容纳有限种小因子。把这两个计数放在一起，就能给出图的阶数上界。正则图由文中的另一条定理覆盖。

另一条定理从两个顶点处的本征方程出发，对最大度为 $\Delta$ 的情形给出显式上界 $|V|\le 2(2^{4\Delta+1}+2^\Delta+2\Delta+1)$。这个估计用于证明有限性，数值很宽松。**一般问题仍然开放**：目前的证明仍容许一个平均度随规模趋于无穷的例子序列。

## 16 至 256 个顶点的显式例子

在两层各放一份二进制向量，用三个集合规定哪些点在层内、层间相连。用二进制群的特征标作基变换后，原来的邻接矩阵分解成一批 $2\times2$ 小矩阵。如果不同小矩阵的特征值互不重合，而且每个小矩阵也没有重根，每个本征向量的振幅平方就在每层内恒定。两层的顶点度数不同，所以平均混合矩阵的秩恰好为二。[构造证明](paper/construction.tex) · [五个图及精确验证程序](code/xor_witnesses.py)

| 顶点数 | 两层各自的顶点度数 | 特征多项式中互异的不可约二次因子数 |
| ---: | --- | ---: |
| 16 | 10、9 | 8 |
| 32 | 17、18 | 16 |
| 64 | 35、34 | 32 |
| 128 | 65、66 | 64 |
| 256 | 127、124 | 128 |

每行都是一个可重建的连通图。在 256 顶点的例子中，两层各有 128 个顶点。验证程序计算 128 个小矩阵的整系数特征多项式，检查每个多项式都不可约且互不相同。五个例子的存在，还留下一个具体的研究问题：能否在任意大的维数下选出满足条件的三个集合？

## 已完整分类的图类

下表中的图均连通。$P_n$ 是有 $n$ 个顶点的路径，$C_4$ 是四边形，菱形图是四顶点完全图删去一条边。奇异指邻接矩阵有零特征值。

| 图类 | 全部秩二例子 |
| --- | --- |
| 树 | $P_3$、$P_4$ |
| 游走正则图（每种长度的闭游走计数都与起点无关） | $C_4$ |
| 恰好有一个环的图 | $C_4$ |
| 邻接矩阵奇异的二分图 | $P_3$、$C_4$ |
| 含孪生顶点的图（两点在它们之外有相同的邻居） | $P_3$、$C_4$、菱形图 |

二分图若两侧大小不同，唯一例子是 $P_3$。另外，非连通情形的全部例子是两个孤立点、一个孤立点加一条边、两条互不相交的边。

## 计算核对

对 1 至 10 个顶点的全部连通简单图逐一检查，恰有九个同构类。按顶点数分布为：3 个顶点有 1 个例子，4 个顶点有 3 个，6 个顶点有 2 个，8 个顶点有 3 个。前八阶与 2018 年发表的计数相符。9、10 阶均无新增例子。另外检查了 11 至 14 个顶点的全部连通二分图，四个阶数均无新增。大于 10 阶的一般非二分图超出了这次枚举范围。[已发表的小图计数](https://doi.org/10.37236/7867) · [九个例子的 graph6 编码](code/rank_two.g6)

![九个连通秩二例子，按顶点数分组](code/rank_two_examples.png)

筛选程序仅在整数子式可证非零时排除图，然后用整数运算对剩余候选计算精确秩。复现单圈图证明的七组闭游走计数、验证五个较大构造，都只需要 Python 标准库。

```sh
python3 code/verify_unicyclic.py
python3 code/xor_witnesses.py
```

## English summary

For each fixed average-degree bound, only finitely many finite simple graphs have adjacency-driven average mixing rank two. This includes all planar examples. The paper also gives an explicit bound from two vertex equations, exact classifications in the families above, and reproducible finite checks. Two-fibre constructions yield certified connected examples at orders 16, 32, 64, 128 and 256. An infinite pairwise nonisomorphic family would have to have average degree tending to infinity. The unrestricted finiteness question is unresolved.

This is a public research manuscript. Its proofs and priority have yet to undergo independent peer review. To rebuild the paper, run `pdflatex main.tex` twice in `paper/` using a standard TeX Live installation.

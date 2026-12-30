"""Chinese text for long pages of the site shell (used only when CTG_LANG=zh).

Keys mirror the English sources: ``ABOUT_PAGE`` ↔ ``process_homepage._ABOUT_PAGE``;
the three DIRECTION dicts ↔ the dicts in ``direction_cards.py``. A key missing here falls back
to the English text, so when you add or rewrite an English card, add or update it here too.
Citations (authors, PMIDs, journals, tool names) stay as in the English text.
"""

ABOUT_PAGE = """---
hide:
  - navigation
  - tags
tags:
  - About
---

# 关于

## 简介

CTGCatalog（全称 Complex Trait Genetics Catalog）是复杂性状遗传学的精选资源目录，涵盖基因型与表型、GWAS、结果解读与药物，以及各环节的 AI 应用。本站由一位研究者维护，不以全面为目标。

## 收录标准

| 领域 | 收录 | 不收录 |
|---|---|---|
| 复杂性状遗传学 | 用于复杂性状遗传分析的队列、汇总统计、工具、文献与项目 | 与复杂性状无关的通用基因组学资源 |
| 基因组学 AI | 以基因组、遗传或分子数据为输入，或用于遗传学与基因组学问题的 AI | 通用大语言模型、聊天助手与编程工具 |
| 临床与多模态 | 可与 GWAS 衔接的临床、影像、生理信号与化学资源 | 无法与 GWAS 衔接的资源 |
| 测序与基因分型 | 改变 GWAS 能力的技术里程碑 | 平台与产品更新 |
| 遗传学支持的药物 | 靶点有明确人类遗传学证据，且已获批或进入 3 期的药物 | 早期项目；缺乏人类遗传学证据的靶点 |

- **出处**：每个条目须有同行评审论文；近期 AI 研究可引用预印本，并予以标明。
- **AI 条目**：已有遗传研究使用的标为“已用于遗传学研究”，其余标为“潜在”，详见[按 GWAS 步骤查看 AI](AI_GWAS_links.md)。
- **专题**：[专题](Highlights.md)仅列主要里程碑与代表案例。

## 维护

条目以 JSON 文件存于 [GitHub 仓库](https://github.com/Cloufield/CTGCatalog)，文献信息取自 PubMed，变更见[更新记录](Whats_New/index.md)。条目内容保留英文原文。

## 相关网站

- [GWASLab](https://cloufield.github.io/gwaslab-agent/)：GWAS 汇总统计 Python 工具包
- [GWASTutorial](https://cloufield.github.io/GWASTutorial/)：GWAS 实践教程
- [GWASLab 博客](https://gwaslab.org/)：GWAS 方法笔记与随笔

本站与 [NHGRI-EBI GWAS Catalog](https://www.ebi.ac.uk/gwas/)（变异–性状关联数据库）是两个不同的资源。

## 建议与勘误

请提交 [GitHub issue](https://github.com/Cloufield/CTGCatalog/issues)，或发送邮件至 [gwaslab@gmail.com](mailto:gwaslab@gmail.com)。

## 关注 GWASLab

<aside class="gwas-follow" aria-label="关注 GWASLab" data-nosnippet>
<a class="gwas-follow__qr" href="assets/wechat-qr.png" aria-label="查看微信公众号 GWASLab 二维码原图"><img src="assets/wechat-qr.png" width="540" height="719" alt="微信公众号 GWASLab 二维码" loading="lazy"></a>
<div>
<strong>微信公众号 GWASLab</strong>
<span class="gwas-follow__hint">扫码关注，读 GWAS 笔记与随笔</span>
<a class="gwas-follow__zhihu" href="https://www.zhihu.com/people/gwaslab">知乎 GWASLab <span aria-hidden="true">↗</span></a>
</div>
</aside>
"""


SECTION_DIRECTION: dict[str, str] = {
    "AI": """\
**基因组学与生物医学研究中的 AI**

AI 栏目关注人工智能与人类基因组学的交汇，按资源类型分组：**模型**（DNA 语言模型、序列到功能、变异效应、蛋白、单细胞、临床与病理）、**AI for GWAS**（在遗传研究中使用 AI 的研究与方法）、**智能体**（按用途分组）以及**数据集与基准**。主要发展脉络：

- **基因组基础模型**（DNA/RNA）：从基于 BPE 的分词器（DNABERT, Ji *et al.* PMID 33538820, *Bioinformatics* 2021），到反向互补等变架构（HyenaDNA, Nguyen *et al.* *NeurIPS* 2023；Caduceus, Schiff *et al.* *ICML* 2024），再到全基因组自回归模型（Evo 2, Brixi *et al.* PMID 41781614, *Nature* 2026；Genos, Lin *et al.* PMID 41122975, *GigaScience* 2025），以及面向变异效应、考虑系统发育的模型（GPN-Star, Ye *et al.* PMID 42717086, *Nature* 2026）。规模化趋势：上下文窗口从千碱基扩展到兆碱基，从单一物种走向跨物种泛化。

- **病理基础模型**：2024 年集中爆发 —— 自监督全切片图像模型（UNI, Chen *et al.* *Nat Med* 2024；Virchow, Vorontsov *et al.* *Nat Med* 2024；Prov-GigaPath, Xu *et al.* PMID 38778098, *Nature* 2024）→ 用于多模态解读的视觉-语言对齐（CONCH, Lu *et al.* *Nat Med* 2024；TITAN, Ding *et al.* *Nat Med* 2025）→ 知识增强架构（KEEP, Zhou *et al.* PMID 41720085, *Cancer Cell* 2026）。

- **AI for GWAS**：基于 CNN/U-Net 的影像表型构建（Haas *et al.* PMID 34957434, *Cell Genom* 2021；Khurshid *et al.* PMID 36944631, *Nat Commun* 2023）→ 直接从原始图像进行自监督对比学习（iGWAS, Xie *et al.* PMID 38728357, *PLoS Genet* 2024）→ 基于 Transformer 的关联方法（InsightGWAS, Meng *et al.* PMID 41372126, *Nat Commun* 2025）→ AI 增强的 GWAS 后解读（PoPS, Weeks *et al.* PMID 37443254, *Nat Genet* 2023）。

- **自主 AI 智能体**：从辅助诊断工具（AI-MARRVEL, Mao *et al.* PMID 38962029, *NEJM AI* 2024）到完全自主的科学发现 —— 假设生成、实验设计与执行（AI Scientist, Lu *et al.* PMID 41882133, *Nature* 2026；Robin, Ghareeb *et al.* PMID 42156546, *Nature* 2026；Co-Scientist, Gottweis *et al.* *Nature* 2026）。

- **调控基因组学模型**：从短程序列到功能预测（DeepSEA, Zhou & Troyanskaya PMID 26301843, *Nat Methods* 2015），到整合表观基因组背景、细胞类型特异的长程表达模型（Enformer, Avsec *et al.* PMID 34608324, *Nat Methods* 2021；Borzoi, Linder *et al.* PMID 39779956, *Nat Genet* 2025；AlphaGenome, Avsec *et al.* PMID 41606153, *Nature* 2026）。一篇 2026 年的预印本发现，这些注释在 baselineLD 之外尚未带来更多常见变异的发现（Bass *et al.*, bioRxiv 2026）。
""",
}


TOPIC_DIRECTION: dict[tuple[str, str], str] = {
    ("AI", "GWAS"): """\
**AI 增强的 GWAS**

本页收录在遗传研究中使用机器学习的研究和方法，按 AI 所在的环节分组：

- **影像衍生表型**：有监督 CNN 从医学影像中量化性状（Haas PMID 34957434, *Cell Genomics* 2021；基于 ML 的杯盘比, Alipanahi *et al.* PMID 34077760, *AJHG* 2021；DXA 骨骼比例, Kun *et al.* PMID 37471560, *Science* 2023），以及直接把无监督 embedding 当作表型（iGWAS, Xie *et al.* PMID 38728357, *PLoS Genet* 2024；UDIP, Patel *et al.* PMID 38580839, *Commun Biol* 2024；左心室形状, Bonazzola *et al.* PMID 38523678, *Nat Mach Intell* 2024）。
- **生理信号表型**：把肺功能曲线、PPG 和心电图压缩成学习到的表示，用于 GWAS 和多基因评分（基于 ML 的 COPD, Cosentino *et al.* PMID 37069358, *Nat Genet* 2023；REGLE, Yun *et al.* PMID 38977853, *Nat Genet* 2024；M-REGLE, Zhou *et al.* PMID 40543505, *AJHG* 2025）。
- **电子病历与疾病表型**：用机器学习推断或填补病例定义（AutoComplete, An *et al.* PMID 37985819, *Nat Genet* 2023；模型推断的暴食症, Burstein *et al.* PMID 37550530, *Nat Genet* 2023；MILTON, Garg *et al.* PMID 39261665, *Nat Genet* 2024）。
- **关联检验**：神经网络协变量模型和关联检验（DeepNull、GWANN、Quickdraws；InsightGWAS, Meng *et al.* PMID 41372126, *Nat Commun* 2025）。
- **基因优先级排序**：学习得到的位点到基因模型（PoPS, Weeks *et al.* PMID 37443254, *Nat Genet* 2023；FLAMES, Schipper *et al.* PMID 39930082, *Nat Genet* 2025；CALDERA, PMID 41843578, *PLoS Genet* 2026）。
- **多基因风险**（EIR, Sigurdsson *et al.* PMID 37224538, *NAR* 2023）与**大语言模型辅助解读**（大语言模型为 GWAS 位点排序因果基因, Shringarpure *et al.* PMID 41758162, *PSB* 2026）。
- **评估**：在 27 个 UK Biobank 性状中，把基因组基础模型的打分作为功能注释，尚未在 baselineLD 之外带来更多常见变异的发现（Bass *et al.*, bioRxiv 2026）。
""",
    ("AI", "Agents"): """\
**生物医学 AI 智能体**

由大语言模型驱动的智能体，本页按用途分组：

- **统计遗传学与因果推断**：基于 GWAS 汇总统计开展分析的智能体，如孟德尔随机化（MRAgent, PMID 40194554, *Brief Bioinform* 2025；MR-MAS, PMID 42895113, *Bioinformatics* 2026）。
- **数据分析与工具调用**：调用生物信息学工具、数据库和 API 的智能体（GeneGPT, Jin *et al.* PMID 38341654, *Bioinformatics* 2024；AutoBA, Zhou *et al.* PMID 39361263, *Adv Sci* 2024；GeneAgent, Wang *et al.* PMID 40721871, *Nat Methods* 2025；Biomni, Huang *et al.* PMID 42424436, *Science* 2026；BioMedAgent, Bu *et al.* PMID 41912700, *Nat Biomed Eng* 2026）。
- **单细胞与空间智能体**：自主重新分析单细胞数据（CellVoyager, PMID 41845065, *Nat Methods* 2026）。
- **诊断与变异解读**：罕见病诊断与孟德尔变异解读（DeepRare, Zhao *et al.* PMID 41708847, *Nature* 2026；MARRVEL-MCP, Everton *et al.* PMID 42167217, *Am J Hum Genet* 2026），以及在电子病历沙盒中做临床决策（MIRA, Ferber *et al.* PMID 42310457, *Nature* 2026）。
- **假设生成**：提出并检验想法的多智能体推理（Co-Scientist, Gottweis *et al.* *Nature* 2026；Robin, Ghareeb *et al.* PMID 42156546, *Nature* 2026；Virtual Lab, Swanson *et al.* PMID 40730228, *Nature* 2025；POPPER, *ICML* 2025）。
- **文献与知识**：文献智能体（PaperQA2, FutureHouse 2024）。
- **实验设计与实验室自动化**：基因编辑、扰动筛选与化学（CRISPR-GPT, Qu *et al.* PMID 40738974, *Nat Biomed Eng* 2026；BioDiscoveryAgent, *ICLR* 2025；ChemCrow, Bran *et al.* PMID 38799228, *Nat Mach Intell* 2024）。
- **端到端科研自动化**：从想法到论文（AI Scientist, Lu *et al.* PMID 41882133, *Nature* 2026；Paper2Agent, PMID 42749808, *Nature* 2026；Kosmos；CodeScientist、Denario、AutoResearchClaw）。
- **工具生态与 MCP**：供智能体调用的共享工具层（ToolUniverse, PMID 43149759, *Nat Methods* 2026；BioContextAI, PMID 41199021, *Nat Biotechnol* 2025）。

趋势：从单一用途的聊天机器人 → 会调用工具的多智能体系统 → 自主科研。BixBench、LAB-Bench、GenoTEX 等智能体基准列在「数据集与基准」中。
""",
    ("Tools", "GxE_interactions"): """\
**基因-环境交互方法**

在全基因组研究中检测和刻画基因-环境交互（G×E）的方法：

- **早期基础**（2010–2019）：全环境交互扫描（G×Escan, Gauderman *et al.* PMID 23873611, *Genet Epidemiol* 2013；StructLMM, Moore *et al.* PMID 30478441, *Nat Genet* 2019），以及混合人群中的 G×E 扫描（Chen *et al.* PMID 30793815, *Genet Epidemiol* 2019）。

- **全基因组回归**（2020–2024）：LEMMA（Kerin *et al.* PMID 32888427, *Am J Hum Genet* 2020）和 GPLEMMA（Kerin *et al.* PMID 33367483, *Bioinformatics* 2021），用于含多个环境变量的全基因组 G×E 分析。IMRP-GxE（Zhu *et al.* PMID 38649715, *Nat Commun* 2024）引入了孟德尔随机化的思路。

- **可扩展的生物样本库方法**（2025–2026）：SPAGxECCT（Ma *et al.* PMID 40157913, *Nat Commun* 2025）通过鞍点近似校准，适用于多种性状类型。SAGELD（Xu *et al.* PMID 42304093, *Nat Comput Sci* 2026）扩展到纵向数据，借助矩阵投影和 SPA GRM 提速 10–10,000 倍，并在 UK Biobank 中发现 74 个遗传×年龄和 5 个遗传×肥胖位点。

- **综述**：人类健康中 G×E 的全面综述（Herrera-Luis *et al.* PMID 38806721, *Nat Rev Genet* 2024；Thomas *et al.* PMID 20212493, *Nat Rev Genet* 2010）。

趋势：从单一环境的横断面扫描 → 结合生物样本库规模分析的多环境、多祖源、纵向框架。
""",
}


SUBTOPIC_DIRECTION: dict[tuple[str, str, str], str] = {
    ("AI", "Models", "Clinical_and_pathology"): """\
**临床与病理模型**

本页大部分是病理基础模型，此外还有能把 UK Biobank 影像转成表型的医学影像模型（RETFound, Zhou *et al.* PMID 37704728, *Nature* 2023；CineMA, arXiv 2025）、可穿戴设备模型（腕部加速度计自监督模型, Yuan *et al.* PMID 38609437, *npj Digit Med* 2024），以及临床记录模型（Delphi-2M, Shmatko *et al.* PMID 40963019, *Nature* 2025）。病理模型自 2024 年以来增长迅速。这些计算病理模型从数百万张全切片图像中学习：

- **自监督预训练**：在无人工标注的切片图块上预训练（UNI, Chen *et al.* *Nat Med* 2024；Virchow, Vorontsov *et al.* *Nat Med* 2024；Prov-GigaPath, Xu *et al.* PMID 38778098, *Nature* 2024）。
- **视觉-语言对齐**：将组织学图像与文本描述对应起来，实现零样本任务（CONCH, Lu *et al.* *Nat Med* 2024；TITAN, Ding *et al.* *Nat Med* 2025；mSTAR, Xu *et al.* PMID 41387679, *Nat Commun* 2025）。
- **知识增强架构**：融合生物医学本体和多模态临床数据（KEEP, Zhou *et al.* PMID 41720085, *Cancer Cell* 2026；PathOrchestra, Yan *et al.* PMID 41258399, *npj Digit Med* 2025）。

趋势：从单模态的图块级模型 → 结合临床背景的多模态全切片理解。
""",
    ("AI", "Models", "DNA_language_models"): """\
**DNA/RNA 基础模型**

学习 DNA 序列表示、用于变异效应预测和基因组注释的基因组语言模型：

- **第一代**（2021-2023）：BPE 分词 + 在参考基因组上做 BERT 式预训练（DNABERT, Ji *et al.* PMID 33538820, *Bioinformatics* 2021；DNABERT-2, Zhou *et al.* *ICLR* 2024）。
- **第二代**（2023-2024）：受生物学启发的架构 —— 反向互补等变与长程算子（HyenaDNA, Nguyen *et al.* *NeurIPS* 2023；Caduceus, Schiff *et al.* *ICML* 2024）。
- **第三代**（2025-2026）：基于 Manifold Instance Mixup 的物种感知嵌入（DNABERT-S, Zhou *et al.* PMID 40662791, *Bioinformatics* 2025）、全基因组自回归训练（Evo 2, Brixi *et al.* PMID 41781614, *Nature* 2026；Genos, Lin *et al.* PMID 41122975, *GigaScience* 2025），以及多模态推理（BioReason, Fallahpour *et al.* *NeurIPS* 2025）。

规模化路径：上下文从 512bp → 1M+ bp，训练数据从单一基因组 → 全基因组比对 → 跨物种。
""",
    ("AI", "Models", "Sequence_to_function"): """\
**基因调控预测模型**

从 DNA 序列预测分子表型的深度学习模型：

- **早期工作**（2015-2018）：从短 DNA 窗口预测染色质效应（DeepSEA, Zhou & Troyanskaya PMID 26301843, *Nat Methods* 2015），以及组织特异的表达预测（ExPecto, Zhou *et al.* PMID 30013180, *Nat Genet* 2018）。
- **长程整合**（2021-2022）：借助 Transformer / 增强子架构纳入最长 200kb 上下文（Enformer, Avsec *et al.* PMID 34608324, *Nat Methods* 2021；Sei, Chen *et al.* PMID 35817977, *Nat Genet* 2022）。
- **细胞类型分辨率**（2025）：改进位置编码、组织与细胞类型特异的表达预测（Borzoi, Linder *et al.* PMID 39779956, *Nat Genet* 2025；Flashzoi, Hingerl *et al.* PMID 40905959, *Bioinformatics* 2025）。兆碱基上下文的多输出模型（AlphaGenome, Avsec *et al.* PMID 41606153, *Nature* 2026），以及从序列预测单细胞表达（Decima, Lal *et al.* PMID 42185539, *Nat Methods* 2026）。

趋势：上下文 1kb → 200kb，组织平均 → 细胞类型特异，静态 → 条件感知。
""",
}

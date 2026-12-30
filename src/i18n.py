"""Site-shell translation.

Only the shell is translated: tab / topic / category names, hub leads, card field names and
a few UI strings. Catalog entries (json/) are shown as they are, in English.

The language comes from the CTG_LANG environment variable ("en" by default), so an ordinary
``python main.py`` run is unchanged. ``tr(text)`` takes the English text the site would show
and returns the Chinese text when CTG_LANG=zh and a translation exists; otherwise the English.

Where things live:
  * short labels (tabs, topics, categories, field names, UI strings): ``ZH`` below, via ``tr()``
  * sentences with values in them: ``pick(english, chinese)`` at the call site
  * long pages (About, direction cards): ``i18n_zh_pages.py``
  * HTML templates (homepage, catalog map, biobank map): ``localize_html()``, text nodes looked up in ``ZH``

A zh build prints the English labels ``tr()`` was asked for but has no translation of.
"""

import os

LANG = os.environ.get("CTG_LANG", "en").strip().lower() or "en"
IS_ZH = LANG == "zh"


ZH: dict[str, str] = {
    # --- Sections / tabs -------------------------------------------------------------
    "Home": "首页",
    "Biobanks": "生物样本库",
    "Sumstats": "汇总统计",
    "Summary statistics": "汇总统计",
    "GWAS Tools": "GWAS 工具",
    "Tools": "工具",
    "Population Genetics": "群体遗传学",
    "References": "文献",
    "Single Cell": "单细胞",
    "Single cell": "单细胞",
    "Projects": "大型项目",
    "AI": "AI",
    "Journals": "期刊",
    "Highlights": "专题",
    "Sequencing & genotyping": "测序与基因分型",
    "Genetics-supported drugs": "遗传学支持的药物",
    "Contents": "目录",
    # --- Continents ------------------------------------------------------------------
    "Africa": "非洲",
    "America": "美洲",
    "Asia": "亚洲",
    "Europe": "欧洲",
    "Oceania": "大洋洲",
    # --- Topics ----------------------------------------------------------------------
    "Agents": "智能体",
    "Annotation": "注释",
    "Association tests": "关联检验",
    "Behaviour": "行为",
    "Colocalization": "共定位",
    "Data processing": "数据处理",
    "Datasets & benchmarks": "数据集与基准",
    "Dimension reduction": "降维",
    "Drug discovery": "药物发现",
    "Epigenetics": "表观遗传",
    "Family GWAS": "家系 GWAS",
    "Fine mapping": "精细定位",
    "Framework": "框架",
    "Function": "功能",
    "Functional": "功能",
    "Functional prediction": "功能预测",
    "Gene": "基因",
    "Gene prioritization": "基因优先级排序",
    "Gene set & pathway analysis": "基因集与通路分析",
    "General": "综合",
    "Genome": "基因组",
    "Gut microbiome": "肠道微生物组",
    "GxE": "基因-环境交互",
    "G×E interactions": "基因-环境交互",
    "Harmonization": "数据协调",
    "Heritability and genetic correlation": "遗传力与遗传相关",
    "Imaging": "影像",
    "Imputation": "基因型填补",
    "Index": "索引",
    "LD": "连锁不平衡",
    "Mediation": "中介分析",
    "Mendelian randomization": "孟德尔随机化",
    "Meta-analysis & multi-trait": "Meta 分析与多性状",
    "Metabolomics": "代谢组学",
    "Models": "模型",
    "Network": "网络",
    "Phenotype": "表型",
    "Polygenic risk scores": "多基因风险评分",
    "Power analysis": "统计功效",
    "Protein": "蛋白",
    "Proteomics": "蛋白质组学",
    "QC": "质量控制",
    "Rare disease": "罕见病",
    "Simulation": "模拟",
    "Spatial": "空间组学",
    "Structural variant": "结构变异",
    "Tissue and single cell": "组织与单细胞",
    "Trajectory": "轨迹分析",
    "Transcriptomics": "转录组学",
    "Variant": "变异",
    "Visualization": "可视化",
    "Winner's curse": "赢家诅咒",
    "scRNA": "单细胞 RNA",
    # --- Subtopics -------------------------------------------------------------------
    "Admixture": "混合",
    "Ancient DNA": "古 DNA",
    "Bulk tissue": "组织（bulk）",
    "Chromosome": "染色体",
    "Clinical & pathology": "临床与病理",
    "DNA language models": "DNA 语言模型",
    "Fetal brain": "胎儿脑",
    "Forest plot": "森林图",
    "Genealogy": "谱系",
    "Heatmap": "热图",
    "Long-read": "长读长",
    "Phylogenetic tree": "系统发育树",
    "Privacy-Preserving GWAS Tool": "隐私保护 GWAS",
    "Privacy-preserving GWAS": "隐私保护 GWAS",
    "Project": "项目",
    "Selection": "自然选择",
    "Sequence-to-function": "序列到功能",
    "Single-cell": "单细胞",
    "Time-to-event phenotypes": "生存时间表型",
    "UpSet plots": "UpSet 图",
    "Variant effect": "变异效应",
    "Variants on protein": "蛋白上的变异",
    "Whole Blood": "全血",
    # --- Categories (group headings on listing pages) --------------------------------
    "Association & gene prioritisation": "关联与基因优先级排序",
    "Association testing": "关联检验",
    "Gene prioritisation": "基因优先级排序",
    "Benchmarks: genomic models": "基准：基因组模型",
    "Benchmarks: variant effect": "基准：变异效应",
    "Benchmarks: single-cell & perturbation": "基准：单细胞与扰动",
    "Benchmarks: LLMs & agents": "基准：大语言模型与智能体",
    "Benchmarks: therapeutics": "基准：药物研发",
    "ECG & wearables": "心电图与可穿戴设备",
    "Experiment design & lab automation": "实验设计与实验室自动化",
    "Foundation models": "基础模型",
    "Imaging datasets": "影像数据集",
    "LLMs for interpretation": "大语言模型辅助解读",
    "Literature & knowledge": "文献与知识",
    "Medical imaging": "医学影像",
    "Perturbation & virtual cell": "扰动与虚拟细胞",
    "Physiological-signal phenotypes": "生理信号表型",
    "Polygenic risk": "多基因风险",
    "Regulatory activity & expression": "调控活性与表达",
    "Reviews & critiques": "综述与评估",
    "Single-cell & spatial agents": "单细胞与空间智能体",
    "Splicing": "剪接",
    "Statistical genetics & causal inference": "统计遗传学与因果推断",
    "Tool ecosystems & MCP": "工具生态与 MCP",
    "Benchmark": "基准",
    "Benchmarks": "基准",
    "Bias": "偏倚",
    "Biobanks_Cohorts": "生物样本库与队列",
    "Brain": "脑",
    "Case-case GWAS": "病例-病例 GWAS",
    "Clinical coding": "临床编码",
    "Clinical datasets": "临床数据集",
    "Clinical records": "临床记录",
    "Comparison": "比较",
    "Comprehensive": "综合",
    "Concepts&Principals": "概念与原理",
    "Consortium": "联盟",
    "Consortiums": "联盟",
    "Cross-population": "跨人群",
    "Cross-trait": "跨性状",
    "Data Platform": "数据平台",
    "Data Releases": "数据发布",
    "Data analysis & tool use": "数据分析与工具调用",
    "Database": "数据库",
    "Dataset": "数据集",
    "Diagnosis & variant interpretation": "诊断与变异解读",
    "Diet": "饮食",
    "Direct genetic effects": "直接遗传效应",
    "Disease classification": "疾病分类",
    "Diversity & Engagement": "多样性与参与",
    "Doublets": "双细胞",
    "Drug classification": "药物分类",
    "EHR & disease phenotypes": "电子病历与疾病表型",
    "End-to-end research automation": "端到端科研自动化",
    "Evaluation": "评估",
    "Evolutionary and Generative Protein Models": "进化与生成式蛋白模型",
    "Experiment design": "实验设计",
    "Flagship Publication": "旗舰论文",
    "Functional Annotation": "功能注释",
    "GWAS & Genetics": "GWAS 与遗传学",
    "GWAS Discovery": "GWAS 发现",
    "GWAS of longitudinal traits": "纵向性状 GWAS",
    "GWAS of longitudinal trajectories": "纵向轨迹 GWAS",
    "GWAS using family history": "基于家族史的 GWAS",
    "Gene-based": "基于基因的分析",
    "Gene-based analysis (rare variant)": "基于基因的分析（罕见变异）",
    "Gene-based analysis (sumstats)": "基于基因的分析（汇总统计）",
    "Genetic correlation": "遗传相关",
    "Gene–environment interaction": "基因-环境交互",
    "Genome-wide survival association analysis": "全基因组生存关联分析",
    "Genomics": "基因组学",
    "HLA analyses tutorial": "HLA 分析教程",
    "HLA imputation panel": "HLA 填补参考面板",
    "HLA imputation pipeline": "HLA 填补流程",
    "HLA imputation tool": "HLA 填补工具",
    "Heritability": "遗传力",
    "Hypothesis generation": "假设生成",
    "Imaging-derived phenotypes": "影像衍生表型",
    "Imputation panel": "填补参考面板",
    "Imputation server": "填补服务器",
    "Institution": "机构",
    "Interaction": "交互作用",
    "Launch & Foundation": "启动与奠基",
    "Local heritability/genetic correlation": "局部遗传力 / 遗传相关",
    "MISC": "其他",
    "Major Release": "主要版本",
    "Meta-analysis": "Meta 分析",
    "Method": "方法",
    "Methods": "方法",
    "Methylation": "甲基化",
    "Multi-omics & Imaging": "多组学与影像",
    "Multi-trait": "多性状",
    "Other": "其他",
    "Other tools": "其他工具",
    "PGS-adjusted GWAS": "PGS 校正 GWAS",
    "Pangenome": "泛基因组",
    "Pathology": "病理",
    "Pathway": "通路",
    "Pathway and Gene Ontology Enrichment": "通路与 GO 富集",
    "Phasing & Imputation tool": "定相与填补工具",
    "Phenotype imputation": "表型填补",
    "Phenotypes & Exposures": "表型与暴露",
    "Phenotypes & Health Records": "表型与健康记录",
    "Physical activity & sedentary behaviour": "身体活动与久坐行为",
    "Physical activity & sleep": "身体活动与睡眠",
    "Pipeline": "流程",
    "Platform": "平台",
    "Polygenicity": "多基因性",
    "Population health surveys": "人群健康调查",
    "Post-GWAS": "GWAS 后分析",
    "Prediction": "预测",
    "Program Launch & Enrollment": "项目启动与招募",
    "Rare-variant": "罕见变异",
    "Recruitment & Baseline": "招募与基线",
    "Review": "综述",
    "Reviews": "综述",
    "Reviews&Tutorials": "综述与教程",
    "Scientific Discovery": "科学发现",
    "Sequencing & Beyond": "测序及其后",
    "Single variant association tests": "单变异关联检验",
    "Single-trait": "单性状",
    "Sleep": "睡眠",
    "Standards": "标准",
    "Structural variants imputation panel": "结构变异填补参考面板",
    "Structural variants imputation tool & panel": "结构变异填补工具与面板",
    "Structure Prediction": "结构预测",
    "Study Design": "研究设计",
    "Study Design & Enrollment": "研究设计与招募",
    "Surveys & EHR": "调查与电子病历",
    "Tutorial": "教程",
    "Variant Effect Prediction": "变异效应预测",
    "Variant interpretation & annotation": "变异解读与注释",
    "Wearables": "可穿戴设备",
    # --- Entry card field names / UI -------------------------------------------------
    "NAME": "名称",
    "SHORT NAME": "简称",
    "FULL NAME": "全称",
    "DESCRIPTION": "简介",
    "ABSTRACT": "摘要",
    "KEYWORDS": "关键词",
    "Main citation": "主要文献",
    "MAIN ANCESTRY": "主要祖源",
    "Company": "公司",
    "URL": "链接",
    "TYPE": "类型",
    "CATEGORY": "分类",
    "YEAR": "年份",
    "JOURNAL": "期刊",
    "Show full abstract": "展开摘要",
    "Show full description": "展开简介",
    "Show full keywords": "展开关键词",
    "Show full text": "展开全文",
    "Show less": "收起",
    "Summary Table": "汇总表",
    "this category": "本类",
    # --- Section hub leads -----------------------------------------------------------
    "Regional cohorts and biobanks with ancestry scope, sample context, and pointers to data access.":
        "各地区的队列与生物样本库：祖源范围、样本背景，以及数据获取途径。",
    "Public summary statistics and omics summary-level resources—GWAS, QTL, imaging, proteomics, and more.":
        "公开的汇总统计与组学汇总层面资源：GWAS、QTL、影像、蛋白质组等。",
    "GWAS-centric software and pipelines: association tests, fine mapping, PRS, MR, imputation, and visualization.":
        "以 GWAS 为中心的软件与流程：关联检验、精细定位、PRS、孟德尔随机化、基因型填补与可视化。",
    "Population-genetics methods: ancestry and admixture, genealogies and ARGs, phylogeny, and selection.":
        "群体遗传学方法：祖源与混合、谱系与 ARG、系统发育，以及自然选择。",
    "Curated reading by theme—genome biology, variants, phenotypes, methods, and related topics.":
        "按主题整理的文献：基因组生物学、变异、表型、方法等。",
    "Single-cell genomics tools: QC, annotation, harmonization, trajectories, and gene networks.":
        "单细胞基因组学工具：质控、注释、数据整合、轨迹分析与基因网络。",
    "Major programs and reference resources (e.g. 1000 Genomes, UK Biobank, GTEx) with phased or versioned pages.":
        "大型项目与参考资源（如 1000 Genomes、UK Biobank、GTEx），按阶段或版本分页。",
    "AI in genomics, grouped by what each resource is: **Models** built on genomic, "
    "molecular or clinical data; **AI for GWAS**, studies and methods that use AI in a "
    "genetic study; **Agents**, grouped by what they do; and **Datasets & benchmarks**. "
    "[AI by GWAS step](AI_GWAS_links.md) lists all of them by the step of a genetic "
    "study they serve. For general AI models of life across scales, from molecules to "
    "populations, see [WM4Life](https://wm4life.gwaslab.org/).":
        "基因组学中的 AI，按资源类型分组：基于基因组、分子或临床数据的**模型**；"
        "在遗传研究中使用 AI 的研究与方法（**AI for GWAS**）；按用途分组的**智能体**；"
        "以及**数据集与基准**。[按 GWAS 步骤查看 AI](AI_GWAS_links.md) "
        "把它们按服务于遗传研究的哪一步列出。从分子到群体、各个尺度上的通用生命 AI 模型，"
        "见 [WM4Life](https://wm4life.gwaslab.org/zh/)。",
}



ZH.update({
    # --- TYPE values (counts on section hubs) ----------------------------------------
    "Agent": "智能体",
    "Aptamer/Somascan": "适配体 / SomaScan",
    "Classification": "分类",
    "Concept": "概念",
    "DB": "数据库",
    "Data": "数据",
    "Database & web resource": "数据库与网络资源",
    "Datasets": "数据集",
    "GWAS summary statistics": "GWAS 汇总统计",
    "G×E": "基因-环境交互",
    "MS": "质谱",
    "Microbiome": "微生物组",
    "Model": "模型",
    "Ontology": "本体",
    "PEA/OLINK": "PEA / Olink",
    "Phenotyping": "表型构建",
    "Research": "研究",
    "Research Study": "研究",
    "Score": "评分",
    "Software": "软件",
    "Study": "研究",
    "Tool": "工具",
    "immunoassay": "免疫分析",
    "mass spectrometry": "质谱",
    "CNV": "拷贝数变异",
    # --- Summary table headers / table UI ----------------------------------------------
    "REGION": "地区",
    "PARTICIPANTS": "参与者",
    "SAMPLE SIZE": "样本量",
    "CONTINENT": "大洲",
    "PLATFORM": "平台",
    "SUBTOPIC": "子类",
    "TOPIC": "主题",
    "Cited in CTGCatalog": "被 CTGCatalog 引用",
    "Journal": "期刊",
    "*Click a column header to sort the table.*": "*点击列标题可排序。*",
    "Cited in CTGCatalog — section colors": "被 CTGCatalog 引用（按栏目着色）",
    # --- Entry cards: badges, GWAS links ---------------------------------------------
    "Preprint": "预印本",
    "Used in genetics": "已用于遗传学研究",
    "Potential": "潜在",
    "Where it meets GWAS": "与 GWAS 的衔接",
    "Used with": "配合使用",
    "Added": "收录",
    "Reviewed": "复核",
    "Upstream": "上游",
    "Core": "核心",
    "Downstream": "下游",
    "Throughout": "全流程",
    "phenotyping": "表型构建",
    "analysis": "关联分析",
    "interpretation": "解读",
    "prediction": "预测",
    "validation": "验证",
    "translation": "转化",
    "automation": "自动化",
    "Extract or define phenotypes from images, signals or records.":
        "从影像、生理信号或病历中提取或定义表型。",
    "Run the association test itself: covariate modelling, power, gene-level tests.":
        "关联检验本身：协变量建模、统计功效、基因水平检验。",
    "Explain loci with tissue, cell or clinical features; help prioritise genes.":
        "用组织、细胞或临床特征解释位点，辅助基因优先级排序。",
    "Combine polygenic scores with imaging or clinical data for risk prediction.":
        "将多基因评分与影像或临床数据结合，用于风险预测。",
    "Validate scores or variant effects in clinical cohorts; PheWAS.":
        "在临床队列中验证评分或变异效应；PheWAS。",
    "Move from targets to drugs.": "从靶点走向药物。",
    "Agents that run or assist genetic analysis.": "运行或辅助遗传分析的智能体。",
    "AI by GWAS step": "按 GWAS 步骤查看 AI",
    "*No entries yet.*": "*暂无条目。*",
    # --- Tags --------------------------------------------------------------------------
    "Browse by tag": "按标签浏览",
    "Open a **tag** to see every catalog entry that uses it (all sections). "
    "From a listing page, click a tag on a card to jump here.":
        "打开一个**标签**，可以看到所有栏目中带这个标签的条目。在列表页点击卡片上的标签也会跳到这里。",
    "Catalog entries using this tag (links open the entry card on its page):":
        "带这个标签的条目（链接会打开条目所在页面的卡片）：",
    "Entries": "条目",
    "Tag": "标签",
    # --- Highlights --------------------------------------------------------------------
    "Why genetic support matters": "为什么遗传学证据重要",
    "Cases": "案例",
    "Target": "靶点",
    "Drug": "药物",
    "Indication": "适应症",
    "Status": "状态",
    "Approved": "已获批",
    "Phase 2/3": "2/3 期",
    "Phase 3 ongoing": "3 期进行中",
    "Phase 3 negative": "3 期失败",
    "Genetics": "遗传学",
    "Trial": "临床试验",
    "Approval": "获批",
    "Human genetic evidence": "人类遗传学证据",
    "Related in the catalog": "目录中的相关条目",
    # --- Major databases -----------------------------------------------------------------
    "Major databases": "主要数据库",
    "International": "国际",
    # --- Catalog statistics / What's New ---------------------------------------------------
    "Catalog statistics": "目录统计",
    "The tables below summarize how many items are indexed in each part of the catalog. "
    "Counts change as the catalog is updated.":
        "下表汇总目录各部分收录的条目数。数字会随目录更新而变化。",
    "Biobanks and cohorts": "生物样本库与队列",
    "Location": "地区",
    "Field": "领域",
    "Category": "分类",
    "Count": "数量",
    "What's New": "更新记录",
    "A running log of additions and updates to the catalog.": "目录新增与更新的持续记录。",
    "_No entries yet._": "_暂无记录。_",
    "No recent changes.": "近期没有更新。",
    "No entries in this section.": "本栏目暂无条目。",
    "View full changelog →": "查看完整更新记录 →",
    # --- Homepage (text nodes of the hero and cards) ------------------------------------
    "Complex Trait Genetics Catalog": "复杂性状遗传学资源目录",
    "A curated map of resources for complex trait genetics: from genotypes and phenotypes, "
    "through GWAS and interpretation, to drugs, with the AI that is changing each step.":
        "一张复杂性状遗传学的资源地图：从基因型和表型出发，经过 GWAS 与结果解读，一直到药物，"
        "以及正在改变其中每一步的 AI。",
    "I'm Yunye, and I study complex trait genomics. This is the map I keep for my own work: "
    "core resources in the centre, AI and clinical data around them, sequencing technology and "
    "drugs at either end. It is selective, not exhaustive, and not the":
        "我是 Yunye，研究复杂性状基因组学。这是我为自己的研究整理的地图：核心资源居中，AI 与临床数据"
        "围绕其四周，测序技术和药物分列两端。它有所取舍，并不求全，也不是",
    "Also from GWASLab:": "GWASLab 的其他项目：",
    "Python toolkit ·": "Python 工具包 ·",
    "hands-on ·": "实践教程 ·",
    "GWASLab Blog": "GWASLab 博客",
    "essays ·": "方法笔记与随笔 ·",
    "What gets in": "收录标准",
    "Complex trait genetics": "复杂性状遗传学",
    "Biobanks & cohorts": "生物样本库与队列",
    "Population studies and biobanks by world region.": "按地区整理的人群研究与生物样本库。",
    "Public GWAS and omics sumstats (imaging, proteomics, transcriptomics, etc.).":
        "公开的 GWAS 与组学汇总统计（影像、蛋白质组、转录组等）。",
    "GWAS tools": "GWAS 工具",
    "Association tests, fine mapping, PRS, visualization, MR, and more.":
        "关联检验、精细定位、PRS、可视化、孟德尔随机化等。",
    "scRNA-seq tools: QC, annotation, trajectory, networks, harmonization.":
        "scRNA-seq 工具：质控、注释、轨迹、网络、数据整合。",
    "Key papers and resources by topic (genome, variant, phenotype, and more).":
        "按主题整理的重要文献与资源（基因组、变异、表型等）。",
    "Large programs (e.g. 1000 Genomes, UK Biobank, GTEx): one page per project, one card per phase.":
        "大型项目（如 1000 Genomes、UK Biobank、GTEx）：每个项目一页，每个阶段一张卡片。",
    "Omics archives that host and share genomic data (DDBJ, NBDC, NGDC / CNCB, INSDC partners, and similar).":
        "存放与共享基因组数据的组学数据库（DDBJ、NBDC、NGDC / CNCB、INSDC 成员等）。",
    "AI in genomics": "基因组学中的 AI",
    "DNA language models, sequence-to-function, variant effect, protein, single-cell, and clinical & pathology models.":
        "DNA 语言模型、序列到功能、变异效应、蛋白、单细胞，以及临床与病理模型。",
    "AI for GWAS": "AI for GWAS",
    "Studies and methods that use AI in a genetic study: imaging and EHR phenotypes, association, gene prioritisation.":
        "在遗传研究中使用 AI 的研究与方法：影像与电子病历表型、关联分析、基因优先级排序。",
    "Grouped by what they do: data analysis, diagnosis, hypothesis generation, experiment design, research automation.":
        "按用途分组：数据分析、诊断、假设生成、实验设计、科研自动化。",
    "Clinical datasets, population health surveys, and benchmarks for genomic models and agents.":
        "临床数据集、人群健康调查，以及基因组模型与智能体的基准。",
    "Every AI resource above, listed by the step of a genetic study it serves, marked used in genetics or potential.":
        "以上所有 AI 资源，按其服务于遗传研究的哪一步列出，并标明已用于遗传学研究或尚属潜在。",
    "Upstream: milestones in genotyping and sequencing, and what each let GWAS do.":
        "上游：基因分型与测序的里程碑，以及每一步让 GWAS 能做到什么。",
    "Downstream: targets with human genetic evidence and a drug approved or in phase 3, including trials that failed.":
        "下游：有人类遗传学证据、且药物已获批或进入 3 期的靶点，也包括失败的试验。",
    "Browse": "浏览",
    "Tags": "标签",
    "One page per tag, with entries from every section. Click a tag on any card to open its page.":
        "每个标签一页，汇集所有栏目的条目。点击任意卡片上的标签即可打开。",
    "Publication venues cited by the catalog, with links and metadata.": "目录引用的期刊，附链接与基本信息。",
    "Item counts by biobank region, sumstats field, AI, GWAS tools, and more.":
        "按样本库地区、汇总统计领域、AI、GWAS 工具等统计的条目数。",
    "Trending": "文献趋势",
    "Literature trends from PubMed baseline: GWAS-related terms and journal rankings.":
        "基于 PubMed baseline 的文献趋势：GWAS 相关术语与期刊排名。",
    "About": "关于",
    "What gets in, how entries are maintained, and how to suggest a resource or correction.":
        "收录标准、条目如何维护，以及如何推荐资源或指出错误。",
    # card count units
    "entries": "条",
    "projects": "个项目",
    "resources": "个资源",
    "milestones": "个里程碑",
    "cases": "个案例",
    "tags": "个标签",
    "journals": "种期刊",
    # --- Catalog map (templates/catalog_map.html) ------------------------------------------
    "How the catalog is organised": "目录的组织方式",
    "Main focus: complex trait genetics": "主体：复杂性状遗传学",
    "Clinical & multimodal, where it meets GWAS": "临床与多模态（与 GWAS 的交汇处）",
    "AI in genomics · Models": "基因组学中的 AI · 模型",
    "Models built on genomic and molecular data": "基于基因组与分子数据的模型",
    "Single-cell models": "单细胞模型",
    "models feed the analysis": "模型为分析提供输入",
    "Upstream · genotypes": "上游 · 基因型",
    "Arrays, imputation, exomes, whole genomes, long reads": "芯片、填补、外显子组、全基因组、长读长",
    "Clinical & multimodal": "临床与多模态",
    "Upstream · phenotyping": "上游 · 表型构建",
    "Imaging-derived phenotypes": "影像衍生表型",
    "EHR & disease phenotypes": "电子病历与疾病表型",
    "Clinical & pathology models": "临床与病理模型",
    "Clinical datasets": "临床数据集",
    "Health surveys": "健康调查",
    "genotypes & phenotypes": "基因型与表型",
    "Main focus": "主体",
    "Analysis": "分析",
    "Major projects": "大型项目",
    "Omics archives": "组学数据库",
    "Heritability & r": "遗传力与 r",
    "Fine-mapping": "精细定位",
    "Proteomic GWAS": "蛋白质组 GWAS",
    "Imaging GWAS": "影像 GWAS",
    "Expression & QTL": "表达与 QTL",
    "Gut microbiome GWAS": "肠道微生物组 GWAS",
    "QC & data processing": "质控与数据处理",
    "GWAS plots": "GWAS 作图",
    "Polygenic scores": "多基因评分",
    "Mendelian randomization": "孟德尔随机化",
    "Interpretation": "解读",
    "Gene prioritization": "基因优先级排序",
    "All GWAS tools →": "全部 GWAS 工具 →",
    "results": "结果",
    "Downstream · interpretation, prediction, translation": "下游 · 解读、预测、转化",
    "Tissue & image features": "组织与影像特征",
    "Clinical cohorts for validation": "用于验证的临床队列",
    "Diagnosis agents": "诊断智能体",
    "Experiment design & chemistry": "实验设计与化学",
    "Downstream · translation": "下游 · 转化",
    "PCSK9, APOC3, TYK2, IL-23 and more": "PCSK9、APOC3、TYK2、IL-23 等",
    "AI applied to genetic questions": "用 AI 回答遗传学问题",
    "AI in genomics · In use": "基因组学中的 AI · 应用",
    "AI in genetic studies, agents, and the data to test them": "遗传研究中的 AI、智能体，以及检验它们的数据",
    "AI for GWAS: imaging, phenotyping, methods": "AI for GWAS：影像、表型构建、方法",
    "Browse across sections:": "跨栏目浏览：",
    "Statistics": "统计",
    # --- Biobank world map (templates/biobanks_world_map.html) ----------------------------
    "Click a continent to open its biobank list.": "点击大洲可打开该地区的生物样本库列表。",
    "Continent zones on this map are a": "地图上的大洲分区只是",
    "loose navigational grouping": "粗略的导航分组",
    "(often by study geography), not strict geography.": "（多按研究所在地划分），并非严格的地理划分。",
    "usually uses": "通常采用",
    "1000 Genomes super-population codes": "1000 Genomes 超级人群代码",
    "(AFR, AMR, EAS, EUR, SAS) when they fit; otherwise it uses a short accurate label. See":
        "（AFR、AMR、EAS、EUR、SAS），不适用时用简短而准确的描述。参见汇总表和条目卡片中的",
    ", and": "、",
    "in the summary table and entry cards.": "字段。",
    "Geography:": "地理数据：",
    "(public domain), 110m, merged into continents (no national borders).": "（公有领域），110m，按大洲合并。",
    # --- More card field names --------------------------------------------------------------
    "TITLE": "标题",
    "DOI": "DOI",
    "PREPRINT_DOI": "预印本 DOI",
    "PUBMED_LINK": "PubMed 链接",
    "SERVER": "预印本平台",
    "USE": "用途",
    "ARROW_SUMMARY": "流程概要",
    "AI_GENERATED": "AI 生成",
    "DATA ACCESS": "数据获取",
    "RELATED_BIOBANK": "相关生物样本库",
    "STAGE_PERIOD": "阶段时间",
    "METAGENOME": "宏基因组",
    "TRANSCRIPTOME": "转录组",
    # --- More categories / project stages -------------------------------------------------
    "Biobanks Cohorts": "生物样本库与队列",
    "Consortium & Reference Epigenomes": "联盟与参考表观基因组",
    "ENCODE2: Full Genome (2012–2014)": "ENCODE2：全基因组（2012–2014）",
    "ENCODE3-4 & Portal (2017–2020)": "ENCODE3-4 与门户网站（2017–2020）",
    "FANTOM1-2: cDNA Encyclopedia": "FANTOM1-2：cDNA 百科全书",
    "FANTOM3: Transcriptome Annotation": "FANTOM3：转录组注释",
    "FANTOM5+ & Web Resource": "FANTOM5+ 与网络资源",
    "FANTOM5: Promoter & Enhancer Atlas": "FANTOM5：启动子与增强子图谱",
    "GTEx Core": "GTEx 核心",
    "HapMap (precursor)": "HapMap（前身）",
    "Long read": "长读长",
    "Pilot Phase (2003–2011)": "试点阶段（2003–2011）",
    "Proetin": "蛋白",

})


# Shown in English on purpose (project / resource names, acronyms): not reported as missing.
KEEP_EN: set[str] = {
    "1000 Genomes", "All of Us", "BBJ", "CKB", "ENCODE", "FANTOM", "FinnGen", "gnomAD", "GTEx",
    "GWAS", "HLA", "HLA-GWAS", "MVP", "ROADMAP", "Roadmap Epigenomics", "RWAS", "TWAS", "eQTL",
    "sQTL", "TOPMed", "UK Biobank", "URL", "AI", "PMID", "DOI",
}

_MISSES: set[str] = set()


def tr(text: str) -> str:
    """Chinese for ``text`` when building the zh site and a translation exists; else ``text``."""
    if not IS_ZH or text is None:
        return text
    key = str(text)
    out = ZH.get(key)
    if out is None:
        if key not in KEEP_EN and any(c.isascii() and c.isalpha() for c in key):
            _MISSES.add(key)
        return text
    return out


def pick(en: str, zh: str) -> str:
    """For sentences that carry values: write both at the call site, get the one being built."""
    return zh if IS_ZH else en


def missing_report() -> str:
    """Labels a zh build asked ``tr()`` for and found no translation of (empty when English)."""
    if not IS_ZH or not _MISSES:
        return ""
    lines = sorted(_MISSES, key=str.lower)
    return f"i18n: {len(lines)} label(s) shown in English on the zh site:\n" + "\n".join(
        f"  - {m}" for m in lines
    )


_TEXT_NODE_RE = None


def localize_html(text: str) -> str:
    """Translate the text nodes of an HTML fragment whose whole text is a ``ZH`` key.

    Surrounding whitespace is kept; <script>/<style> bodies are left alone. Unchanged when English.
    """
    if not IS_ZH:
        return text
    import html as _html
    import re

    global _TEXT_NODE_RE
    if _TEXT_NODE_RE is None:
        _TEXT_NODE_RE = re.compile(r"(<(script|style)\b.*?</\2>)|>([^<]+)<", re.S | re.I)

    def repl(m):
        if m.group(1):
            return m.group(1)
        raw = m.group(3)
        key = _html.unescape(raw.strip())
        if not key or key not in ZH:
            return m.group(0)
        lead = raw[: len(raw) - len(raw.lstrip())]
        trail = raw[len(raw.rstrip()):]
        return ">" + lead + _html.escape(ZH[key], quote=False) + trail + "<"

    return _TEXT_NODE_RE.sub(repl, text)


def heading(text: str) -> str:
    """Heading text; a translated heading keeps its English anchor so existing #links still work.

    Uses ``{#id}`` (attr_list, enabled in the zh config only).
    """
    t = tr(text)
    if t == text:
        return text
    from markdown.extensions.toc import slugify

    return f"{t} {{#{slugify(str(text), '-')}}}"


def listing_lead(topic: str, section: str, sub: str = "") -> str:
    """Sentence under a listing page's title (already-translated parts in, Markdown out)."""
    if IS_ZH:
        if sub:
            return f"**{section}** 栏目下 **{topic}** 中 **{sub}** 的资源整理。"
        return f"**{section}** 栏目下 **{topic}** 的资源整理。"
    if sub:
        return f"Curation of **{sub}** within **{topic}** — listings under the **{section}** tab."
    return f"Curation of **{topic}** — listings under the **{section}** tab."

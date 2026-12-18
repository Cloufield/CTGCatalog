# AI 部分候选条目（隔夜搜索，2026-12-18）

状态：**第 7 节精选清单（60 条）和第 2 节结构调整已实施（2026-12-18）**。其余候选仍待定。

## 0. 怎么做的

- 分 5 个方向同时搜索：
  1. DNA、序列到功能、变异效应模型
  2. 蛋白、单细胞、临床模型
  3. AI for GWAS
  4. Agents
  5. 数据集和 benchmark
- 每条候选都用名字和目录现有约 1200 条（所有 section）比对，忽略大小写。
- 每条都用 PubMed、Europe PMC、arXiv、出版社页面或 GitHub 核实过期刊、年份和 DOI/ID。没核实到的标 ⚠️。
- 不同方向搜到的同一条已合并，归到最合适的页面。
- 优先级：
  - **H**：同行评审或广泛使用，有代码，和遗传学直接相关
  - **M**：可靠，但是预印本或离遗传学稍远
  - **L**：可选
- 合计约 **150 条**候选。

如果只想先加一批精选，看第 7 节的 **精选清单（约 50 条）**。

---

## 1. 现有条目需要更新

| 条目 | 问题 | 建议 |
|---|---|---|
| **Biomni** (`agents/biomni.json`) | 现在引用的是 bioRxiv 预印本（PMID 40501924） | 已正式发表：*Science* 2026, 393:eadz4351, doi:10.1126/science.adz4351, PMID 42424436 |
| Virchow | 已有后续版本 | 可在描述里补一句 Virchow2/2G（arXiv:2408.00738），不另建条目 |
| SpliceAI | 现在单独放在 Sequence-to-function | 如果第 3 节的剪接模型都收，建议加 `Splicing` 标签或页内小标题 |
| DeepNull / GWANN / Quickdraws | — | 如果第 4 节新建「Association testing & NN-GWAS」组，可以移进去 |

已核实**不需要**改：
- AlphaGenome（已引 Nature 2026）
- Evo 2（已引 Nature 2026）
- "DNA FM Benchmark" 是 DNA Foundation Benchmark 的短名，不是重复条目

---

## 2. 结构调整建议（候选全收时）

| 页面 | 现在 | 建议 |
|---|---|---|
| Models › Sequence-to-function | 不分组 | 页内加 `Splicing`（SpliceAI + Pangolin、AbSplice、SpliceTransformer、OpenSpliceAI）和 `3D genome`（Orca、Akita） |
| Models › Single-cell | 不分组 | 加 `Perturbation & virtual cell` 和 `Reviews & critiques`（Bunne、Ahlmann-Eltze、Kedzierska） |
| Models › Clinical & pathology | Pathology · Clinical records | 加 `Medical imaging`、`ECG & wearables`、`Multimodal` |
| AI for GWAS | Imaging-derived phenotypes 等 | 加 `Physiological-signal phenotypes`（ECG、PPG、肺功能）、`Polygenic risk`、`LLMs for interpretation`、`Drug-target prioritisation`；可加 `Association testing & NN-GWAS` |
| Agents | 6 组 | 新增 **`Statistical genetics & causal inference`**（MR/GWAS agent，最贴近本目录）、`Tool ecosystems & MCP`；`Data analysis` 拆出 `Single-cell & spatial agents`；`Experiment design` 改名为 `Experiment design & lab automation` |
| Datasets & benchmarks | Benchmarks 一组（6 条） | 拆成 `Genomic models`、`Variant effect`、`Single-cell & perturbation`、`LLMs & agents` 四组；数据集加 `Imaging datasets` |

---

## 3. Models

### 3.1 DNA language models

| Name | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| GPN | Model | 2023 | PNAS 120:e2311219120 | 10.1073/pnas.2311219120 | 最早的单序列 DNA 语言模型，零样本全基因组变异效应预测；GPN-MSA 和 GPN-Star 的前身 | H |
| GROVER | Model | 2024 | Nat Mach Intell 6:911 | 10.1038/s42256-024-00872-0 | BPE 分词的人类基因组 BERT；已作为对比模型出现在 DNA FM Benchmark 里 | M |
| GENA-LM | Model | 2025 | NAR 53:gkae1310 | 10.1093/nar/gkae1310 | 开源长上下文（最长 36 kb）DNA 语言模型家族，有在线服务 | M |
| PhyloGPN | Model | 2025 | RECOMB 2025 | arXiv:2503.03773 | Song lab 的模型，用系统发育损失在 Zoonomia 比对上训练，推断时不需要比对；零样本变异打分强 | M |
| GENERator | Model | 2025 | arXiv | arXiv:2502.07272 | 1.2B 生成式 DNA 解码器，98 kb 上下文 ⚠️ 代码链接未核实 | L |
| Genomic LM review (Benegas et al.) | Review | 2024 | arXiv | arXiv:2407.11435 | 基因组语言模型综述 ⚠️ 未找到期刊版 | L |

### 3.2 Sequence-to-function

| Name | 页内组 | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|---|
| **AlphaGenome 2** | — | Model | 2026 | bioRxiv | 10.64898/2026.11.11.765857 | 能指定细胞类型或状态的 1 Mb 模型；作者报告单细胞 eQTL 的召回率约为 AG1 的两倍（作者自报），只能通过 API 使用 | H |
| Basenji / Basenji2 | — | Model | 2018/2020 | Genome Res; PLoS Comput Biol | 10.1101/gr.227819.117; 10.1371/journal.pcbi.1008050 | Enformer 和 Borzoi 的前身；SAD 分数广泛用于 GWAS 和 eQTL | H |
| scooby | — | Model | 2025 | Nat Methods 22:2275 | 10.1038/s41592-025-02854-5 | 微调 Borzoi，从序列预测单细胞 RNA 和 ATAC；把 eQTL 效应拆到细胞类型 | H |
| BPNet | — | Model | 2021 | Nat Genet 53:354 | 10.1038/s41588-021-00782-6 | 碱基分辨率的转录因子结合模型；ChromBPNet 的基础 | M |
| Puffin | — | Model | 2024 | Science 384:eadj0116 | 10.1126/science.adj0116 | 碱基分辨率转录起始预测，用于启动子变异 | M |
| Enigma | — | Model | 2026 | ICLR 2026 | 10.64898/2025.12.18.694875 | Deep Genomics 的高效 UNet-transformer；已是 S2F benchmark 的对比模型之一 | M |
| SegmentNT | — | Model | 2025 | Nat Methods | 10.1038/s41592-025-02881-2 ⚠️ | NT 加 U-Net，单核苷酸分辨率的基因组元件分割 | M |
| Malinois (CODA) | — | Model | 2024 | Nature 634:1211 | 10.1038/s41586-024-08070-z | 用 MPRA 数据训练的 CRE 活性模型，可给非编码变异的等位效应打分 ⚠️ 代码仓库未核实 | M |
| gReLU | — | Method | 2025 | Nat Methods | 10.1038/s41592-025-02868-z | Genentech 的 DNA 模型框架，含 Borzoi/Enformer 模型库和变异打分 | M |
| Basset | — | Model | 2016 | Genome Res 26:990 | 10.1101/gr.200535.115 | 经典早期染色质可及性 CNN，收它主要为了谱系完整 | L |
| Pangolin | Splicing | Model | 2022 | Genome Biol 23:103 | 10.1186/s13059-022-02664-4 | 组织特异性剪接位点使用和变异效应；常和 SpliceAI 并用 | H |
| SpliceTransformer | Splicing | Model | 2024 | Nat Commun | 10.1038/s41467-024-53088-6 | 组织特异性剪接变化预测，已应用于 ClinVar | M |
| OpenSpliceAI | Splicing | Model | 2025 | eLife | 10.7554/eLife.107454 | SpliceAI 的 PyTorch 重写，可重新训练 | L |
| Orca | 3D genome | Model | 2022 | Nat Genet 54:725 | 10.1038/s41588-022-01065-4 | 从序列预测多尺度 3D 基因组结构，用于结构变异效应 | M |
| Akita | 3D genome | Model | 2020 | Nat Methods 17 | 10.1038/s41592-020-0958-x | 从序列预测 Hi-C 接触图 | L |

### 3.3 Variant effect

| Name | 页内组 | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|---|
| **ESM1b genome-wide VEP (Brandes)** | — | Model | 2023 | Nat Genet 55:1512 | 10.1038/s41588-023-01465-0 | 用 ESM1b 给约 4.5 亿个可能的人类错义变异打分，区分异构体 | H |
| AbSplice | Splicing | Model | 2023 | Nat Genet 55:861 | 10.1038/s41588-023-01373-3 | 预测罕见变异在 49 个 GTEx 组织中造成的异常剪接，提供全基因组预计算分数 | H |
| ESM-1v | — | Model | 2021 | NeurIPS 2021 | bioRxiv 10.1101/2021.07.09.450648 | 零样本突变效应；在 Livesey & Marsh 的 DMS benchmark 里排第一 | M |
| LOL-EVE | — | Model | 2025 | PMLR 311 (MLCB) | bioRxiv 10.1101/2024.11.11.623015 | 启动子 indel 的零样本效应预测（Marks lab） | M |
| MAVERICK | — | Model | 2023 | Nat Commun 14 | 10.1038/s41467-023-39306-7 | 区分显性和隐性遗传方式的致病变异分类 | M |
| MisFit | — | Model | 2025 | Nat Commun 16:4670 | 10.1038/s41467-025-59937-2 | 用群体数据估计错义变异的选择系数，不依赖标签 | M |
| VARITY | — | Model | 2021 | AJHG 108:1891 | 10.1016/j.ajhg.2021.08.012 | 罕见错义预测器（梯度提升树，不是深度学习） | L |
| MetaRNN | — | Model | 2022 | Genome Med 14:115 | 10.1186/s13073-022-01120-z | RNN 元预测器，已收入 dbNSFP | L |
| JARVIS | — | Model | 2021 | Nat Commun 12:1504 | 10.1038/s41467-021-21790-4 | 非编码区优先级排序（只有 hg19） | L |
| CADD-SV | — | Model | 2022 | Genome Res 32:766 | 10.1101/gr.275995.121 | 结构变异有害性打分（随机森林） | L |

### 3.4 Protein

| Name | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| SaProt | Model | 2024 | ICLR 2024 | bioRxiv 10.1101/2023.10.01.560349 | 结构感知的蛋白语言模型（加入 3Di token）；零样本突变效应强 | M |
| ESM C (Cambrian) | Model | 2024 | EvolutionaryScale 发布 | ⚠️ 无论文 DOI | ESM-2 的开放权重后续版本 | M |
| Boltz-1 / Boltz-2 | Model | 2024/25 | bioRxiv | 10.1101/2024.11.19.624167; 10.1101/2025.06.14.659707 | 开源（MIT）的 AlphaFold 3 级别结构预测，Boltz-2 加了亲和力预测 | M |
| Chai-1 | Model | 2024 | bioRxiv | 10.1101/2024.10.10.615955 | 开放的复合物结构模型 | L |
| RFdiffusion | Model | 2023 | Nature | 10.1038/s41586-023-06415-8 | 蛋白设计，和遗传学关系间接 | L |
| ProteinMPNN | Model | 2022 | Science | 10.1126/science.add2187 | 逆折叠设计 | L |

### 3.5 Single-cell

| Name | 页内组 | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|---|
| GEARS | Perturbation | Model | 2023 | Nat Biotechnol | 10.1038/s41587-023-01905-6 | 用知识图谱加深度学习预测未见过的单个或组合扰动 | H |
| How to build the virtual cell with AI (Bunne) | Reviews & critiques | Review | 2024 | Cell | 10.1016/j.cell.2024.11.015 | 「AI 虚拟细胞」的纲领性 perspective | H |
| Ahlmann-Eltze et al. | Reviews & critiques | Benchmark | 2025 | Nat Methods | 10.1038/s41592-025-02772-6 | 深度和基础模型预测扰动效应时不胜过线性基线；可以和已收的 State/Stack 对照看 | H |
| Kedzierska et al. | Reviews & critiques | Benchmark | 2025 | Genome Biol | 10.1186/s13059-025-03574-x | 零样本时 Geneformer/scGPT 的 embedding 常不如 HVG、scVI 或 Harmony | M |
| C2S-Scale (Cell2Sentence) | — | Model | 2025 | bioRxiv | 10.1101/2025.04.14.648850 | 把细胞写成基因名「句子」，用最大 27B 的 Gemma-2 训练 | M |
| Tahoe-x1 | Perturbation | Model | 2025 | bioRxiv | 10.1101/2025.10.23.683759 | 最大 3B 参数，在 2.66 亿个细胞（含 Tahoe-100M）上预训练 | M |
| GenePT | — | Model | 2025 | Nat Biomed Eng | 10.1038/s41551-024-01284-6 | 用 GPT 对 NCBI 基因摘要的 embedding 做基因和细胞表示，是很强的简单基线；可用于基因优先级排序 | M |
| Novae | — | Model | 2025 | Nat Methods | 10.1038/s41592-025-02899-6 | 空间转录组基础模型，零样本划分空间域 | M |
| CellWhisperer | — | Model | 2025 | Nat Biotechnol | 10.1038/s41587-025-02857-9 | 转录组和文本的联合 embedding，带对话界面 | L |

### 3.6 Clinical & pathology

| Name | 页内组 | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|---|
| **RETFound** | Medical imaging | Model | 2023 | Nature | 10.1038/s41586-023-06555-x | 视网膜基础模型（160 万张图）；已被用来从 UKB 眼底图生成 GWAS 表型（见 REECAP） | H |
| **Wrist-accelerometer SSL model (Yuan)** | ECG & wearables | Model | 2024 | npj Digit Med | 10.1038/s41746-024-01062-3 | 在约 70 万人·天的 UKB 腕部加速度数据上自监督预训练，权重开放 | H |
| CineMA | Medical imaging | Model | 2025 | arXiv | arXiv:2506.00679 ⚠️ 期刊版未核实 | 用 7.5 万例 UKB 心脏电影 MRI 训练的 MAE 编码器 | H |
| VisionFM | Medical imaging | Model | 2024 | NEJM AI | 10.1056/AIoa2300221 | 覆盖 8 种模态的眼科基础模型 | M |
| EchoPrime | Medical imaging | Model | 2025/26 | Nature | 10.1038/s41586-025-09850-x | 超声心动图视频和文本模型，训练数据超过 1200 万段视频 | M |
| Merlin | Medical imaging | Model | 2026 | Nature | 10.1038/s41586-026-10181-8 | 腹部 3D CT 和 EHR 的视觉语言模型 | M |
| BrainIAC | Medical imaging | Model | 2026 | Nat Neurosci | 10.1038/s41593-026-02202-6 ⚠️ DOI 来自新闻稿 | 脑结构 MRI 基础模型 | M |
| MedSAM | Medical imaging | Model | 2024 | Nat Commun | 10.1038/s41467-024-44824-z | 通用医学图像分割，可用于生成影像表型 | L |
| PanDerm | Medical imaging | Model | 2025 | Nat Med | 10.1038/s41591-025-03747-y | 皮肤科基础模型 | L |
| ECGFounder | ECG & wearables | Model | 2025 | NEJM AI | 10.1056/AIoa2401033 | 在 1080 万份心电图上训练，支持单导联 | M |
| ECG-FM | ECG & wearables | Model | 2025 | JAMIA Open | 10.1093/jamiaopen/ooaf122 | 开放的 12 导联心电图 transformer | M |
| PaPaGei | ECG & wearables | Model | 2025 | ICLR 2025 | arXiv:2410.20542 | 开放的 PPG 基础模型 | M |
| Apple PPG/ECG FM (Abbaspourazad) | ECG & wearables | Model | 2024 | ICLR 2024 | arXiv:2312.05409 | Apple Watch 可穿戴数据模型，权重不公开 | M |
| HuBERT-ECG | ECG & wearables | Model | 2024 | medRxiv | 10.1101/2024.11.14.24317328 | 自监督心电图模型，910 万份 | L |
| Foresight | Clinical records | Model | 2024 | Lancet Digit Health | 10.1016/S2589-7500(24)00025-6 | GPT 式患者时间线生成模型，和 Delphi-2M 同类 | M |
| ETHOS | Clinical records | Model | 2024 | npj Digit Med | 10.1038/s41746-024-01235-0 | 基于患者时间线 token 的零样本结局预测 | M |
| MOTOR | Clinical records | Model | 2024 | ICLR 2024 | arXiv:2301.03150 | 在 5500 万患者上预训练的生存（time-to-event）基础模型 | M |
| CoMET | Clinical records | Model | 2025 | arXiv | arXiv:2508.12104 | Epic Cosmos 1.18 亿患者的生成式医疗事件模型，不开源 | M |
| MUSK | Pathology | Model | 2025 | Nature | 10.1038/s41586-024-08378-w | 病理视觉语言模型，可预测预后和免疫治疗反应 | M |
| PLIP | Pathology | Model | 2023 | Nat Med | 10.1038/s41591-023-02504-3 | 早期病理图文模型 | L |
| H-optimus-0 | Pathology | Model | 2024 | HF 发布 | ⚠️ 无论文 | 1.1B 参数的组织学 ViT | L |
| Phikon-v2 | Pathology | Model | 2024 | arXiv | arXiv:2409.09173 | 开放的病理编码器，用于生物标志物预测 | L |
| MedGemma | Multimodal | Model | 2025 | arXiv | arXiv:2507.05201 | 开源医学视觉语言模型（4B/27B） | M |
| Med-PaLM M | Multimodal | Model | 2023 | arXiv | arXiv:2307.14334 | 通用生物医学多模态模型，不开源 | L |
| BiomedCLIP | Multimodal | Model | 2023 | arXiv | arXiv:2303.00915 | 在 PMC-15M 图文对上训练的 CLIP | L |

---

## 4. AI for GWAS

`GWAS_LINK` 一列是建议值。

### 4.1 Imaging-derived phenotypes

| Name | TYPE | Year | Venue | DOI / PMID | 一句话 | GWAS_LINK | 优先级 |
|---|---|---|---|---|---|---|---|
| Alipanahi B (ML-based VCDR) | Study | 2021 | AJHG | 10.1016/j.ajhg.2021.05.004 / 34077760 | 用 17.5 万张 UKB 眼底图的深度学习杯盘比做 GWAS，156 个位点（93 个新） | phenotyping | H |
| Zekavat SM | Study | 2022 | Circulation | 10.1161/CIRCULATIONAHA.121.057709 / 34743558 | 视网膜血管分形维数和密度的 PheWAS 与 GWAS | phenotyping | H |
| Kun E (skeletal form) | Study | 2023 | Science | 10.1126/science.adf8009 / 37471560 | 深度学习从 3.1 万例全身 DXA 测量 23 个骨骼比例，145 个位点 | phenotyping | H |
| Bonazzola R | Method | 2024 | Nat Mach Intell | 10.1038/s42256-024-00801-1 / 38523678 | 心脏 MRI 网格自编码器集成提取左心室形状，49 个位点 | phenotyping | H |
| UDIP (Patel K) | Method | 2024 | Commun Biol | 10.1038/s42003-024-06096-7 / 38580839 | 3D 自编码器提取脑 MRI 表型，97 个位点 | phenotyping | H |
| REECAP (Shilova L) | Method | 2025 | medRxiv | 10.1101/2025.11.19.25340555 | 微调 RETFound，把 embedding 当多变量 GWAS 表型，178 个位点；基础模型 embedding 做表型的样板 | phenotyping | M |
| Sethi A (AAC from DXA) | Study | 2022 | Front Cardiovasc Med | 10.3389/fcvm.2022.1003246 / 36277789 | 神经网络给腹主动脉钙化打分后做 GWAS | phenotyping | M |
| Wen J (9-organ biological age) | Study | 2024 | Nat Aging | 10.1038/s43587-024-00662-8 / 38942983 | 9 个器官系统的 ML 生物年龄差及其 GWAS | phenotyping | M |
| Cao H / Wen J (MRI organ clocks) | Study | 2026 | Nat Med | 10.1038/s41591-025-03999-8 / 41102562 | 7 个 MRI 器官年龄差，加 MR 找到 9 个可成药基因 | phenotyping | L |

### 4.2 Physiological-signal phenotypes（新组）

| Name | TYPE | Year | Venue | DOI / PMID | 一句话 | GWAS_LINK | 优先级 |
|---|---|---|---|---|---|---|---|
| **REGLE (Yun T)** | Method | 2024 | Nat Genet | 10.1038/s41588-024-01831-6 / 38977853 | VAE 把肺功能曲线和 PPG 压成 embedding 再做 GWAS，不需要标签就找到新位点、PRS 更好 | phenotyping | H |
| **M-REGLE (Zhou Y)** | Method | 2025 | AJHG | 10.1016/j.ajhg.2025.05.015 | 心电图和 PPG 的多模态版 REGLE，心电图位点多 19% | phenotyping | H |
| Cosentino J (ML-based COPD) | Study | 2023 | Nat Genet | 10.1038/s41588-023-01372-4 / 37069358 | 原始肺功能曲线 CNN 生成 COPD 易感分数，67 个新位点 | phenotyping | H |
| Radhakrishnan A | Method | 2023 | Nat Commun | 10.1038/s41467-023-38125-0 / 37105979 | 心电图和心脏 MRI 的跨模态对比自编码器，embedding 直接做 GWAS | phenotyping | M |
| Sieliwonczyk E | Study | 2025 | Genome Med | 10.1186/s13073-025-01510-z / 41068971 | 100 万份以上心电图的 VAE 潜因子 GWAS，65 个位点 | phenotyping | M |
| Yeung MW | Study | 2025 | iScience | 10.1016/j.isci.2025.113226 / 40822352 | 32 个心电图 VAE 潜因子，170 个位点 | phenotyping | M |
| Wang X (ECG-AI AF) | Study | 2023 | Circ Genom Precis Med | 10.1161/CIRCGEN.122.003808 / 37278238 | 深度学习心电图预测的房颤风险做 GWAS ⚠️ 和现有 Khurshid S 同组，需确认不是同一工作 | phenotyping | M |
| Libiseller-Egger J | Study | 2022 | Sci Rep | 10.1038/s41598-022-27254-z / 36587059 | 心电图深度学习「年龄差」的 GWAS | phenotyping | L |

### 4.3 EHR & disease phenotypes

| Name | TYPE | Year | Venue | DOI / PMID | 一句话 | GWAS_LINK | 优先级 |
|---|---|---|---|---|---|---|---|
| **AutoComplete (An U)** | Method | 2023 | Nat Genet | 10.1038/s41588-023-01558-w / 37985819 | 自编码器插补缺失严重的生物库表型，有效样本量提高约 1.8–2 倍 | phenotyping | H |
| Phenotype integration (Dahl A) | Method | 2023 | Nat Genet | 10.1038/s41588-023-01559-9 / 37985818 | 用浅层表型插补深层 MDD 表型；AutoComplete 的姊妹篇 | phenotyping | H |
| Burstein D | Study | 2023 | Nat Genet | 10.1038/s41588-023-01464-1 / 37550530 | 在 MVP 的 EHR 上用 ML 判定暴食症，做出首批位点 | phenotyping | H |

### 4.4 Association testing & NN-GWAS（可选新组；DeepNull、GWANN、Quickdraws 可并入）

| Name | TYPE | Year | Venue | DOI / PMID | 一句话 | GWAS_LINK | 优先级 |
|---|---|---|---|---|---|---|---|
| GenNet | Method | 2021 | Commun Biol | 10.1038/s42003-021-02622-z / 34535759 | 按生物学先验约束连接的可解释神经网络 | analysis | M |
| DeepCOMBI | Method | 2021 | NAR Genom Bioinform | 10.1093/nargab/lqab065 / 34296082 | 用神经网络和 LRP 先选 SNP 再检验 | analysis | M |
| DeepGWAS | Method | 2022 | bioRxiv | 10.1101/2022.12.20.521277 | 整合 LD 和注释增强 GWAS 信号；只有预印本 | analysis | L |

### 4.5 Polygenic risk（新组）

| Name | TYPE | Year | Venue | DOI / PMID | 一句话 | GWAS_LINK | 优先级 |
|---|---|---|---|---|---|---|---|
| EIR | Method | 2023 | NAR | 10.1093/nar/gkad373 / 37224538 | 整合基因型、临床和组学的深度学习框架；290 种 UKB 疾病中 93% 的预测有提升 | prediction | M |
| G2PT | Method | 2024 | bioRxiv | 10.1101/2024.10.23.619940 | 层级 genotype-to-phenotype transformer，可解释 PRS 并检测上位效应 | prediction | M |
| Elgart M | Study | 2022 | Commun Biol | 10.1038/s42003-022-03812-z / 35995843 | XGBoost 加 PRS，多祖源人群中解释方差提升 22–100% | prediction | M |
| Zhou X (DL PRS for AD) | Study | 2023 | Commun Med | 10.1038/s43856-023-00269-x / 37024668 | 阿尔茨海默病的神经网络 PRS | prediction | L |
| Badré A | Study | 2021 | J Hum Genet | 10.1038/s10038-020-00832-7 / 33009504 | 乳腺癌的深度神经网络 PRS | prediction | L |

### 4.6 Association & gene prioritisation

| Name | TYPE | Year | Venue | DOI / PMID | 一句话 | GWAS_LINK | 优先级 |
|---|---|---|---|---|---|---|---|
| **FLAMES** | Method | 2025 | Nat Genet | 10.1038/s41588-025-02084-7 / 39930082 | XGBoost 的 SNP-to-gene 分数加 PoPS 式网络收敛，挑效应基因 | interpretation | H |
| **CALDERA** | Method | 2026 | PLoS Genet | 10.1371/journal.pgen.1012079 / 41843578 | 简单、经过校准的因果基因模型，达到或超过 FLAMES、L2G 和 cS2G | interpretation | H |
| ENCODE-rE2G | Method | 2023 | bioRxiv | 10.1101/2023.11.09.563812 | 用 CRISPR 数据训练的增强子–基因分类器 ⚠️ 需查有没有期刊版 | interpretation | M |
| Effector Index (Ei) | Method | 2022 | Hum Genet | 10.1007/s00439-022-02434-z / 35147782 | XGBoost 预测 GWAS 位点上的因果基因 | interpretation | M |

### 4.7 LLMs for interpretation（新组）

| Name | TYPE | Year | Venue | DOI / PMID | 一句话 | GWAS_LINK | 优先级 |
|---|---|---|---|---|---|---|---|
| **Shringarpure S** | Benchmark | 2024/26 | medRxiv; PSB 2026 | 10.1101/2024.05.30.24308179 | GPT-4 和 Claude 给 GWAS 位点排因果基因，不输现有方法，但偏向研究充分的位点 | interpretation | H |
| Hu M (LLM gene-set function) | Benchmark | 2025 | Nat Methods | 10.1038/s41592-024-02525-x / 39609565 | 5 个 LLM 给基因集命名功能的评估 | interpretation | M |
| Vectology | Method | 2023 | Bioinformatics | 10.1093/bioinformatics/btad169 / 37010521 | 比较语言模型 embedding 把 UKB 性状映射到 EFO 的效果（MRC IEU） | automation | M |
| V2G agentic pipeline (Baichoo S) | Benchmark | 2026 | arXiv | arXiv:2611.01461 | LLM agent 重排 variant-to-gene，增益主要来自对已知基因的记忆 | interpretation | L |

### 4.8 Drug-target prioritisation（新组）

| Name | TYPE | Year | Venue | DOI / PMID | 一句话 | GWAS_LINK | 优先级 |
|---|---|---|---|---|---|---|---|
| Mantis-ML 2.0 | Method | 2024 | Sci Adv | 10.1126/sciadv.adj1424 / 38718126 | 知识图谱 GNN，给 5220 种疾病的基因–疾病关联打分 | translation | M |
| GPS (Duffy Á) | Method | 2024 | Nat Genet | 10.1038/s41588-023-01609-2 / 38172303 | 遗传优先级评分，预测药物成功率（统计模型，非深度学习） | translation | M |
| L2G vs nearest gene benchmark | Benchmark | 2025 | medRxiv | 10.1101/2025.09.23.25336370 | 在 445 种疾病上，L2G 和共定位预测已批准药物靶点都没赢过最近基因 ⚠️ 作者待补 | translation | M |

---

## 5. Agents

### 5.1 Statistical genetics & causal inference（新组，最贴近本目录）

| Name | TYPE | Year | Venue | DOI / PMID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| **MRAgent** | Agent | 2025 | Brief Bioinform | 10.1093/bib/bbaf140 / 40194554 | 从 PubMed 挖暴露–结局对，用 OpenGWAS 数据自动跑两样本 MR 并写报告 | H |
| **MR-MAS** | Agent | 2026 | Bioinformatics | 10.1093/bioinformatics/btag722 / 42895113 | 端到端多 agent MR：取数据、估计、解释，直到起草稿件 | H |
| Post-GWAS Intelligence (PGI) | Agent | 2026 | bioRxiv | 10.64898/2026.10.23.761278 | 多 agent 的 post-GWAS 解读，在 34 个 GWAS 上复现了 82% 的发现 ⚠️ 无代码 | M |

### 5.2 Data analysis & tool use：通用生物信息

| Name | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| **AutoBA** | Agent | 2024 | Adv Sci | 10.1002/advs.202407094 | 只给数据路径和目标，就能自动规划、写代码、跑多组学分析（含 WGS）并修错 | H |
| **BioMaster** | Agent | 2026 | Patterns | 10.1016/j.patter.2026.101611 | 多 agent 加 RAG，自动化 RNA-seq、ChIP-seq、Hi-C 流程 | H |
| Medea | Agent | 2026 | bioRxiv | 10.64898/2026.01.16.696667 | Zitnik lab 的组学 agent，每一步自检，可以选择不作答 | M |
| ChromSkills | Method | 2026 | Genome Biol | 10.1186/s13059-026-04263-z | 给编码 agent 用的染色质分析专家技能库 | M |
| STELLA | Agent | 2025 | arXiv | arXiv:2507.02004 | 能自我扩展模板和工具库的多 agent 系统 | M |
| K-Dense Analyst | Agent | 2025 | arXiv | arXiv:2508.07043 | 分层多 agent，BixBench 得分 29.2% | L |
| Agentomics | Agent | 2026 | Bioinformatics | 10.1093/bioinformatics/btag250 | 自主 ML 工程 agent | L |

### 5.3 Single-cell & spatial agents（从 Data analysis 拆出）

| Name | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| **CellVoyager** | Agent | 2026 | Nat Methods | 10.1038/s41592-026-03029-6 | 自主重新分析已发表的 scRNA-seq 数据并提出新分析，附 CellBench | H |
| CASSIA | Agent | 2025 | Nat Commun | 10.1038/s41467-025-67084-x | 可解释的多 agent 细胞类型注释 | M |
| CellAgent | Agent | 2026 | ICLR 2026 | arXiv:2407.09811 | 单细胞和空间分析 agent ⚠️ 未找到官方仓库 | M |
| SpatialAgent | Agent | 2025 | bioRxiv | 10.1101/2025.04.03.646459 | Genentech 的空间生物学 agent | M |

### 5.4 Diagnosis & variant interpretation

| Name | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| RareCollab | Agent | 2026 | arXiv | arXiv:2602.04058 | 整合 DNA、RNA、表型等 100 多种信号做孟德尔病诊断 | M |
| PGx agentic recommender (Zack) | Agent | 2026 | npj Digit Med | 10.1038/s41746-026-02590-w | 生成 CPIC 式药物基因组用药建议 | M |
| Agentic PGx skills (Corpas) | Method | 2026 | Cell Genom | 10.1016/j.xgen.2026.101449 | 专家写的技能把 PGx 一致率从 63% 提到 97%（ClawBio） | M |
| ARGUS | Agent | 2026 | NeurIPS 2026 workshop | arXiv:2610.12281 | 只根据给定证据解释非编码 SNV，并报告不确定性 | L |

### 5.5 Hypothesis generation

| Name | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| **POPPER** | Agent | 2025 | ICML 2025 | arXiv:2502.09858 | agent 设计证伪实验，用 e-value 合并证据，控制一类错误 | H |

### 5.6 Experiment design & lab automation（改名）

| Name | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| **BioDiscoveryAgent** | Agent | 2025 | ICLR 2025 | arXiv:2405.17631 | 多轮设计 CRISPR 扰动筛选，命中数比贝叶斯优化基线多 21% | H |
| Coscientist | Agent | 2023 | Nature | 10.1038/s41586-023-06792-0 | GPT-4 在云实验室自主规划并执行化学实验；和 ChemCrow 成对 | M |
| BioPlanner | Method | 2023 | EMNLP 2023 | 10.18653/v1/2023.emnlp-main.162 | LLM 实验方案规划和评估 | M |
| PrimeGen | Agent | 2026 | Nat Biomed Eng | 10.1038/s41551-025-01455-z | 多 agent 设计扩增子测序引物并生成机器人脚本 | M |

### 5.7 Literature & knowledge / End-to-end research automation

| Name | 页内组 | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|---|
| **PaperQA2** | Literature & knowledge | Agent | 2024 | arXiv | arXiv:2409.13740 | 文献检索、总结和矛盾检测，达到或超过专家水平 | H |
| **Kosmos** | End-to-end | Agent | 2025 | arXiv | arXiv:2511.02824 | Robin 的后续，围绕结构化世界模型的 AI scientist（性能数字为公司自报） | H |
| **Paper2Agent** | End-to-end | Agent | 2026 | Nature | 10.1038/s41586-026-11044-y | 把论文代码库变成 MCP agent；演示中发现了新的 ADHD 剪接变异 | H |
| Agent Laboratory | End-to-end | Agent | 2025 | EMNLP 2025 Findings | arXiv:2501.04227 | 从文献到实验到报告的流水线（偏 ML 研究） | L |

### 5.8 Tool ecosystems & MCP（新组；MARRVEL-MCP 可移入）

| Name | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| **ToolUniverse** | Method | 2026 | Nat Methods | 10.1038/s41592-026-03412-3 | 600 多个生物医学工具的统一调用协议，包括 Open Targets 和 GWAS 工具 | H |
| **BioContextAI** | Resource | 2025 | Nat Biotechnol | 10.1038/s41587-025-02900-9 | 生物医学 MCP 服务器注册表加知识库 MCP | H |
| BioChatter | Method | 2025 | Nat Biotechnol | 10.1038/s41587-024-02534-3 | 基于 BioCypher 知识图谱的 LLM 应用框架 | M |
| BioMCP | Tool | 2025 | 软件 | github.com/genomoncology/biomcp | 提供 ClinVar、PubTator 等变异查询的 MCP | M |
| CIViC MCP | Tool | 2026 | Bioinform Adv | 10.1093/bioadv/vbag209 | 肿瘤变异解读的 MCP | M |
| TxAgent | Agent | 2025 | arXiv | arXiv:2503.10970 | 在 ToolUniverse 工具上做治疗推理 | L |
| MCPmed | Review | 2026 | Brief Bioinform | 10.1093/bib/bbag076 | 呼吁生物信息 web 服务提供 MCP 接口 | L |

### 5.9 Reviews

| Name | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| **Agentic genomics (Corpas, Guio, Fatumo)** | Review | 2026 | Cell Genom | 10.1016/j.xgen.2026.101305 | 定义「agentic genomics」，提出分层验证，关注公平 | H |
| Toward autonomous science with agentic AI | Review | 2026 | Cell | 10.1016/j.cell.2026.08.052 | 讨论 Co-Scientist、Robin、Biomni 及其风险 | M |
| FEV framework (Pham & Hy) | Review | 2026 | Brief Bioinform | 10.1093/bib/bbag650 | 系统梳理 346 篇 agentic 生物信息学文献 | M |
| LLM agents in bioinformatics | Review | 2025 | Brief Bioinform | 10.1093/bib/bbaf601 | 综述 | L |
| Agentic bioinformatics | Review | 2025 | Brief Bioinform | 10.1093/bib/bbaf505 | 综述 | L |

---

## 6. Datasets & benchmarks

### 6.1 Benchmarks: genomic models

| Name | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|
| **GUE** | 2024 | ICLR 2024 | arXiv:2306.15006 | 随 DNABERT-2 发布的多物种 DNA 分类 benchmark | H |
| **DNALongBench** | 2025 | Nat Commun 16 | 10.1038/s41467-025-65077-4 | 5 个最长 1 Mb 的长程任务；专家模型胜过 DNA 基础模型 | H |
| **DART-Eval** | 2024 | NeurIPS 2024 D&B | arXiv:2412.05430 | 调控 DNA benchmark；DNA 语言模型不如简单监督基线 | H |
| **GENEB** | 2026 | ICML 2026 | arXiv:2606.04525 | 40 个基因组基础模型 × 100 个任务；总排行榜并不稳定 | H |
| NT benchmark (revised) | 2025 | Nat Methods 22:287 | 10.1038/s41592-024-02523-z | NT 的 18 个下游任务；可单独建条目，也可写进 NT 条目 | H |
| Genomics Long-Range Benchmark | 2024 | ICLR 2024 workshop | HF InstaDeepAI | 长上下文 DNA 任务 | M |
| GenBench | 2024 | arXiv | arXiv:2406.01627 | 10 个模型 × 43 个数据集 | M |
| OmniGenBench | 2024/25 | arXiv | arXiv:2410.01784 | 自动化评测 30 多个基因组基础模型 | M |
| BEACON | 2024 | NeurIPS 2024 D&B | arXiv:2406.10391 | RNA 语言模型 benchmark | M |

### 6.2 Benchmarks: variant effect

| Name | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|
| **TraitGym** | 2025 | bioRxiv | 10.1101/2025.02.11.637758 | 113 个孟德尔性状和 83 个复杂性状的因果非编码变异 benchmark；和 GWAS 最相关 | H |
| **ProteinGym** | 2023 | NeurIPS 2023 D&B | bioRxiv 10.1101/2023.12.07.570727 | 错义 VEP 的标准 benchmark，有在线排行榜 | H |
| **CAGI** | 2024 | Genome Biol 25:53 | 10.1186/s13059-023-03113-6 | 变异解读的盲测社区挑战 | H |
| **Huang et al. personal transcriptome** (+ Sasse) | 2023 | Nat Genet 55:2056 | 10.1038/s41588-023-01574-w | 序列到功能模型常把个体间 eQTL 的效应方向预测错；用这类模型解读 GWAS 的重要提醒 | H |
| Livesey & Marsh | 2023 (+2025) | Mol Syst Biol; Genome Biol | 10.15252/msb.202211474 | 用 DMS 数据独立评测 55 个以上 VEP | M |

### 6.3 Benchmarks: single-cell & perturbation

| Name | TYPE | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| **Virtual Cell Challenge** | Benchmark | 2025 | Cell | PMID 40578317 ⚠️ DOI 未确认 | Arc 的年度扰动预测挑战 | H |
| **PerturBench** | Benchmark | 2025 | NeurIPS 2025 D&B | arXiv:2408.10609 | 扰动预测框架和评价指标 | H |
| **Open Problems** | Benchmark | 2025 | Nat Biotechnol | 10.1038/s41587-025-02694-w | 持续更新的单细胞社区 benchmark | H |
| PertEval-scFM | Benchmark | 2025 | ICML 2025 | bioRxiv 10.1101/2024.10.02.616248 | 单细胞基础模型 embedding 对扰动预测帮助有限 | M |
| Systema | Benchmark | 2025 | Nat Biotechnol | 10.1038/s41587-025-02777-8 | 去掉系统性偏差后，扰动预测比看起来更难 | M |
| scEval | Benchmark | 2023 | bioRxiv | 10.1101/2023.09.08.555192 | 单细胞基础模型 8 个任务的评测 | M |
| **Replogle Perturb-seq** | Dataset | 2022 | Cell 185:2559 | 10.1016/j.cell.2022.05.013 | 全基因组 CRISPRi Perturb-seq，最常用的扰动数据 | H |
| **scPerturb** | Dataset | 2024 | Nat Methods 21:531 | 10.1038/s41592-023-02144-y | 44 个统一格式的扰动数据集 | H |
| **Tahoe-100M** | Dataset | 2025 | bioRxiv | 10.1101/2025.02.20.639398 | 1 亿个细胞 × 1100 多种药物的扰动图谱 | H |
| CZ CELLxGENE Census | Dataset | 2025 | NAR 53:D886 | 10.1093/nar/gkae1142 | 单细胞基础模型的主要预训练语料 ⚠️ 也可以放 Databases | H |

### 6.4 Benchmarks: LLMs & agents（BixBench 移入）

| Name | Year | Venue | DOI / ID | 一句话 | 优先级 |
|---|---|---|---|---|---|
| **LAB-Bench** | 2024 | arXiv | arXiv:2407.10362 | 2400 多道实用生物研究题 | H |
| **GeneTuring** | 2025 | Brief Bioinform | 10.1093/bib/bbaf492 | 16 个基因组学任务，共 1600 题 | H |
| **GenoTEX** | 2024/25 | arXiv; MLCB 2025 | arXiv:2406.15341 | 基因–性状关联分析的 agent benchmark；GenoMAS（arXiv:2507.21035）是配套的 agent | H |
| Benchmarking LLM agents for single-cell omics | 2026 | Genome Biol | 10.1186/s13059-026-03998-z | 50 个真实单细胞任务 | M |
| BioCoder | 2024 | Bioinformatics (ISMB) | 10.1093/bioinformatics/btae230 | 生物信息编程题 | M |
| BioML-bench | 2025 | bioRxiv | 10.1101/2025.09.01.673319 | 端到端生物医学 ML agent 任务 | M |
| BioProBench | 2026 | ICML 2026 | arXiv:2505.07889 | 实验方案理解和推理 | M |
| MultiMedQA | 2023 | Nature 620:172 | 10.1038/s41586-023-06291-2 | 医学问答 benchmark 合集（含 MedQA、PubMedQA） | M |
| Genome-Bench | 2025 | arXiv | arXiv:2505.19501 | CRISPR 基因编辑问答 | L |
| BioASQ | 持续 | CLEF | bioasq.org | 生物医学问答挑战 | L |
| SciAssess | 2025 | NAACL Findings | arXiv:2403.01976 | 科学文献分析 | L |

### 6.5 Datasets

| Name | 页内组 | Year | Venue | DOI | 一句话 | 优先级 |
|---|---|---|---|---|---|---|
| **TCGA Pan-Cancer Atlas** | Clinical datasets | 2018 | Cell 173:291 | 10.1016/j.cell.2018.03.022 | 病理和多组学 AI 的默认训练数据，目录里还没有 | H |
| CPTAC pan-cancer | Clinical datasets | 2023 | Cancer Cell 41:1397 | 10.1016/j.ccell.2023.06.009 | 蛋白基因组、影像和临床数据 | M |
| **MIMIC-CXR** | Imaging datasets（新组） | 2019 | Sci Data 6:317 | 10.1038/s41597-019-0322-0 | 胸片加报告，和已收的 MIMIC-IV 配套 | H |
| CheXpert / CheXpert Plus | Imaging datasets | 2019/24 | AAAI; arXiv | arXiv:1901.07031 | 胸片数据集 | M |
| EchoNet-Dynamic | Imaging datasets | 2020 | Nature 580:252 | 10.1038/s41586-020-2145-8 | 超声心动图视频 | M |
| MedMNIST v2 | Imaging datasets | 2023 | Sci Data | 10.1038/s41597-022-01721-8 | 标准化医学图像分类 | L |

---

## 7. 精选清单（约 50 条，建议先加）

- **Models**：GPN、AlphaGenome 2、Basenji/Basenji2、scooby、Pangolin、AbSplice、ESM1b (Brandes)、GEARS、Bunne virtual cell review、Ahlmann-Eltze、RETFound、Wrist-accelerometer SSL、CineMA
- **AI for GWAS**：REGLE、M-REGLE、Cosentino、Alipanahi、Zekavat、Kun E、Bonazzola、UDIP、AutoComplete、Dahl、Burstein、FLAMES、CALDERA、Shringarpure、EIR
- **Agents**：MRAgent、MR-MAS、AutoBA、BioMaster、CellVoyager、POPPER、BioDiscoveryAgent、PaperQA2、Kosmos、Paper2Agent、ToolUniverse、BioContextAI、Agentic genomics review
- **Datasets & benchmarks**：GUE、DNALongBench、DART-Eval、GENEB、TraitGym、ProteinGym、CAGI、Huang personal transcriptome、Virtual Cell Challenge、PerturBench、Open Problems、Replogle、scPerturb、Tahoe-100M、LAB-Bench、GeneTuring、GenoTEX、TCGA、MIMIC-CXR

另外还有 1 条现有条目需要更新：**Biomni** 改引 Science 2026 正式版。

---

## 8. 没搜透或排除的

**搜索额度用完，没扫完的方向**（值得补一轮）：
- 自动化 GWAS 或 post-GWAS 的 LLM 工具（除 PGI 外）
- ML fine-mapping 先验
- 病理基础模型做 GWAS
- LLM 做 EHR 表型协调
- Google LSM 和 Apple WBM 两个可穿戴大模型

**排除的**（理由简写）：

| 类别 | 排除项 | 理由 |
|---|---|---|
| 目录里已有 | Open Targets L2G、cS2G、PrimateAI-3D、CADD、EVE、REVEL、ProtBERT、ProGen2、SciSciGPT、pgBoost、GenoBoost 等 | 已在其他 section；可以考虑从 AI 页交叉链接 |
| 太新、未经同行评审、没有采用证据 | EVEE、DeepVRegulome、JEPA-DNA、GenomeQA、BioXArena、scAgent、MD2GPS、LA-MARRVEL、AIVA、ATTEST | — |
| 范围外 | PlantCaduceus、AI-Researcher、Zochi、Humanity's Last Exam、PEER、FLIP、CASP | 植物、ML 研究或通用 benchmark |
| 没有可引用的论文 | ClawBio（可通过 Corpas 2026 引用）、Claude for Life Sciences、GPT-Rosalind 等商业产品 | — |
| 只见于幻灯片，无 venue | TraitHunter、GEMCONT | — |

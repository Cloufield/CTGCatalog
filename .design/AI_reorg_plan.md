# AI 部分重组计划

状态：已实施（2026-12-18，分支 `ai-reorg`）。第 10 节的四个问题均按建议执行。

## 1. 为什么要改

现在的三个一级分类用了三种不同的标准：

- **Development** 按数据类型分（DNA、蛋白、单细胞）
- **Application** 按任务分（GWAS、变异解读、agent）
- **Clinical & multimodal** 按数据来源分（病理、EHR、问卷）

结果同一种东西散在多处：

- **Agent** 分在 Application › Agents、Research automation、Clinical EHR（MIRA）、Chemistry（ChemCrow）、Variant interpretation（DeepRare、MARRVEL-MCP）。
- **模型**也一样：popEVE 在 Application；AlphaMissense、ESM-2、AlphaFold 3 在 References；AlphaGenome 是序列到功能模型，却在 DNA language model。
- **数据集、benchmark、综述**夹在模型页里。
- **小类太多**：ECG 1 条、问卷 2 条、化学 2 条。
- **TYPE 混用**：病理基础模型和 scGPT 标 Tools；研究、方法和工具不分。

## 2. 原则

1. **一级按「这是什么」分**：Models / AI for GWAS / Agents / Datasets & benchmarks。
2. **二级按领域或用途分**：
   - Models 按输入的数据类型分成 6 个页面。
   - 其余三个一级各一页，页内用 `CATEGORY` 分小标题。生成器已支持（Tools 在用）。
3. **「在 GWAS 哪一步有用」交给汇总视图**：由 `GWAS_LINK` 生成，不再混进分类。
4. **综述留在相关页面**，在页内归到 Reviews 小标题，不单独建页。

## 3. 新结构

```
AI
├── Models                                   53 + 3（从 References 移入）
│   ├── DNA language models          14      AI_Models_DNA_language_models
│   ├── Sequence-to-function         11      AI_Models_Sequence_to_function
│   ├── Variant effect                3      AI_Models_Variant_effect
│   ├── Protein                       5      AI_Models_Protein
│   ├── Single-cell                  11      AI_Models_Single_cell
│   └── Clinical & pathology         12      AI_Models_Clinical_and_pathology
│         页内：Pathology 10 · Clinical records 2
├── AI for GWAS                      18      AI_GWAS
│     页内：Imaging-derived phenotypes 7 · EHR & disease phenotypes 3 ·
│           Association & gene prioritisation 5 · Evaluation 1 · Reviews 2
├── Agents                           20      AI_Agents
│     页内：Data analysis & tool use 5 · Diagnosis & variant interpretation 3 ·
│           Hypothesis generation 4 · Experiment design 2 ·
│           End-to-end research automation 4 · Reviews 2
├── Datasets & benchmarks            11      AI_Datasets_and_benchmarks
│     页内：Clinical datasets 3 · Population health surveys 2 · Benchmarks 6
└── AI by GWAS step（汇总视图）              AI_GWAS_links（网址不变）
```

合计 105 条：现有 102 条 AI 条目，加上从 References › Function 移入的 AlphaMissense、ESM-2、AlphaFold 3。

## 4. 字段约定

| 字段 | 新约定 |
|---|---|
| `TOPIC` | `Models` / `GWAS` / `Agents` / `Datasets_and_benchmarks` |
| `SUBTOPIC` | 只有 Models 下才有：`DNA_language_models`、`Sequence_to_function`、`Variant_effect`、`Protein`、`Single_cell`、`Clinical_and_pathology`；其余为空 |
| `CATEGORY` | 页内小标题，取值见第 3 节；Models 下只有 Clinical & pathology 页用 |
| `TYPE` | 只用 7 种：`Model`（训练好的模型）、`Method`（可复用的方法或软件）、`Study`（一次应用研究，如某个影像 GWAS）、`Agent`、`Dataset`、`Benchmark`、`Review`（含 Perspective） |
| `GWAS_LINK` | 现有 6 个值，外加新值 `analysis`（关联分析本身）。见第 5 节 |

### JSON 文件位置

文件路径就是条目 ID（`RELATED` 用它），所以文件跟着分类搬，用 `git mv` 保留历史：

```
json/ai/models/<subtopic>/   json/ai/gwas/   json/ai/agents/   json/ai/datasets_benchmarks/
```

- `ferber-mira.json` 改名为 `mira.json`。
- 现有 5 个 `RELATED` 目标（alphagenome、gpn-star、borzoi、nucleotide-transformer、state）随之改写。
- 其他 section 没有条目引用 AI 的 ID。

## 5. 「AI by GWAS step」汇总视图

现在叫「Where AI meets GWAS」，只覆盖临床类和 AI for GWAS 的 41 条，DNA、序列到功能、变异效应、agent 全部缺席。改法：

1. **补全标注**。规则如下：
   - 能对变异或基因打分的模型：`interpretation`。包括序列到功能、变异效应，以及能评估变异的 DNA 语言模型：Evo、Evo 2、GPN-MSA、GPN-Star、hEVO、Genos、NTv3。只产出 embedding 的 DNABERT、HyenaDNA、Caduceus、NT v1/v2、BioReason 不标。
   - 蛋白模型里只给 ESM-2 标 `interpretation`（变异效应常用）；结构预测不标。
   - Agents 按用途标：
     - 分析类：`automation` + `interpretation`
     - 诊断类：`interpretation` + `automation`
     - 假设类和科研自动化：`automation`
     - 实验设计：`translation`
   - 临床模型和数据集保持现有标注。
   - Benchmark 不标。
2. **新增 `analysis` 步骤**，放在流程中间：关联分析本身。用于 DeepNull、Quickdraws、GWANN。现在这三条没有任何标注，汇总视图里看不到。
3. **页面更名**为「AI by GWAS step」，网址 `AI_GWAS_links/` 不变。
4. **「Used in genetics」判定不变**。规则是：条目本身是遗传研究，或被遗传研究条目用 `RELATED` 链接到。只是 `ai/application/gwas/` 这个路径前缀要改成 `ai/gwas/`。

改完后，视图共 78 条（现在 41 条）。

## 6. 逐条映射

- 「From」为空：分类没变，只是换了页面名。
- **粗体**：GWAS_LINK 有变化。
- GWAS_LINK 没写变化的：保持现有值。


#### Models › DNA language models (14) — `AI_Models_DNA_language_models`

| Entry | From | In-page group | TYPE (now → new) | GWAS_LINK (now → new) |
|---|---|---|---|---|
| BioReason | Development › Genomic language model | — | Model | — |
| Caduceus | Development › Genomic language model | — | Model | — |
| DNABERT | Development › Genomic language model | — | Model | — |
| DNABERT-2 | Development › Genomic language model | — | Model | — |
| DNABERT-S | Development › Genomic language model | — | Model | — |
| Evo | Development › Genomic language model | — | Model | — → **interpretation** |
| Evo 2 | Development › Genomic language model | — | Model | — → **interpretation** |
| Genos | Development › Genomic language model | — | Model | — → **interpretation** |
| GPN-MSA | Development › Genomic language model | — | Model | — → **interpretation** |
| GPN-Star | Development › Genomic language model | — | Model | — → **interpretation** |
| hEVO | Development › Genomic language model | — | Model | — → **interpretation** |
| HyenaDNA | Development › Genomic language model | — | Model | — |
| Nucleotide Transformer | Development › Genomic language model | — | Model | — |
| Nucleotide Transformer v3 | Development › Genomic language model | — | Model | — → **interpretation** |

#### Models › Sequence-to-function (11) — `AI_Models_Sequence_to_function`

| Entry | From | In-page group | TYPE (now → new) | GWAS_LINK (now → new) |
|---|---|---|---|---|
| AlphaGenome | Development › Genomic language model | — | Model | — → **interpretation** |
| Borzoi | Development › Sequence to function | — | Model | — → **interpretation** |
| ChromBPNet | Development › Sequence to function | — | Model | — → **interpretation** |
| Decima | Development › Sequence to function | — | Model | — → **interpretation** |
| DeepSEA | Development › Sequence to function | — | Model | — → **interpretation** |
| Enformer | Development › Sequence to function | — | Model | — → **interpretation** |
| ExPecto | Development › Sequence to function | — | Model | — → **interpretation** |
| Flashzoi | Development › Sequence to function | — | Model | — → **interpretation** |
| PromoterAI | Development › Genomic language model | — | Model | — → **interpretation** |
| Sei | Development › Sequence to function | — | Model | — → **interpretation** |
| SpliceAI | Development › Sequence to function | — | Model | — → **interpretation** |

#### Models › Variant effect (3) — `AI_Models_Variant_effect`

| Entry | From | In-page group | TYPE (now → new) | GWAS_LINK (now → new) |
|---|---|---|---|---|
| AI-MARRVEL | Application › Variant interpretation | — | Tools → Model | — → **interpretation** |
| AlphaMissense | References › Function | — | Model | — → **interpretation** |
| popEVE | Application › Variant interpretation | — | Model | — → **interpretation** |

#### Models › Protein (5) — `AI_Models_Protein`

| Entry | From | In-page group | TYPE (now → new) | GWAS_LINK (now → new) |
|---|---|---|---|---|
| AlphaFold 3 | References › Function | — | None → Model | — |
| AlphaFold2 | Development › Protein | — | Tools → Model | — |
| ESM-2 | References › Function | — | Model | — → **interpretation** |
| ESM3 | Development › Protein | — | Model | — |
| ESMFold | Development › Protein | — | Tools → Model | — |

#### Models › Single-cell (11) — `AI_Models_Single_cell`

| Entry | From | In-page group | TYPE (now → new) | GWAS_LINK (now → new) |
|---|---|---|---|---|
| Causal ML for scGenomics | Application › GWAS | — | Perspective → Review | interpretation |
| CellFM | Development › Single cell | — | Model | — |
| Geneformer | Development › Single cell | — | Model | — |
| Nicheformer | Development › Single cell | — | Model | — |
| scFoundation | Development › Single cell | — | Model | — |
| scGPT | Development › Single cell | — | Tools → Model | — |
| scPRINT | Development › Single cell | — | Model | — |
| Stack | Development › Single cell | — | Model | — |
| State | Development › Single cell | — | Model | — |
| TranscriptFormer | Development › Single cell | — | Model | — |
| UCE | Development › Single cell | — | Model | — |

#### Models › Clinical & pathology (12) — `AI_Models_Clinical_and_pathology`

| Entry | From | In-page group | TYPE (now → new) | GWAS_LINK (now → new) |
|---|---|---|---|---|
| CHIEF | Clinical & multimodal › Pathology | Pathology | Tools → Model | phenotyping, interpretation |
| CONCH | Clinical & multimodal › Pathology | Pathology | Tools → Model | phenotyping, interpretation |
| ENLIGHT-DeepPT | Clinical & multimodal › Pathology | Pathology | Tools → Model | interpretation |
| KEEP | Clinical & multimodal › Pathology | Pathology | Tools → Model | phenotyping, interpretation |
| mSTAR | Clinical & multimodal › Pathology | Pathology | Tools → Model | phenotyping, interpretation |
| PathOrchestra | Clinical & multimodal › Pathology | Pathology | Tools → Model | phenotyping, interpretation |
| Prov-GigaPath | Clinical & multimodal › Pathology | Pathology | Tools → Model | phenotyping, interpretation |
| TITAN | Clinical & multimodal › Pathology | Pathology | Tools → Model | phenotyping, interpretation |
| UNI | Clinical & multimodal › Pathology | Pathology | Tools → Model | phenotyping, interpretation |
| Virchow | Clinical & multimodal › Pathology | Pathology | Tools → Model | phenotyping, interpretation |
| Deep EHR | Clinical & multimodal › Clinical EHR | Clinical records | Tools → Model | phenotyping, prediction |
| Delphi-2M | Clinical & multimodal › Clinical EHR | Clinical records | Model | phenotyping, prediction |

#### AI for GWAS (18) — `AI_GWAS`

| Entry | From | In-page group | TYPE (now → new) | GWAS_LINK (now → new) |
|---|---|---|---|---|
| DL Thoracic Aorta GWAS | Application › GWAS | Imaging-derived phenotypes | Tools → Study | phenotyping |
| Haas ME | Application › GWAS | Imaging-derived phenotypes | Method → Study | phenotyping |
| iGWAS | Application › GWAS | Imaging-derived phenotypes | Tools → Method | phenotyping |
| Khurshid S | Application › GWAS | Imaging-derived phenotypes | Method → Study | phenotyping |
| Liu Y | Application › GWAS | Imaging-derived phenotypes | Method → Study | phenotyping |
| Ning C | Application › GWAS | Imaging-derived phenotypes | Method → Study | phenotyping |
| transferGWAS | Application › GWAS | Imaging-derived phenotypes | Method | phenotyping |
| MILTON | Application › GWAS | EHR & disease phenotypes | Tools → Method | phenotyping |
| MixEHR-SAGE | Application › GWAS | EHR & disease phenotypes | Tools → Method | phenotyping |
| SynSurr | Application › GWAS | EHR & disease phenotypes | Tools → Method | phenotyping |
| DeepNull | Application › GWAS | Association & gene prioritisation | Tools → Method | — → **analysis** |
| GWANN | Application › GWAS | Association & gene prioritisation | Tools → Method | — → **analysis** |
| InsightGWAS (Migraine) | Application › GWAS | Association & gene prioritisation | Tools → Method | — → **interpretation** |
| PoPS | Application › GWAS | Association & gene prioritisation | Tools → Method | interpretation |
| Quickdraws | Application › GWAS | Association & gene prioritisation | Tools → Method | — → **analysis** |
| Bass AJ | Application › GWAS | Evaluation | Method → Study | interpretation |
| DL for PRS Survey | Application › GWAS | Reviews | Review | prediction |
| Imaging Genomics Review | Application › GWAS | Reviews | Review | phenotyping |

#### Agents (20) — `AI_Agents`

| Entry | From | In-page group | TYPE (now → new) | GWAS_LINK (now → new) |
|---|---|---|---|---|
| BioMedAgent | Application › Agents | Data analysis & tool use | Tools → Agent | — → **automation, interpretation** |
| Biomni | Application › Agents | Data analysis & tool use | Tools → Agent | — → **automation, interpretation** |
| GeneAgent | Application › Agents | Data analysis & tool use | Tools → Agent | — → **automation, interpretation** |
| GeneGPT | Application › Agents | Data analysis & tool use | Tools → Agent | — → **automation, interpretation** |
| SciToolAgent | Application › Agents | Data analysis & tool use | Tools → Agent | — → **automation, interpretation** |
| DeepRare | Application › Variant interpretation | Diagnosis & variant interpretation | Tools → Agent | — → **interpretation, automation** |
| MARRVEL-MCP | Application › Variant interpretation | Diagnosis & variant interpretation | Tools → Agent | — → **interpretation, automation** |
| MIRA | Clinical & multimodal › Clinical EHR | Diagnosis & variant interpretation | Tools → Agent | phenotyping, automation → **interpretation, automation** |
| Co-Scientist | Application › Agents | Hypothesis generation | Tools → Agent | — → **automation** |
| Robin | Application › Agents | Hypothesis generation | Tools → Agent | — → **automation** |
| SPARK | Clinical & multimodal › Pathology | Hypothesis generation | Tools → Agent | phenotyping, automation → **automation** |
| Virtual Lab | Application › Agents | Hypothesis generation | Tools → Agent | — → **automation** |
| ChemCrow | Clinical & multimodal › Chemistry drug | Experiment design | Tools → Agent | translation |
| CRISPR-GPT | Application › Agents | Experiment design | Tools → Agent | — → **translation** |
| AI Scientist | Clinical & multimodal › Research automation | End-to-end research automation | Tools → Agent | automation |
| AutoResearchClaw | Clinical & multimodal › Research automation | End-to-end research automation | Tools → Agent | automation |
| CodeScientist | Clinical & multimodal › Research automation | End-to-end research automation | Tools → Agent | automation |
| Denario | Clinical & multimodal › Research automation | End-to-end research automation | Tools → Agent | automation |
| AI Agents in Biomedicine (Cell Review) | Application › Agents | Reviews | Review | — |
| AI Agents in Cancer Research | Clinical & multimodal › Research automation | Reviews | Review | automation |

#### Datasets & benchmarks (11) — `AI_Datasets_and_benchmarks`

| Entry | From | In-page group | TYPE (now → new) | GWAS_LINK (now → new) |
|---|---|---|---|---|
| eICU Collaborative Research Database | Clinical & multimodal › Clinical EHR | Clinical datasets | Dataset | phenotyping, validation |
| MIMIC-IV | Clinical & multimodal › Clinical EHR | Clinical datasets | Dataset | phenotyping, validation, prediction |
| PTB-XL | Clinical & multimodal › Physiological signals | Clinical datasets | Dataset | phenotyping |
| BRFSS | Clinical & multimodal › Health survey | Population health surveys | Dataset | validation |
| NHANES | Clinical & multimodal › Health survey | Population health surveys | Dataset | validation |
| BEND | Development › Benchmark | Benchmarks | Dataset → Benchmark | — |
| BixBench | Application › Agents | Benchmarks | Review → Benchmark | — |
| DNA Foundation Benchmark | Development › Benchmark | Benchmarks | Review → Benchmark | — |
| Genomic Benchmarks | Development › Benchmark | Benchmarks | Dataset → Benchmark | — |
| Sequence-to-function Benchmark | Development › Benchmark | Benchmarks | Review → Benchmark | — |
| TDC | Clinical & multimodal › Chemistry drug | Benchmarks | Review → Benchmark | translation |

## 7. 要改的代码和页面

| 文件 | 改什么 |
|---|---|
| `json/ai/**`、`json/references/function/{alphamissense,esm-2,alphafold-3}.json` | 按第 6 节搬文件，改 `TOPIC/SUBTOPIC/CATEGORY/TYPE/GWAS_LINK`，改写 `RELATED`；References 那 3 条改 `SECTION` 为 AI |
| `src/process_mkdocs.py` | `_NAV_ORDER["AI"]` 换成新顺序；AI hub 的导语 `_SECTION_HUB_LEADS["AI"]` 重写；导航里汇总视图改名 |
| `src/labels.py` | 新显示名：`Datasets_and_benchmarks`→Datasets & benchmarks，`GWAS`→AI for GWAS，`Clinical_and_pathology`→Clinical & pathology，`Sequence_to_function`→Sequence-to-function，`Single_cell`→Single-cell；删掉 `Clinical_multimodal`、`Clinical_EHR`、`Chemistry_drug` |
| `src/entry_links.py` | `GWAS_LINK` 词表加 `analysis`（Core · association testing）；`is_genetic_entry` 前缀改 `ai/gwas/`；页面标题改「AI by GWAS step」 |
| `src/direction_cards.py` | 7 张卡片换键：<br>• DNA 语言模型、序列到功能 → Models 下对应页<br>• Pathology → Clinical & pathology<br>• Application GWAS → GWAS<br>• Agents 与 Research automation 两张合成一张 Agents<br>• 总卡片文字改成四部分 |
| `src/templates/catalog_map.html` | 主页结构图：<br>• 上方 AI 带：6 个 Models 链接<br>• 左侧上游框：Clinical & pathology、Datasets<br>• 右侧下游框：Variant effect、Agents<br>• 下方 AI 带：AI for GWAS、Agents、AI by GWAS step |
| `src/process_homepage.py` | AI 卡片组改为 Models / AI for GWAS / Agents / Datasets & benchmarks / AI by GWAS step；`_CARD_COUNT_KEY` 跟着改；About 页里 Clinical & multimodal 那段改写 |
| `src/process_highlights.py` | 指向 `AI_Clinical_multimodal_Chemistry_drug` 的链接改到 `AI_Agents`（ChemCrow）|
| `.design/SCHEMA.md` | `RELATED` 说明里的路径前缀；TYPE 和 GWAS_LINK 词表 |
| `src/changelog.yaml` | 一条说明重组 |

## 8. 旧网址重定向

旧的 14 个页面会消失。构建时为每个旧地址生成一个只含跳转的页面（`<meta http-equiv="refresh">` 加一个链接），不进导航：

| 旧页面 | 跳到 |
|---|---|
| `AI_Development_Genomic_language_model` | `AI_Models_DNA_language_models` |
| `AI_Development_Sequence_to_function` | `AI_Models_Sequence_to_function` |
| `AI_Development_Protein` | `AI_Models_Protein` |
| `AI_Development_Single_cell` | `AI_Models_Single_cell` |
| `AI_Development_Benchmark` | `AI_Datasets_and_benchmarks` |
| `AI_Application_GWAS` | `AI_GWAS` |
| `AI_Application_Variant_interpretation` | `AI_Models_Variant_effect` |
| `AI_Application_Agents` | `AI_Agents` |
| `AI_Clinical_multimodal_Pathology` | `AI_Models_Clinical_and_pathology` |
| `AI_Clinical_multimodal_Clinical_EHR` | `AI_Models_Clinical_and_pathology` |
| `AI_Clinical_multimodal_Physiological_signals` | `AI_Datasets_and_benchmarks` |
| `AI_Clinical_multimodal_Health_survey` | `AI_Datasets_and_benchmarks` |
| `AI_Clinical_multimodal_Chemistry_drug` | `AI_Agents` |
| `AI_Clinical_multimodal_Research_automation` | `AI_Agents` |

页面内的锚点（`#entry-name`）沿用条目名，跳转后用户能在新页找到原条目。

## 9. 执行步骤

1. 先单独提交「主页显示数量」那次改动。重组另开分支 `ai-reorg`。
2. 用脚本按第 6 节的映射搬文件、改字段、改写 `RELATED`。脚本检查：
   - 条目数前后都是 105
   - 每个文件都映射到了
   - 没有悬空的 `RELATED`
3. 改第 7 节列的代码，加第 8 节的重定向。
4. 构建，看三项：schema 校验、`Link check: OK`、`Related links resolved` 不少于原来。
5. 本地预览，检查：
   - 导航是否为新结构
   - 各页小标题和数量
   - 汇总视图为 78 条
   - 主页结构图和卡片的链接和数量
   - 随便抽 3 个旧网址看能否跳转
6. 写 changelog，提交。由你决定何时合并、推送、部署。

## 10. 需要你确认

1. **AlphaMissense、ESM-2、AlphaFold 3 是否从 References 移入 AI › Models。** 我的建议：移。它们目前在 References 只挂了一个 AI 标签，放在 Models 才和 popEVE、ESM3 同处。
2. **NHANES、BRFSS 放在 Datasets & benchmarks，还是移出 AI，放到 Biobanks 或 Major databases。** 我的建议：先放 Datasets & benchmarks。
3. **是否新增 `analysis` 这个 GWAS 步骤**。不加的话，DeepNull、Quickdraws、GWANN 不会出现在汇总视图。
4. **边界条目**：
   - Robin 归 Hypothesis generation（它也做数据分析）
   - SPARK（病理多 agent）归 Hypothesis generation
   - Causal ML for scGenomics（perspective）从 AI for GWAS 移到 Single-cell

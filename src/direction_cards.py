"""
Direction cards showing research trends within each CTGCatalog section/topic.
Cards appear on hub pages and category listing pages.

Data structure:
  _SECTION_DIRECTION: section_name -> markdown card content (tab-level)
  _TOPIC_DIRECTION: (section, topic) -> markdown card content (category-level)
  _SUBTOPIC_DIRECTION: (section, topic, subtopic) -> markdown card content (subcategory-level)
"""

import i18n_zh_pages as zh_pages
from i18n import IS_ZH

# ── Tab-level direction cards ──────────────────────────────────────────────

_SECTION_DIRECTION: dict[str, str] = {
    "AI": """\
**AI in Genomics & Biomedical Research**

The AI tab tracks the intersection of artificial intelligence with human genomics, grouped by what each resource is: **Models** (DNA language models, sequence-to-function, variant effect, protein, single-cell, clinical & pathology), **AI for GWAS** (studies and methods that use AI in a genetic study), **Agents** (grouped by what they do) and **Datasets & benchmarks**. Key trajectories:

- **Genomic foundation models** (DNA/RNA): From BPE-based tokenisers (DNABERT, Ji *et al.* PMID 33538820, *Bioinformatics* 2021) to reverse-complement equivariant architectures (HyenaDNA, Nguyen *et al.* *NeurIPS* 2023; Caduceus, Schiff *et al.* *ICML* 2024) to whole-genome autoregressive models (Evo 2, Brixi *et al.* PMID 41781614, *Nature* 2026; Genos, Lin *et al.* PMID 41122975, *GigaScience* 2025) and phylogeny-aware models aimed at variant effects (GPN-Star, Ye *et al.* PMID 42717086, *Nature* 2026). Scaling trend: kilo-base → mega-base context windows, single-species → cross-species generalization.

- **Pathology foundation models**: 2024 explosion — self-supervised whole-slide image models (UNI, Chen *et al.* *Nat Med* 2024; Virchow, Vorontsov *et al.* *Nat Med* 2024; Prov-GigaPath, Xu *et al.* PMID 38778098, *Nature* 2024) → vision-language alignment for multimodal interpretation (CONCH, Lu *et al.* *Nat Med* 2024; TITAN, Ding *et al.* *Nat Med* 2025) → knowledge-enhanced architectures (KEEP, Zhou *et al.* PMID 41720085, *Cancer Cell* 2026).

- **AI for GWAS**: Image-based phenotyping via CNN/U-Net (Haas *et al.* PMID 34957434, *Cell Genom* 2021; Khurshid *et al.* PMID 36944631, *Nat Commun* 2023) → self-supervised contrastive learning from raw images (iGWAS, Xie *et al.* PMID 38728357, *PLoS Genet* 2024) → Transformer-based association methods (InsightGWAS, Meng *et al.* PMID 41372126, *Nat Commun* 2025) → AI-enhanced post-GWAS interpretation (PoPS, Weeks *et al.* PMID 37443254, *Nat Genet* 2023).

- **Autonomous AI agents**: From assistive diagnostic tools (AI-MARRVEL, Mao *et al.* PMID 38962029, *NEJM AI* 2024) to fully autonomous scientific discovery — hypothesis generation, experimental design, and execution (AI Scientist, Lu *et al.* PMID 41882133, *Nature* 2026; Robin, Ghareeb *et al.* PMID 42156546, *Nature* 2026; Co-Scientist, Gottweis *et al.* *Nature* 2026).

- **Regulatory genomics models**: From short-range sequence-to-function prediction (DeepSEA, Zhou & Troyanskaya PMID 26301843, *Nat Methods* 2015) to cell-type-specific, long-range expression models integrating epigenomic context (Enformer, Avsec *et al.* PMID 34608324, *Nat Methods* 2021; Borzoi, Linder *et al.* PMID 39779956, *Nat Genet* 2025; AlphaGenome, Avsec *et al.* PMID 41606153, *Nature* 2026). A 2026 preprint finds these annotations do not yet add common-variant discoveries beyond baselineLD (Bass *et al.*, bioRxiv 2026).
""",
}

# ── Topic-level direction cards (within a section) ─────────────────────────

_TOPIC_DIRECTION: dict[tuple[str, str], str] = {
    ("AI", "GWAS"): """\
**AI-enhanced GWAS**

This page covers studies and methods that use machine learning inside a genetic study. Grouped by where the AI sits:

- **Imaging-derived phenotypes**: supervised CNNs quantify traits from medical images (Haas PMID 34957434, *Cell Genomics* 2021; ML-based cup-to-disc ratio, Alipanahi *et al.* PMID 34077760, *AJHG* 2021; skeletal proportions from DXA, Kun *et al.* PMID 37471560, *Science* 2023), and unsupervised embeddings are used as phenotypes directly (iGWAS, Xie *et al.* PMID 38728357, *PLoS Genet* 2024; UDIP, Patel *et al.* PMID 38580839, *Commun Biol* 2024; LV shape, Bonazzola *et al.* PMID 38523678, *Nat Mach Intell* 2024).
- **Physiological-signal phenotypes**: spirograms, PPG and ECG compressed into learned representations for GWAS and polygenic scores (ML-based COPD, Cosentino *et al.* PMID 37069358, *Nat Genet* 2023; REGLE, Yun *et al.* PMID 38977853, *Nat Genet* 2024; M-REGLE, Zhou *et al.* PMID 40543505, *AJHG* 2025).
- **EHR & disease phenotypes**: ML-derived or imputed case definitions (AutoComplete, An *et al.* PMID 37985819, *Nat Genet* 2023; model-derived binge-eating disorder, Burstein *et al.* PMID 37550530, *Nat Genet* 2023; MILTON, Garg *et al.* PMID 39261665, *Nat Genet* 2024).
- **Association testing**: neural-network covariate models and association tests (DeepNull, GWANN, Quickdraws; InsightGWAS, Meng *et al.* PMID 41372126, *Nat Commun* 2025).
- **Gene prioritisation**: learned locus-to-gene models (PoPS, Weeks *et al.* PMID 37443254, *Nat Genet* 2023; FLAMES, Schipper *et al.* PMID 39930082, *Nat Genet* 2025; CALDERA, PMID 41843578, *PLoS Genet* 2026).
- **Polygenic risk** (EIR, Sigurdsson *et al.* PMID 37224538, *NAR* 2023) and **LLMs for interpretation** (LLMs rank causal genes at GWAS loci, Shringarpure *et al.* PMID 41758162, *PSB* 2026).
- **Evaluation**: genomic foundation model scores used as functional annotations do not yet add common-variant discoveries beyond baselineLD across 27 UK Biobank traits (Bass *et al.*, bioRxiv 2026).
""",
    ("AI", "Agents"): """\
**Biomedical AI Agents**

LLM-powered agents, grouped on this page by what they do:

- **Statistical genetics & causal inference**: agents that run analyses on GWAS summary statistics, such as Mendelian randomization (MRAgent, PMID 40194554, *Brief Bioinform* 2025; MR-MAS, PMID 42895113, *Bioinformatics* 2026).
- **Data analysis & tool use**: agents that call bioinformatics tools, databases and APIs (GeneGPT, Jin *et al.* PMID 38341654, *Bioinformatics* 2024; AutoBA, Zhou *et al.* PMID 39361263, *Adv Sci* 2024; GeneAgent, Wang *et al.* PMID 40721871, *Nat Methods* 2025; Biomni, Huang *et al.* PMID 42424436, *Science* 2026; BioMedAgent, Bu *et al.* PMID 41912700, *Nat Biomed Eng* 2026).
- **Single-cell & spatial agents**: autonomous reanalysis of single-cell data (CellVoyager, PMID 41845065, *Nat Methods* 2026).
- **Diagnosis & variant interpretation**: rare disease diagnosis and Mendelian variant interpretation (DeepRare, Zhao *et al.* PMID 41708847, *Nature* 2026; MARRVEL-MCP, Everton *et al.* PMID 42167217, *Am J Hum Genet* 2026) and clinical decisions in an EHR sandbox (MIRA, Ferber *et al.* PMID 42310457, *Nature* 2026).
- **Hypothesis generation**: multi-agent reasoning that proposes and tests ideas (Co-Scientist, Gottweis *et al.* *Nature* 2026; Robin, Ghareeb *et al.* PMID 42156546, *Nature* 2026; Virtual Lab, Swanson *et al.* PMID 40730228, *Nature* 2025; POPPER, *ICML* 2025).
- **Literature & knowledge**: literature agents (PaperQA2, FutureHouse 2024).
- **Experiment design & lab automation**: gene editing, perturbation screens and chemistry (CRISPR-GPT, Qu *et al.* PMID 40738974, *Nat Biomed Eng* 2026; BioDiscoveryAgent, *ICLR* 2025; ChemCrow, Bran *et al.* PMID 38799228, *Nat Mach Intell* 2024).
- **End-to-end research automation**: from idea to manuscript (AI Scientist, Lu *et al.* PMID 41882133, *Nature* 2026; Paper2Agent, PMID 42749808, *Nature* 2026; Kosmos; CodeScientist, Denario, AutoResearchClaw).
- **Tool ecosystems & MCP**: shared tool layers that agents call (ToolUniverse, PMID 43149759, *Nat Methods* 2026; BioContextAI, PMID 41199021, *Nat Biotechnol* 2025).

Trend: from single-purpose chatbots → tool-using multi-agent systems → autonomous research. Agent benchmarks such as BixBench, LAB-Bench and GenoTEX are under Datasets & benchmarks.
""",
    ("Tools", "GxE_interactions"): """\
**Gene–Environment Interaction Methods**

Methods for detecting and characterizing gene–environment interactions (G×E) in genome-wide studies:

- **Early foundations** (2010–2019): Environment-wide interaction scans (G×Escan, Gauderman *et al.* PMID 23873611, *Genet Epidemiol* 2013; StructLMM, Moore *et al.* PMID 30478441, *Nat Genet* 2019) and G×E scans in admixed populations (Chen *et al.* PMID 30793815, *Genet Epidemiol* 2019).

- **Whole-genome regression** (2020–2024): LEMMA (Kerin *et al.* PMID 32888427, *Am J Hum Genet* 2020) and GPLEMMA (Kerin *et al.* PMID 33367483, *Bioinformatics* 2021) for genome-wide G×E with multiple environmental variables. IMRP-GxE (Zhu *et al.* PMID 38649715, *Nat Commun* 2024) integrates Mendelian randomization principles.

- **Scalable biobank methods** (2025–2026): SPAGxECCT (Ma *et al.* PMID 40157913, *Nat Commun* 2025) for diverse trait types with saddlepoint calibration. SAGELD (Xu *et al.* PMID 42304093, *Nat Comput Sci* 2026) extends to longitudinal data, using matrix projection and SPA GRM to achieve 10–10,000× speedups while discovering 74 genetic×age and 5 genetic×adiposity loci in UK Biobank.

- **Reviews**: Comprehensive overviews of G×E in human health (Herrera-Luis *et al.* PMID 38806721, *Nat Rev Genet* 2024; Thomas *et al.* PMID 20212493, *Nat Rev Genet* 2010).

Trend: from single-environment cross-sectional scans → multi-environment, multi-ancestry, and longitudinal frameworks integrated with biobank-scale analysis.
""",
}

# ── Subtopic-level direction cards ─────────────────────────────────────────

_SUBTOPIC_DIRECTION: dict[tuple[str, str, str], str] = {
    ("AI", "Models", "Clinical_and_pathology"): """\
**Clinical & Pathology Models**

Pathology foundation models make up most of this page, alongside medical imaging models that can turn UK Biobank images into phenotypes (RETFound, Zhou *et al.* PMID 37704728, *Nature* 2023; CineMA, arXiv 2025), wearable models (self-supervised wrist accelerometry, Yuan *et al.* PMID 38609437, *npj Digit Med* 2024) and models of clinical records (Delphi-2M, Shmatko *et al.* PMID 40963019, *Nature* 2025). Pathology models have grown rapidly since 2024. Models for computational pathology that learn from millions of whole-slide images:

- **Self-supervised pretraining** on slide patches without manual labels (UNI, Chen *et al.* *Nat Med* 2024; Virchow, Vorontsov *et al.* *Nat Med* 2024; Prov-GigaPath, Xu *et al.* PMID 38778098, *Nature* 2024).
- **Vision-language alignment** connecting histology images with text descriptions for zero-shot tasks (CONCH, Lu *et al.* *Nat Med* 2024; TITAN, Ding *et al.* *Nat Med* 2025; mSTAR, Xu *et al.* PMID 41387679, *Nat Commun* 2025).
- **Knowledge-enhanced architectures** incorporating biomedical ontologies and multimodal clinical data (KEEP, Zhou *et al.* PMID 41720085, *Cancer Cell* 2026; PathOrchestra, Yan *et al.* PMID 41258399, *npj Digit Med* 2025).

Trend: from single-modal patch-level models → multimodal whole-slide understanding with clinical context.
""",
    ("AI", "Models", "DNA_language_models"): """\
**DNA/RNA Foundation Models**

Genomic language models that learn representations of DNA sequence for variant effect prediction and genome annotation:

- **1st generation** (2021-2023): BPE tokenization + BERT-style pretraining on reference genomes (DNABERT, Ji *et al.* PMID 33538820, *Bioinformatics* 2021; DNABERT-2, Zhou *et al.* *ICLR* 2024).
- **2nd generation** (2023-2024): Biologically motivated architectures — reverse-complement equivariance and long-range operators (HyenaDNA, Nguyen *et al.* *NeurIPS* 2023; Caduceus, Schiff *et al.* *ICML* 2024).
- **3rd generation** (2025-2026): Species-aware embeddings with Manifold Instance Mixup (DNABERT-S, Zhou *et al.* PMID 40662791, *Bioinformatics* 2025), whole-genome autoregressive training (Evo 2, Brixi *et al.* PMID 41781614, *Nature* 2026; Genos, Lin *et al.* PMID 41122975, *GigaScience* 2025), and multimodal reasoning (BioReason, Fallahpour *et al.* *NeurIPS* 2025).

Scaling trajectory: context from 512bp → 1M+ bp, training from single genomes → whole-genome alignments → cross-species.
""",
    ("AI", "Models", "Sequence_to_function"): """\
**Gene Regulation Prediction Models**

Deep learning models predicting molecular phenotypes from DNA sequence:

- **Early work** (2015-2018): Chromatin effect prediction from short DNA windows (DeepSEA, Zhou & Troyanskaya PMID 26301843, *Nat Methods* 2015) and tissue-specific expression prediction (ExPecto, Zhou *et al.* PMID 30013180, *Nat Genet* 2018).
- **Long-range integration** (2021-2022): Models incorporating up to 200kb context via transformer/enhancer architectures (Enformer, Avsec *et al.* PMID 34608324, *Nat Methods* 2021; Sei, Chen *et al.* PMID 35817977, *Nat Genet* 2022).
- **Cell-type resolution** (2025): Tissue- and cell-type-specific expression prediction with improved positional encoding (Borzoi, Linder *et al.* PMID 39779956, *Nat Genet* 2025; Flashzoi, Hingerl *et al.* PMID 40905959, *Bioinformatics* 2025). Megabase-context multi-output models (AlphaGenome, Avsec *et al.* PMID 41606153, *Nature* 2026) and single-cell expression from sequence (Decima, Lal *et al.* PMID 42185539, *Nat Methods* 2026).

Trend: 1kb → 200kb context, tissue-average → cell-type-specific, static → condition-aware.
""",
}


def get_section_direction(section: str) -> str | None:
    """Return the tab-level direction card for a section, or None."""
    if IS_ZH and section in zh_pages.SECTION_DIRECTION:
        return zh_pages.SECTION_DIRECTION[section]
    return _SECTION_DIRECTION.get(section)


def get_topic_direction(section: str, topic: str) -> str | None:
    """Return the topic-level direction card, or None."""
    if IS_ZH and (section, topic) in zh_pages.TOPIC_DIRECTION:
        return zh_pages.TOPIC_DIRECTION[(section, topic)]
    return _TOPIC_DIRECTION.get((section, topic))


def get_subtopic_direction(section: str, topic: str, subtopic: str) -> str | None:
    """Return the subtopic-level direction card, or None."""
    if IS_ZH and (section, topic, subtopic) in zh_pages.SUBTOPIC_DIRECTION:
        return zh_pages.SUBTOPIC_DIRECTION[(section, topic, subtopic)]
    return _SUBTOPIC_DIRECTION.get((section, topic, subtopic))


def render_direction_card(content: str) -> str:
    """Wrap direction content in a card div with proper class."""
    return (
        '<div class="catalog-direction-card" markdown="block">\n\n'
        + content.strip()
        + "\n\n</div>\n\n"
    )

"""
Direction cards showing research trends within each CTGCatalog section/topic.
Cards appear on hub pages and category listing pages.

Data structure:
  _SECTION_DIRECTION: section_name -> markdown card content (tab-level)
  _TOPIC_DIRECTION: (section, topic) -> markdown card content (category-level)
  _SUBTOPIC_DIRECTION: (section, topic, subtopic) -> markdown card content (subcategory-level)
"""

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

This page covers methods that use machine learning to boost genome-wide association studies. Main trajectories:

- **Imaging GWAS**: Early work applied supervised CNNs (U-Net, ResNet) to medical images for trait quantification and GWAS (Haas PMID 34957434, *Cell Genomics* 2021; Khurshid PMID 36944631, *Nat Commun* 2023). Recent work uses self-supervised contrastive learning to bypass manual annotation, running GWAS directly on image embeddings (iGWAS, Xie *et al.* PMID 38728357, *PLoS Genet* 2024).

- **AI Phenotyping**: Ensemble ML and multimodal topic models (EHR + genetics) for phenotype extraction and GWAS on imputed phenotypes (MILTON, Garg *et al.* PMID 39261665, *Nat Genet* 2024; MixEHR-SAGE, Yang *et al.* PMID 41627341, *Brief Bioinform* 2026).

- **AI Association Methods**: Neural network-based association tests (GWANN, Ghose *et al.* PMID 39775791, *Brief Bioinform* 2024) and Transformer-based models for discovering novel loci (InsightGWAS, Meng *et al.* PMID 41372126, *Nat Commun* 2025).

- **Post-GWAS AI**: Gene prioritization using polygenic features (PoPS, Weeks *et al.* PMID 37443254, *Nat Genet* 2023).

- **Evaluation**: Genomic foundation model scores used as functional annotations do not yet add common-variant discoveries beyond baselineLD across 27 UK Biobank traits (Bass *et al.*, bioRxiv 2026).
""",
    ("AI", "Agents"): """\
**Biomedical AI Agents**

LLM-powered agents, grouped on this page by what they do:

- **Data analysis & tool use**: agents that call bioinformatics tools, databases and APIs (GeneGPT, Jin *et al.* PMID 38341654, *Bioinformatics* 2024; Biomni, Huang *et al.* PMID 40501924, *bioRxiv* 2025; BioMedAgent, Bu *et al.* PMID 41912700, *Nat Biomed Eng* 2026; GeneAgent, Wang *et al.* PMID 40721871, *Nat Methods* 2025).
- **Diagnosis & variant interpretation**: rare disease diagnosis and Mendelian variant interpretation (DeepRare, Zhao *et al.* PMID 41708847, *Nature* 2026; MARRVEL-MCP, Everton *et al.* PMID 42167217, *Am J Hum Genet* 2026) and clinical decisions in an EHR sandbox (MIRA, Ferber *et al.* PMID 42310457, *Nature* 2026).
- **Hypothesis generation**: multi-agent reasoning that proposes and tests ideas (Co-Scientist, Gottweis *et al.* *Nature* 2026; Robin, Ghareeb *et al.* PMID 42156546, *Nature* 2026; Virtual Lab, Swanson *et al.* PMID 40730228, *Nature* 2025).
- **Experiment design**: gene editing and chemistry (CRISPR-GPT, Qu *et al.* PMID 40738974, *Nat Biomed Eng* 2026; ChemCrow, Bran *et al.* PMID 38799228, *Nat Mach Intell* 2024).
- **End-to-end research automation**: from idea to manuscript, not specific to biology (AI Scientist, Lu *et al.* PMID 41882133, *Nature* 2026; CodeScientist, Denario, AutoResearchClaw).

Trend: from single-purpose chatbots → tool-using multi-agent systems → autonomous research. Agent benchmarks such as BixBench are under Datasets & benchmarks.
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

Pathology foundation models make up most of this page, alongside models of clinical records (Delphi-2M, Shmatko *et al.* PMID 40963019, *Nature* 2025). Pathology models have grown rapidly since 2024. Models for computational pathology that learn from millions of whole-slide images:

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
    return _SECTION_DIRECTION.get(section)


def get_topic_direction(section: str, topic: str) -> str | None:
    """Return the topic-level direction card, or None."""
    return _TOPIC_DIRECTION.get((section, topic))


def get_subtopic_direction(section: str, topic: str, subtopic: str) -> str | None:
    """Return the subtopic-level direction card, or None."""
    return _SUBTOPIC_DIRECTION.get((section, topic, subtopic))


def render_direction_card(content: str) -> str:
    """Wrap direction content in a card div with proper class."""
    return (
        '<div class="catalog-direction-card" markdown="block">\n\n'
        + content.strip()
        + "\n\n</div>\n\n"
    )

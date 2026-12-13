# Survey: phonemic deviations hidden by Arabic ASR
2026-12-13. audit_mode: parallel-subagents. Targeted original-source check; not a systematic review. Citation counts not verified.

## Contents
- [Direct precedents](#direct-precedents)
- [Data and models](#data-and-models)
- [Decision](#decision)

## Direct precedents
| Source and evidence reviewed | Finding | Limit for Article 01 |
|---|---|---|
| [Chowdhury et al. (2026), §§3/6, Tables 5–6](https://arxiv.org/html/2610.05044v1) | Arabic young-reader ASR is compared to both verbatim and prompt references; on Kids-L2, large-v3 reports WER 47.15% vs verbatim and 43.00% vs prompt. | Preprint; normalized WER rather than phonemically adjudicated hidden-error recovery; raw audio to remain private. |
| [Gelin et al. (2023), Tables 1–2](https://doi.org/10.21437/SLaTE.2023-2) | On French jointly alignable items, augmented Transformer specificity 86.3% vs 74.7% of hybrid, recall 61.5% vs 71.4%; 69/353 were excluded from the detection denominator. | French, not Arabic; illustrates outcome trade-offs and incomplete coverage. |
| [Fanoush et al. (2025), abstract and institutional record](https://doi.org/10.1109/ACCESS.2025.3616335) | Direct SSL-based phoneme MDD in Saudi primary-school MSA. | No assumption that the authors' data are accessible or validation transfers. |
| [Alrashoudi et al. (2025), §§4.1–4.3](https://doi.org/10.1007/s10791-024-09489-8) | Fine-tuned Whisper, Wav2Vec2 and HuBERT on Arabic MDD; 80 speakers and speaker split in published work. | Different task/population and no equivalence to project splits. |

## Data and models
- [ASMDD depositor (checked 2026/12)](https://data.mendeley.com/datasets/x54dg53rmr/1): elicited words, Egyptian children 2–8, only example folders confirmed. No full independent reading benchmark.
- [L2-KSU export (checked 2026/12)](https://huggingface.co/datasets/IWAN/L2-KSU-Dataset): gated CC BY-NC-ND; export 818 rows with canonical/actual annotations, not the paper's verified split. Out-of-domain feasibility only, subject to permissions.
- [IQRA organizers (2026), §§2.2–2.3](https://doi.org/10.21437/Interspeech.2026-2445): [QuranMB.v2](https://huggingface.co/datasets/IqraEval/QuranMB.v2) human-reviewed recitation outcomes; [Iqra_Extra_IS26](https://huggingface.co/datasets/IqraEval/Iqra_Extra_IS26) elicited deliberate substitutions without exposed speaker key in published schema. Technical development only unless lineage, rights and independence are independently established. Recitation is not evidence for the target population.
- [Maroof model card (checked 2026/12), pinned v3](https://huggingface.co/MostafaMaroof/wav2vec2-arabic-phoneme-asr/tree/9c2bc0bc8a8eff1bbd1ea529cfedd9e6da95eefc): XLSR-53 + CTC, Apache-2.0 metadata, ASC and Iqra_train. Card PER not an AcoDyslex result; automatic references on iqra_dev and model lineage concerns on ASC. Verify tokenizer, CTC collapse, gemination and inventory before audio inference.

## Decision
Avoid generic novelty claims. Research question for this project: quantify reference-confirmed phonemic misses conditional on lexical agreement, then measure direct acoustic recoveries jointly with added false alerts and coverage. No eligible independent pediatric Arabic data qualified. No adult or recitation benchmark is to be presented as a pediatric result.
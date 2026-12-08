# paper-atlas-training

Model training code excerpted from a larger, unpublished project (`paper_atlas`).
Only the files that train or fit models, plus the three helper modules they import, are here.
No data, no model weights.

| file | what it trains |
|---|---|
| `paper_atlas/weakness_tag.py` | fine-tunes a small encoder to label reviewer weakness sentences (training labels from a local LLM via ollama) |
| `paper_atlas/claimsig/f07_cite_regress.py` | fine-tunes an encoder to regress citation counts from abstract goal/contribution sentences |
| `paper_atlas/claimsig/f14_contrib_type.py` | logistic regression on sentence embeddings for contribution type |
| `paper_atlas/claimsig/f12_concept_pair_forecast.py` | LightGBM forecaster for concept-pair emergence |
| `paper_atlas/wk_pattern.py` | logistic regression from weakness-tag patterns to review outcome |
| `paper_atlas/paths.py`, `review_join.py`, `verdict_eval.py` | helpers imported by the above |

Note: this is an excerpt. Some imported modules (`ingest`, `summarize`, `near`,
`openalex_fetch`, `openreview_fetch`) and the DuckDB/Parquet data under `D:/expert-data`
are not included, so the scripts will not run as-is.

---

从未公开的 `paper_atlas` 项目中摘出的模型训练代码：5 个训练/拟合模型的文件加 3 个它们依赖的辅助文件。不含数据和模型权重；部分被引用的模块和数据未包含，不能直接运行。

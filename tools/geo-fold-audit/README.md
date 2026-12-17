# Geo Fold Audit 0.1.0

**공간 예측 모델의 검증 조건이 실제 예측 지역과 얼마나 비슷한가요?**

시민과학 관측소, 필지 중심점, 환경 센서처럼 위치가 있는 자료를 대상으로 여러 교차검증 분할을 비교합니다. Python 3.10 이상에서 외부 패키지나 네트워크 연결 없이 실행됩니다.

```sh
git clone https://github.com/ohhyeongeun/open-humanity-hub.git
cd open-humanity-hub/tools/geo-fold-audit
python geo_fold_audit.py samples.csv targets.csv --folds interleaved grouped --radii 10 50 --details
python -m unittest -v
python experiment.py
```

예제의 예측 지점은 관측점에서 각각 5m 떨어져 있습니다. 검증 지점에서 가장 가까운 학습 지점까지의 거리는 교차 배치에서 모두 10m, 묶음 배치에서 90~100m입니다. 따라서 거리 분포 차이(W1)는 각각 5m와 90m입니다.

## Data contract

- Supply UTF-8 CSVs in the **same projected coordinate system in metres**. Reproject longitude and latitude first. No CRS detection or conversion is performed.
- Samples require x,y and one or more split columns. Each cell names the held-out fold for that row. Training uses the entire complement. No buffer exclusions or time windows. Default column is fold.
- Targets require x,y. Use a representative equal-weight sample of intended prediction locations. Repeated rows carry repeated weight. The final model is assumed to train on all samples.
- JSON includes SHA-256 of the raw inputs (samples first), version, per-fold and pooled summaries. Each row has equal weight in the pooled distribution. Radii are inclusive. Zero counts coincident coordinates across folds or between targets and samples. Inspect those cases before assuming leakage. With --details, distances follow CSV row order. Review sensitive location data before sharing reports.
- Runtime O(KN² + MN) for K partitions, N observations and M targets, plus sorting. Intended for modest surveys. Use representative target subsamples for large grids.

## Method

For each sample, find its minimum Euclidean distance to a sample outside its fold. For each target, find its minimum distance to any sample. Let F and G denote the respective empirical CDFs. Integrate max(F−G, 0) and max(G−F, 0) over distance by summing rectangles between consecutive distinct observed distances. These are **cv_nearer_m** and **cv_farther_m**. Their sum is the empirical one-dimensional Wasserstein distance **w1_m**. Both components can be positive even for equal means.

The diagnostic follows the geographic distance matching idea in [kNNDM CV (2024)](https://doi.org/10.5194/gmd-17-5897-2024). See also [CAST](https://cran.r-project.org/web/packages/CAST/vignettes/cast03-CV.html) for fold construction. This implementation audits supplied assignments. Its directional summaries help identify where the two distributions differ. No claim of a new distance metric is made.

## Reproducible synthetic check

50 seeds (0–49), 36 sites on a 1 km grid, two observations 20 m apart per site. Compare balanced random six-fold assignment with holding out entire horizontal rows (site). Predict a smooth sinusoidal field by 1-nearest-neighbor regression, breaking ties in input order. Local targets lie 20 m north of each site centre. Northern targets lie 950 m beyond the top row. Means from Python 3.14 follow.

| Domain | Split | W1 (m) | CV MAE | Target MAE | Mean absolute MAE gap |
|---|---|---:|---:|---:|---:|
| Local | random | 155.62 | 0.1636 | 0.0226 | 0.1410 |
| Local | site | 977.64 | 0.9322 | 0.0226 | 0.9097 |
| North | random | 787.49 | 0.1636 | 0.8958 | 0.7322 |
| North | site | 49.95 | 0.9322 | 0.8958 | 0.4942 |

The last column averages absolute differences **within seeds**. The northern site split still has substantial error mismatch despite similar distances. Geometry alone misses directional effects, covariate shift, label dependence and sampling bias. These constructed examples cannot establish general superiority or unbiased accuracy. For a field study, specify a target population in advance and compare estimates to observations from an independent survey.

실제 적용 시 예측할 지역을 먼저 정하고, 지역별로 대상 CSV를 나눠 반복 검사하세요. 거리가 비슷해도 지형이나 토지 이용이 다르면 오차가 달라집니다. 실제 성능은 독립적으로 수집한 관측값으로 확인해야 합니다.

## License and citation

[MIT](../../LICENSE-MIT) OR [Apache-2.0](../../LICENSE-APACHE). Cite Geo Fold Audit v0.1.0, Open Humanity Hub contributors, the commit URL, input hashes and command used. Contributions with reproducible counterexamples are welcome.

# Network Traffic Classifier — ML-Based Intrusion Detection

A machine learning pipeline that classifies network flow records as benign or
malicious, and further categorizes attacks into DoS, Probe, R2L, and U2R,
using the **NSL-KDD** benchmark dataset.

This project compares a tree-based baseline (**Random Forest**) against a
**feedforward neural network (MLP)** on both a binary and a multi-class
formulation of the problem, and includes a CLI demo that scores new flow
records with the trained models.

## Why NSL-KDD

NSL-KDD is a widely cited benchmark in intrusion-detection research. It fixes
several known issues in the original KDD Cup 1999 dataset (removes duplicate
records that biased earlier models toward frequent attack types) and —
importantly — its test set (`KDDTest+`) intentionally includes attack
patterns and difficulty levels not present in the training set (`KDDTrain+`).
That makes it a genuinely harder, more realistic generalization test than a
random train/test split of the same distribution, which is also why
published NSL-KDD benchmarks typically land in the 75–85% accuracy range
rather than near 99% — this project's results are consistent with that.

- Train: 125,973 labeled connection records
- Test: 22,544 labeled connection records
- 41 raw features per record (duration, protocol, service, byte counts,
  flow statistics, host-based statistics, etc.)
- 23 distinct attack types, grouped here into 4 top-level categories: DoS,
  Probe, R2L (remote-to-local), U2R (user-to-root)

## Project structure

```
network-traffic-classifier/
├── data/                       # NSL-KDD train/test files
├── src/
│   ├── columns.py              # Feature names + attack→category mapping
│   ├── preprocess.py           # Load, encode, scale pipeline
│   ├── train.py                # Trains all 4 models, saves metrics/plots
│   ├── classify.py             # CLI demo: score new flow records
│   └── sample_flows.csv        # Example unlabeled flows for the demo
├── models/                     # Saved trained models (joblib)
├── outputs/                    # Metrics, confusion matrices, charts
└── requirements.txt
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

**Train all models** (takes under a minute on CPU):
```bash
cd src
python train.py
```

**Classify new flow records:**
```bash
cd src
python classify.py --input sample_flows.csv
```

Output:
```
Row   Verdict    Confidence   Category   Src/Dst Bytes
------------------------------------------------------------
0     benign     0.0%         normal     217/1478
1     benign     0.0%         normal     2447/0
2     benign     0.0%         normal     241/1608
3     ATTACK     96.0%        probe      0/0
4     ATTACK     100.0%       dos        0/0
5     ATTACK     100.0%       probe      0/0
6     ATTACK     91.5%        probe      1/1
7     benign     8.5%         normal     30/93

4/8 flow(s) flagged as attacks.
```

`sample_flows.csv` contains 8 flow records sampled from the test set (3
normal, 2 `neptune`/DoS, 2 `satan`/Probe, 1 `guess_passwd`/R2L). Note row 7:
the R2L attack is missed — this isn't a bug, it's the model's real,
documented weak spot (see Limitations below), and it's a good illustration
of why per-class recall matters more than headline accuracy in security ML.

## Results

| Model | Task | Accuracy | Train time |
|---|---|---|---|
| Random Forest | Binary (benign/attack) | 76.5% | ~17s |
| MLP Neural Net | Binary (benign/attack) | 77.8% | ~22s |
| Random Forest | Multi-class (5 categories) | 73.7% | ~17s |
| MLP Neural Net | Multi-class (5 categories) | 76.2% | ~24s |

![Model comparison](outputs/model_comparison.png)

### Per-class performance (multi-class, test set)

| Category | RF Precision | RF Recall | MLP Precision | MLP Recall | Test support |
|---|---|---|---|---|---|
| normal | 0.63 | 0.97 | 0.68 | 0.93 | 9,711 |
| dos | 0.96 | 0.76 | 0.95 | 0.83 | 7,460 |
| probe | 0.85 | 0.60 | 0.68 | 0.69 | 2,421 |
| r2l | 0.81 | 0.00 | 0.84 | 0.10 | 2,885 |
| u2r | 0.33 | 0.01 | 0.81 | 0.31 | 67 |

**The MLP meaningfully outperforms the Random Forest on the rare attack
classes (R2L, U2R)**, despite similar overall accuracy — this is the most
interesting finding in this comparison. It suggests these attack types
depend on feature interactions the neural net captures better than the
tree ensemble, though both models still struggle badly here (see below).

![RF confusion matrix](outputs/rf_multiclass_confusion_matrix.png)
![MLP confusion matrix](outputs/mlp_multiclass_confusion_matrix.png)

### Feature importance (Random Forest, binary task)

![Feature importance](outputs/rf_binary_feature_importance.png)

The top features (`same_srv_rate`, `dst_host_srv_count`, `logged_in`,
`dst_host_same_srv_rate`) all make networking sense: they capture how
concentrated a host's traffic is on a single service and whether the
session authenticated — both classic signals of scanning/flooding behavior
vs. normal usage.

## Known limitations (and why they're documented, not hidden)

- **R2L and U2R recall is poor for both models** (near-zero for Random
  Forest). This matches published NSL-KDD literature — these attack types
  are behaviorally similar to normal traffic in this feature set and are
  heavily underrepresented in training data (995 R2L and 52 U2R examples
  out of ~126,000 training rows). Class weighting was applied but wasn't
  enough on its own; a production system would need either targeted feature
  engineering for these classes or a resampling strategy like SMOTE.
- **Class imbalance**: even the binary task has a real-world-plausible but
  still uneven split (67,343 normal vs. 58,630 attack in training).
- **The demo classifier expects NSL-KDD-schema flow records**, not raw
  `.pcap` files. Extracting these 41 statistical features from live traffic
  in real time would require a tool like CICFlowMeter or a custom
  Scapy-based flow aggregator — a natural next step for this project (see
  Future Work).
- **Accuracy in the 75–85% range is expected for this dataset**, not a
  sign of a broken pipeline — see the "Why NSL-KDD" section above.

## Future work

- Real `.pcap` → flow-feature extraction (Scapy or CICFlowMeter) to make
  the demo work on live/captured traffic instead of pre-labeled CSVs
- SMOTE or targeted oversampling for R2L/U2R to address the recall gap
- Hyperparameter tuning (grid/random search) for both models
- A small Flask dashboard showing live classification results, similar in
  spirit to the reporting layer in my `web-vuln-scanner` project
- Try a deeper architecture (more MLP layers, or a 1D-CNN over the feature
  vector) to see whether the R2L/U2R gap narrows further

## Dataset citation

M. Tavallaee, E. Bagheri, W. Lu, and A. Ghorbani, "A Detailed Analysis of
the KDD CUP 99 Data Set," Submitted to Second IEEE Symposium on
Computational Intelligence for Security and Defense Applications (CISDA),
2009.

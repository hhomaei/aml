# Dataset Description
## CIC-IDS2017 Educational Subset — Binary Intrusion Detection

### 1. File provided

The dataset for this assignment is a single CSV file:

`data/network_traffic_100000.csv`

It contains **100,000 network-flow records**. Each row represents a flow described by numerical measurements of traffic behaviour.

### 2. Prediction target

The file contains two label columns:

| Column | Meaning | Use |
|---|---|---|
| `Original_Label` | Original CIC-IDS2017 traffic/attack category | Context and error analysis only |
| `Binary_Label` | Binary classification target | Target variable (`y`) |

We use the following binary mapping:

| `Binary_Label` | Meaning | Classification role |
|---:|---|---|
| 0 | BENIGN | Negative class |
| 1 | Any non-BENIGN category | Positive class: ATTACK |

For all reported precision, recall, F1, and confusion-matrix interpretations, treat **ATTACK (1)** as the positive class.

**Important:** Never include either label column in the predictor matrix `X`. `Original_Label` can be used after prediction to understand which original categories are represented among false positives and false negatives.

### 3. Identifier

`record_id` identifies a row. It is not a traffic-behaviour measurement and must not be used as a predictive feature. Keep it only if you need to trace a particular record during error analysis.

### 4. Numerical traffic features

We retained **62 numerical features**. They describe flow duration, packet counts and lengths, packet rates, inter-arrival times (IAT), TCP flags, header lengths, window sizes, and active/idle behaviour.

The retained feature columns are:

- `Flow Duration`
- `Total Fwd Packets`
- `Total Backward Packets`
- `Total Length of Fwd Packets`
- `Total Length of Bwd Packets`
- `Fwd Packet Length Max`
- `Fwd Packet Length Min`
- `Fwd Packet Length Mean`
- `Fwd Packet Length Std`
- `Bwd Packet Length Max`
- `Bwd Packet Length Min`
- `Bwd Packet Length Mean`
- `Bwd Packet Length Std`
- `Flow Bytes/s`
- `Flow Packets/s`
- `Flow IAT Mean`
- `Flow IAT Std`
- `Flow IAT Max`
- `Flow IAT Min`
- `Fwd IAT Total`
- `Fwd IAT Mean`
- `Fwd IAT Std`
- `Fwd IAT Max`
- `Fwd IAT Min`
- `Bwd IAT Total`
- `Bwd IAT Mean`
- `Bwd IAT Std`
- `Bwd IAT Max`
- `Bwd IAT Min`
- `Fwd PSH Flags`
- `Fwd URG Flags`
- `Fwd Header Length`
- `Bwd Header Length`
- `Fwd Packets/s`
- `Bwd Packets/s`
- `Min Packet Length`
- `Max Packet Length`
- `Packet Length Mean`
- `Packet Length Std`
- `Packet Length Variance`
- `FIN Flag Count`
- `RST Flag Count`
- `PSH Flag Count`
- `ACK Flag Count`
- `URG Flag Count`
- `ECE Flag Count`
- `Down/Up Ratio`
- `Average Packet Size`
- `Subflow Fwd Bytes`
- `Subflow Bwd Bytes`
- `Init_Win_bytes_forward`
- `Init_Win_bytes_backward`
- `act_data_pkt_fwd`
- `min_seg_size_forward`
- `Active Mean`
- `Active Std`
- `Active Max`
- `Active Min`
- `Idle Mean`
- `Idle Std`
- `Idle Max`
- `Idle Min`

### 5. How we prepared this educational sample

We created this educational subset from a cleaned CIC-IDS2017 flow table.

- The source table contained **2,198,386 rows** before the educational sample was selected.
- We selected **100,000 rows** using proportional stratified sampling by `Original_Label` and day, with `random_state=42`. This preserves the sampled label/day proportions; it is **not** class balancing.
- We retained 62 numerical traffic features.
- We removed six exact duplicate feature columns: `SYN Flag Count`, `CWE Flag Count`, `Avg Fwd Segment Size`, `Avg Bwd Segment Size`, `Subflow Fwd Packets`, and `Subflow Bwd Packets`.
- We did not remove rows for missing or infinite values; the preparation check found zero such rows.
- We did not remove duplicate records or rows with conflicting labels; the preparation check found zero in either category.
- We did not remove constant features; none were identified.
- We did not apply scaling, imputation, feature ranking, class balancing, or automatic outlier removal. Outliers remain in the dataset.

These choices are intentional. Students are expected to investigate feature distributions and correlations, decide whether transformations are useful, and fit all learned preprocessing steps using training data only.

### 6. What is not included

The supplied dataset contains no separate day-metadata file. Do not expect or attempt to join day information. The sample was selected using day as one of the stratification variables, but day is not supplied as a modelling or analysis column.

Consequently, this assignment does not ask you to perform day-based evaluation. A random stratified split is suitable for the required exercise, but it does not establish that a model will generalize to a future time period, a different network, or a new attack campaign.

### 7. Recommended file layout

```text
NIDS-Assignment/
├── data/
│   └── network_traffic_100000.csv
├── DATASET_DESCRIPTION.md
└── notebooks/
    └── assignment.ipynb
```

### 8. Reproducibility note

The sample was selected with `random_state=42`. Set and report random states for your own train/validation/test split and model procedures where applicable. Always inspect the actual CSV you load; do not assume that a file has the expected shape or column names without checking.

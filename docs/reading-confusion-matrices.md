# Reading the multiclass confusion matrices

Why does the [results table](../README.md#per-class-performance-multi-class-test-set) show Random Forest recall of `0.00` for `r2l` even though the model got some cases right?

Start with the [Random Forest plot](../outputs/rf_multiclass_confusion_matrix.png). Each row is an **actual** label (vertical axis). Each column is a **predicted** label (horizontal axis).

- Read across the `r2l` row. The **13** on the diagonal counts cases correctly classified as `r2l`. The **2,868** under `normal` counts actual `r2l` cases the model classified as normal.
- Read down the `r2l` column. Of the **16** predictions of `r2l`, 13 were correct and three came from the `u2r` row.

**Recall** asks how many actual cases the model found. Divide the diagonal count by the row total (called `support` in the saved metrics). **Precision** asks how many predictions of that class were right. Divide the same count by the column total.

| Saved run | Recall for `r2l` | Precision for `r2l` |
| --- | ---: | ---: |
| [Random Forest](../outputs/rf_multiclass_metrics.json) | 13 / 2,885 = 0.45% | 13 / 16 = 81.25% |
| [MLP](../outputs/mlp_multiclass_metrics.json) | 291 / 2,885 = 10.09% | 291 / 347 = 83.86% |

The Random Forest recall is about 0.0045 as a fraction, which rounds to `0.00` at two decimal places. In the [MLP plot](../outputs/mlp_multiclass_confusion_matrix.png), the same row has 291 correct predictions. Both models were right about four times out of five when they predicted `r2l`, yet both missed most of the actual cases.

# GCC Loop Unrolling ML — Full Experiment Results

_Generated on: 2026-08-19 19:06:34_

## 1. Environment

- **GCC version:** `gcc (GCC) 16.1.1 20260728`
- **Python version:** `3.14.6`
- **CPU cores:** `4`
- **OS:** `Linux Mohammed 7.1.6-arch1-1 #1 SMP PREEMPT_DYNAMIC Tue, 04 Aug 2026 11:19:27 +0000 x86_64 GNU/Linux`

## 2. Dataset Summary

- Total functions generated: **30**
- Valid samples (used for training): **21**
- Excluded samples (GCC resolved loop statically): **9**
- Label distribution: **19 UNROLL / 2 NO-UNROLL**

### Excluded functions and reason

| Function | Reason |
|---|---|
| `fixed_small_loop_4` | GCC fully resolved the loop at compile time (no back-edge in optimized GIMPLE) |
| `fixed_small_loop_8` | GCC fully resolved the loop at compile time (no back-edge in optimized GIMPLE) |
| `string_length_like` | GCC fully resolved the loop at compile time (no back-edge in optimized GIMPLE) |
| `fixed_loop_2` | GCC fully resolved the loop at compile time (no back-edge in optimized GIMPLE) |
| `fixed_loop_3` | GCC fully resolved the loop at compile time (no back-edge in optimized GIMPLE) |
| `fixed_loop_6` | GCC fully resolved the loop at compile time (no back-edge in optimized GIMPLE) |
| `fixed_loop_10` | GCC fully resolved the loop at compile time (no back-edge in optimized GIMPLE) |
| `fixed_loop_12` | GCC fully resolved the loop at compile time (no back-edge in optimized GIMPLE) |
| `fixed_float_8` | GCC fully resolved the loop at compile time (no back-edge in optimized GIMPLE) |

## 3. Per-Function Measurement Log

### `sum_array_small`

- base = `7.320 ms`, unroll = `4.074 ms`, speedup = `+44.34%`, label = **UNROLL**

### `max_array`

- base = `38.697 ms`, unroll = `36.976 ms`, speedup = `+4.45%`, label = **UNROLL**

### `copy_array`

- base = `5.951 ms`, unroll = `4.819 ms`, speedup = `+19.03%`, label = **UNROLL**

### `count_positive`

- base = `9.656 ms`, unroll = `4.058 ms`, speedup = `+57.97%`, label = **UNROLL**

### `fixed_small_loop_4`

- base = `4.065 ms`, unroll = `4.052 ms`, speedup = `+0.33%`, label = **NO-UNROLL**

### `fixed_small_loop_8`

- base = `4.646 ms`, unroll = `4.202 ms`, speedup = `+9.56%`, label = **UNROLL**

### `apply_sqrt_like`

- base = `101.152 ms`, unroll = `71.336 ms`, speedup = `+29.48%`, label = **UNROLL**

### `apply_external_call`

- base = `118.833 ms`, unroll = `87.785 ms`, speedup = `+26.13%`, label = **UNROLL**

### `string_length_like`

- base = `6.584 ms`, unroll = `4.082 ms`, speedup = `+38.01%`, label = **UNROLL**

### `large_body_loop`

- base = `179.557 ms`, unroll = `179.516 ms`, speedup = `+0.02%`, label = **NO-UNROLL**

### `matrix_row_sum`

- base = `19.731 ms`, unroll = `4.027 ms`, speedup = `+79.59%`, label = **UNROLL**

### `nested_sum`

- base = `15.815 ms`, unroll = `4.082 ms`, speedup = `+74.19%`, label = **UNROLL**

### `nested_fixed_small`

- base = `8.261 ms`, unroll = `4.141 ms`, speedup = `+49.87%`, label = **UNROLL**

### `variable_large_loop`

- base = `13.915 ms`, unroll = `4.050 ms`, speedup = `+70.90%`, label = **UNROLL**

### `while_loop_variable`

- base = `7.344 ms`, unroll = `4.092 ms`, speedup = `+44.27%`, label = **UNROLL**

### `compute_only_loop`

- base = `175.904 ms`, unroll = `192.754 ms`, speedup = `-9.58%`, label = **NO-UNROLL**

### `fixed_compute_16`

- base = `15.944 ms`, unroll = `4.138 ms`, speedup = `+74.05%`, label = **UNROLL**

### `fixed_loop_2`

- base = `4.130 ms`, unroll = `4.082 ms`, speedup = `+1.17%`, label = **NO-UNROLL**

### `fixed_loop_3`

- base = `4.122 ms`, unroll = `4.036 ms`, speedup = `+2.09%`, label = **UNROLL**

### `fixed_loop_6`

- base = `4.311 ms`, unroll = `4.068 ms`, speedup = `+5.65%`, label = **UNROLL**

### `fixed_loop_10`

- base = `4.106 ms`, unroll = `4.042 ms`, speedup = `+1.56%`, label = **NO-UNROLL**

### `fixed_loop_12`

- base = `4.149 ms`, unroll = `4.078 ms`, speedup = `+1.71%`, label = **NO-UNROLL**

### `fixed_loop_20`

- base = `7.074 ms`, unroll = `4.093 ms`, speedup = `+42.14%`, label = **UNROLL**

### `fixed_loop_32`

- base = `10.465 ms`, unroll = `4.096 ms`, speedup = `+60.86%`, label = **UNROLL**

### `fixed_loop_64`

- base = `17.856 ms`, unroll = `4.080 ms`, speedup = `+77.15%`, label = **UNROLL**

### `loop_with_break`

- base = `18.046 ms`, unroll = `10.993 ms`, speedup = `+39.08%`, label = **UNROLL**

### `loop_with_continue`

- base = `12.077 ms`, unroll = `4.067 ms`, speedup = `+66.33%`, label = **UNROLL**

### `float_accumulate`

- base = `26.111 ms`, unroll = `5.816 ms`, speedup = `+77.73%`, label = **UNROLL**

### `double_dot_product`

- base = `29.642 ms`, unroll = `5.831 ms`, speedup = `+80.33%`, label = **UNROLL**

### `fixed_float_8`

- base = `5.816 ms`, unroll = `5.838 ms`, speedup = `-0.37%`, label = **NO-UNROLL**

## 4. Raw Data Table (valid samples)

| name | label | speedup | instruction_count | has_function_call | has_memory_access | phi_count | num_basic_blocks |
|---|---|---|---|---|---|---|---|
| sum_array_small | 1 | 0.44342 | 7 | 0 | 1 | 2 | 4 |
| max_array | 1 | 0.04449 | 7 | 0 | 1 | 2 | 4 |
| copy_array | 1 | 0.19027 | 6 | 0 | 1 | 1 | 4 |
| count_positive | 1 | 0.57973 | 4 | 0 | 0 | 1 | 6 |
| apply_sqrt_like | 1 | 0.29476 | 8 | 1 | 1 | 2 | 4 |
| apply_external_call | 1 | 0.26128 | 8 | 1 | 1 | 2 | 4 |
| large_body_loop | 0 | 0.00022 | 13 | 0 | 1 | 4 | 5 |
| matrix_row_sum | 1 | 0.79591 | 10 | 0 | 1 | 3 | 4 |
| nested_sum | 1 | 0.74192 | 7 | 0 | 1 | 2 | 9 |
| nested_fixed_small | 1 | 0.49867 | 11 | 1 | 0 | 2 | 3 |
| variable_large_loop | 1 | 0.70897 | 8 | 0 | 1 | 2 | 4 |
| while_loop_variable | 1 | 0.44275 | 7 | 0 | 1 | 2 | 4 |
| compute_only_loop | 0 | -0.09579 | 8 | 0 | 0 | 2 | 4 |
| fixed_compute_16 | 1 | 0.74047 | 6 | 0 | 0 | 2 | 3 |
| fixed_loop_20 | 1 | 0.42139 | 12 | 0 | 0 | 3 | 3 |
| fixed_loop_32 | 1 | 0.60856 | 12 | 0 | 0 | 3 | 3 |
| fixed_loop_64 | 1 | 0.77153 | 12 | 0 | 0 | 3 | 3 |
| loop_with_break | 1 | 0.39082 | 1 | 0 | 0 | 0 | 7 |
| loop_with_continue | 1 | 0.66327 | 4 | 0 | 0 | 1 | 6 |
| float_accumulate | 1 | 0.77726 | 8 | 0 | 1 | 2 | 4 |
| double_dot_product | 1 | 0.80328 | 8 | 0 | 1 | 2 | 4 |

## 5. Model Evaluation (Decision Tree, LOOCV) — Ablation on class_weight

- Samples used: **21** (19 UNROLL / 2 NO-UNROLL)
- Majority-class baseline accuracy: **90.5%**

### Comparison: with vs. without `class_weight="balanced"`

| Setting | LOOCV Accuracy | vs. Baseline |
|---|---|---|
| Baseline (always majority class) | 90.5% | — |
| Decision Tree, class_weight=None | 90.5% | +0.0 pp |
| Decision Tree, class_weight="balanced" | 28.6% | -61.9 pp |

### Without class_weight (class_weight=None)

**Confusion Matrix**

| | Predicted NO-UNROLL | Predicted UNROLL |
|---|---|---|
| **True NO-UNROLL** | 0 | 2 |
| **True UNROLL** | 0 | 19 |

**Per-Sample Predictions**

| Function | True Label | Predicted | Correct? |
|---|---|---|---|
| `sum_array_small` | 1 | 1 | Correct |
| `max_array` | 1 | 1 | Correct |
| `copy_array` | 1 | 1 | Correct |
| `count_positive` | 1 | 1 | Correct |
| `apply_sqrt_like` | 1 | 1 | Correct |
| `apply_external_call` | 1 | 1 | Correct |
| `large_body_loop` | 0 | 1 | Wrong |
| `matrix_row_sum` | 1 | 1 | Correct |
| `nested_sum` | 1 | 1 | Correct |
| `nested_fixed_small` | 1 | 1 | Correct |
| `variable_large_loop` | 1 | 1 | Correct |
| `while_loop_variable` | 1 | 1 | Correct |
| `compute_only_loop` | 0 | 1 | Wrong |
| `fixed_compute_16` | 1 | 1 | Correct |
| `fixed_loop_20` | 1 | 1 | Correct |
| `fixed_loop_32` | 1 | 1 | Correct |
| `fixed_loop_64` | 1 | 1 | Correct |
| `loop_with_break` | 1 | 1 | Correct |
| `loop_with_continue` | 1 | 1 | Correct |
| `float_accumulate` | 1 | 1 | Correct |
| `double_dot_product` | 1 | 1 | Correct |

**Learned Decision Rules (trained on full dataset)**

```
|--- phi_count <= 3.50
|   |--- has_memory_access <= 0.50
|   |   |--- num_basic_blocks <= 3.50
|   |   |   |--- class: 1
|   |   |--- num_basic_blocks >  3.50
|   |   |   |--- class: 1
|   |--- has_memory_access >  0.50
|   |   |--- class: 1
|--- phi_count >  3.50
|   |--- class: 0

```

**Feature Importances**

| Feature | Importance |
|---|---|
| `instruction_count` | 0.000 |
| `has_function_call` | 0.000 |
| `has_memory_access` | 0.058 |
| `phi_count` | 0.811 |
| `num_basic_blocks` | 0.131 |

### With class_weight="balanced"

**Confusion Matrix**

| | Predicted NO-UNROLL | Predicted UNROLL |
|---|---|---|
| **True NO-UNROLL** | 0 | 2 |
| **True UNROLL** | 13 | 6 |

**Per-Sample Predictions**

| Function | True Label | Predicted | Correct? |
|---|---|---|---|
| `sum_array_small` | 1 | 1 | Correct |
| `max_array` | 1 | 1 | Correct |
| `copy_array` | 1 | 1 | Correct |
| `count_positive` | 1 | 0 | Wrong |
| `apply_sqrt_like` | 1 | 0 | Wrong |
| `apply_external_call` | 1 | 0 | Wrong |
| `large_body_loop` | 0 | 1 | Wrong |
| `matrix_row_sum` | 1 | 0 | Wrong |
| `nested_sum` | 1 | 1 | Correct |
| `nested_fixed_small` | 1 | 0 | Wrong |
| `variable_large_loop` | 1 | 0 | Wrong |
| `while_loop_variable` | 1 | 1 | Correct |
| `compute_only_loop` | 0 | 1 | Wrong |
| `fixed_compute_16` | 1 | 1 | Correct |
| `fixed_loop_20` | 1 | 0 | Wrong |
| `fixed_loop_32` | 1 | 0 | Wrong |
| `fixed_loop_64` | 1 | 0 | Wrong |
| `loop_with_break` | 1 | 0 | Wrong |
| `loop_with_continue` | 1 | 0 | Wrong |
| `float_accumulate` | 1 | 0 | Wrong |
| `double_dot_product` | 1 | 0 | Wrong |

**Learned Decision Rules (trained on full dataset)**

```
|--- phi_count <= 3.50
|   |--- has_memory_access <= 0.50
|   |   |--- num_basic_blocks <= 3.50
|   |   |   |--- class: 1
|   |   |--- num_basic_blocks >  3.50
|   |   |   |--- class: 0
|   |--- has_memory_access >  0.50
|   |   |--- class: 1
|--- phi_count >  3.50
|   |--- class: 0

```

**Feature Importances**

| Feature | Importance |
|---|---|
| `instruction_count` | 0.000 |
| `has_function_call` | 0.000 |
| `has_memory_access` | 0.276 |
| `phi_count` | 0.439 |
| `num_basic_blocks` | 0.286 |

## 6. Notes for the Paper

- Copy the **Dataset Summary** numbers into Abstract/Results placeholders (`N`, `X%`, `Y%`, `below/above`).
- Copy the **Environment** block into the Experimental Setup section.
- The **Learned Decision Rules** and **Feature Importances** support the discussion of which features drove the model's decisions.
- Any misclassified sample (marked "Wrong" above) is worth discussing individually in Limitations, especially if it contains a branch (`if`) without a function call.
# GCC Loop Unrolling ML — Full Experiment Results

_Generated on: 2026-08-19 15:53:00_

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

- base = `7.321 ms`, unroll = `4.068 ms`, speedup = `+44.42%`, label = **UNROLL**

### `max_array`

- base = `38.466 ms`, unroll = `37.299 ms`, speedup = `+3.03%`, label = **UNROLL**

### `copy_array`

- base = `5.828 ms`, unroll = `4.600 ms`, speedup = `+21.08%`, label = **UNROLL**

### `count_positive`

- base = `9.642 ms`, unroll = `4.046 ms`, speedup = `+58.03%`, label = **UNROLL**

### `fixed_small_loop_4`

- base = `4.038 ms`, unroll = `4.031 ms`, speedup = `+0.17%`, label = **NO-UNROLL**

### `fixed_small_loop_8`

- base = `4.081 ms`, unroll = `4.176 ms`, speedup = `-2.31%`, label = **NO-UNROLL**

### `apply_sqrt_like`

- base = `100.773 ms`, unroll = `73.236 ms`, speedup = `+27.33%`, label = **UNROLL**

### `apply_external_call`

- base = `119.188 ms`, unroll = `87.965 ms`, speedup = `+26.20%`, label = **UNROLL**

### `string_length_like`

- base = `6.414 ms`, unroll = `4.107 ms`, speedup = `+35.96%`, label = **UNROLL**

### `large_body_loop`

- base = `180.398 ms`, unroll = `179.384 ms`, speedup = `+0.56%`, label = **NO-UNROLL**

### `matrix_row_sum`

- base = `19.681 ms`, unroll = `4.021 ms`, speedup = `+79.57%`, label = **UNROLL**

### `nested_sum`

- base = `15.864 ms`, unroll = `4.037 ms`, speedup = `+74.55%`, label = **UNROLL**

### `nested_fixed_small`

- base = `8.318 ms`, unroll = `4.167 ms`, speedup = `+49.90%`, label = **UNROLL**

### `variable_large_loop`

- base = `14.417 ms`, unroll = `4.079 ms`, speedup = `+71.70%`, label = **UNROLL**

### `while_loop_variable`

- base = `7.301 ms`, unroll = `4.097 ms`, speedup = `+43.89%`, label = **UNROLL**

### `compute_only_loop`

- base = `176.230 ms`, unroll = `192.768 ms`, speedup = `-9.38%`, label = **NO-UNROLL**

### `fixed_compute_16`

- base = `15.953 ms`, unroll = `4.131 ms`, speedup = `+74.11%`, label = **UNROLL**

### `fixed_loop_2`

- base = `4.101 ms`, unroll = `4.083 ms`, speedup = `+0.44%`, label = **NO-UNROLL**

### `fixed_loop_3`

- base = `4.034 ms`, unroll = `4.082 ms`, speedup = `-1.19%`, label = **NO-UNROLL**

### `fixed_loop_6`

- base = `4.067 ms`, unroll = `4.057 ms`, speedup = `+0.26%`, label = **NO-UNROLL**

### `fixed_loop_10`

- base = `4.111 ms`, unroll = `4.037 ms`, speedup = `+1.79%`, label = **NO-UNROLL**

### `fixed_loop_12`

- base = `4.039 ms`, unroll = `4.043 ms`, speedup = `-0.10%`, label = **NO-UNROLL**

### `fixed_loop_20`

- base = `7.491 ms`, unroll = `4.408 ms`, speedup = `+41.15%`, label = **UNROLL**

### `fixed_loop_32`

- base = `10.357 ms`, unroll = `4.068 ms`, speedup = `+60.73%`, label = **UNROLL**

### `fixed_loop_64`

- base = `18.089 ms`, unroll = `4.305 ms`, speedup = `+76.20%`, label = **UNROLL**

### `loop_with_break`

- base = `17.770 ms`, unroll = `10.788 ms`, speedup = `+39.29%`, label = **UNROLL**

### `loop_with_continue`

- base = `12.098 ms`, unroll = `4.069 ms`, speedup = `+66.36%`, label = **UNROLL**

### `float_accumulate`

- base = `26.955 ms`, unroll = `5.785 ms`, speedup = `+78.54%`, label = **UNROLL**

### `double_dot_product`

- base = `29.816 ms`, unroll = `5.793 ms`, speedup = `+80.57%`, label = **UNROLL**

### `fixed_float_8`

- base = `5.877 ms`, unroll = `5.811 ms`, speedup = `+1.13%`, label = **NO-UNROLL**

## 4. Raw Data Table (valid samples)

| name | label | speedup | instruction_count | has_function_call | has_memory_access | phi_count | num_basic_blocks |
|---|---|---|---|---|---|---|---|
| sum_array_small | 1 | 0.44424 | 7 | 0 | 1 | 2 | 4 |
| max_array | 1 | 0.03034 | 7 | 0 | 1 | 2 | 4 |
| copy_array | 1 | 0.21082 | 6 | 0 | 1 | 1 | 4 |
| count_positive | 1 | 0.58034 | 4 | 0 | 0 | 1 | 6 |
| apply_sqrt_like | 1 | 0.27326 | 8 | 1 | 1 | 2 | 4 |
| apply_external_call | 1 | 0.26196 | 8 | 1 | 1 | 2 | 4 |
| large_body_loop | 0 | 0.00562 | 13 | 0 | 1 | 4 | 5 |
| matrix_row_sum | 1 | 0.79569 | 10 | 0 | 1 | 3 | 4 |
| nested_sum | 1 | 0.74552 | 7 | 0 | 1 | 2 | 9 |
| nested_fixed_small | 1 | 0.49904 | 11 | 1 | 0 | 2 | 3 |
| variable_large_loop | 1 | 0.71705 | 8 | 0 | 1 | 2 | 4 |
| while_loop_variable | 1 | 0.43888 | 7 | 0 | 1 | 2 | 4 |
| compute_only_loop | 0 | -0.09384 | 8 | 0 | 0 | 2 | 4 |
| fixed_compute_16 | 1 | 0.74107 | 6 | 0 | 0 | 2 | 3 |
| fixed_loop_20 | 1 | 0.41154 | 12 | 0 | 0 | 3 | 3 |
| fixed_loop_32 | 1 | 0.60726 | 12 | 0 | 0 | 3 | 3 |
| fixed_loop_64 | 1 | 0.76202 | 12 | 0 | 0 | 3 | 3 |
| loop_with_break | 1 | 0.39291 | 1 | 0 | 0 | 0 | 7 |
| loop_with_continue | 1 | 0.66362 | 4 | 0 | 0 | 1 | 6 |
| float_accumulate | 1 | 0.78537 | 8 | 0 | 1 | 2 | 4 |
| double_dot_product | 1 | 0.80571 | 8 | 0 | 1 | 2 | 4 |

## 5. Model Evaluation (Decision Tree, LOOCV)

- Samples used: **21** (19 UNROLL / 2 NO-UNROLL)
- Majority-class baseline accuracy: **90.5%**
- Decision Tree LOOCV accuracy: **28.6%**
- Verdict: model is **BELOW** the baseline (-61.9 percentage points)

### Confusion Matrix

| | Predicted NO-UNROLL | Predicted UNROLL |
|---|---|---|
| **True NO-UNROLL** | 0 | 2 |
| **True UNROLL** | 13 | 6 |

### Per-Sample Predictions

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

### Learned Decision Rules (trained on full dataset)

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

### Feature Importances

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
import csv
import importlib
import os
import re
import statistics
import subprocess
import sys
import time
from datetime import datetime

def ensure_dependencies():
    required = {'sklearn': 'scikit-learn'}
    missing = []
    for import_name, pip_name in required.items():
        try:
            importlib.import_module(import_name)
        except ImportError:
            missing.append(pip_name)
    if not missing:
        print('All required Python packages are already installed.')
        return
    print(f'Missing packages detected: {missing}')
    print('Installing automatically via pip...')
    cmd = [sys.executable, '-m', 'pip', 'install', '--break-system-packages', *missing]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print('WARNING: automatic installation failed. Output below:')
        print(result.stdout[-2000:])
        print(result.stderr[-2000:])
        print('You may need to install manually, e.g.:')
        print(f'  pip install {' '.join(missing)} --break-system-packages')
    else:
        print(f'Successfully installed: {missing}')
    for import_name in required:
        try:
            importlib.import_module(import_name)
        except ImportError:
            print(f"WARNING: '{import_name}' still not importable after install attempt. Model training/evaluation step will be skipped.")
ensure_dependencies()
BASE = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(BASE, 'dataset', 'sources')
HARNESS_DIR = os.path.join(BASE, 'dataset', 'harness')
DUMP_DIR = os.path.join(BASE, 'dataset', 'gimple_dumps')
BUILD_DIR = os.path.join(BASE, 'dataset', 'builds')
RESULTS_CSV = os.path.join(BASE, 'dataset', 'results.csv')
EXCLUDED_CSV = os.path.join(BASE, 'dataset', 'excluded.csv')
RESULTS_MD = os.path.join(BASE, 'RESULTS.md')
for d in (SRC_DIR, HARNESS_DIR, DUMP_DIR, BUILD_DIR):
    os.makedirs(d, exist_ok=True)
N_TRIALS = 7
MARGIN = 0.02
REPEATS = 2000000
FEATURE_COLS = ['instruction_count', 'has_function_call', 'has_memory_access', 'phi_count', 'num_basic_blocks']

def build_function_list():
    functions = []

    def add(name, code):
        functions.append((name, code.strip() + '\n'))
    add('sum_array_small', '\nint sum_array_small(int *arr, int n) {\n    int sum = 0;\n    for (int i = 0; i < n; i++) {\n        sum += arr[i];\n    }\n    return sum;\n}\n')
    add('max_array', '\nint max_array(int *arr, int n) {\n    int m = arr[0];\n    for (int i = 1; i < n; i++) {\n        if (arr[i] > m) m = arr[i];\n    }\n    return m;\n}\n')
    add('copy_array', '\nvoid copy_array(int *dst, int *src, int n) {\n    for (int i = 0; i < n; i++) {\n        dst[i] = src[i];\n    }\n}\n')
    add('count_positive', '\nint count_positive(int *arr, int n) {\n    int c = 0;\n    for (int i = 0; i < n; i++) {\n        if (arr[i] > 0) c++;\n    }\n    return c;\n}\n')
    add('fixed_small_loop_4', '\nint fixed_small_loop_4(int *arr) {\n    int sum = 0;\n    for (int i = 0; i < 4; i++) {\n        sum += arr[i];\n    }\n    return sum;\n}\n')
    add('fixed_small_loop_8', '\nint fixed_small_loop_8(int *arr) {\n    int sum = 0;\n    for (int i = 0; i < 8; i++) {\n        sum += arr[i] * 2;\n    }\n    return sum;\n}\n')
    add('apply_sqrt_like', '\n__attribute__((noinline))\nstatic int square(int x) { return x * x; }\nint apply_square(int *arr, int n) {\n    int sum = 0;\n    for (int i = 0; i < n; i++) {\n        sum += square(arr[i]);\n    }\n    return sum;\n}\n')
    add('apply_external_call', '\n__attribute__((noinline))\nint external_transform(int x) { return (x * 7 + 3) % 101; }\nint apply_external(int *arr, int n) {\n    int sum = 0;\n    for (int i = 0; i < n; i++) {\n        sum += external_transform(arr[i]);\n    }\n    return sum;\n}\n')
    add('string_length_like', "\nint count_chars(char *s) {\n    int count = 0;\n    while (*s != '\\0') {\n        count++;\n        s++;\n    }\n    return count;\n}\n")
    add('large_body_loop', '\nint large_body_loop(int *arr, int n) {\n    int a = 0, b = 0, c = 0, d = 0;\n    for (int i = 0; i < n; i++) {\n        a += arr[i];\n        b += arr[i] * 2;\n        c += arr[i] * arr[i];\n        d = a + b - c;\n        if (d > 1000) d = 1000;\n        a = a % 97;\n        b = b ^ c;\n    }\n    return a + b + c + d;\n}\n')
    add('matrix_row_sum', '\nint matrix_row_sum(int *row, int n) {\n    int sum = 0;\n    int prev = 0;\n    for (int i = 0; i < n; i++) {\n        int v = row[i];\n        int delta = v - prev;\n        sum += v + (delta > 0 ? delta : -delta);\n        prev = v;\n    }\n    return sum;\n}\n')
    add('nested_sum', '\nint nested_sum(int *matrix, int rows, int cols) {\n    int sum = 0;\n    for (int i = 0; i < rows; i++) {\n        for (int j = 0; j < cols; j++) {\n            sum += matrix[i * cols + j];\n        }\n    }\n    return sum;\n}\n')
    add('nested_fixed_small', '\nint nested_fixed_small(int *matrix) {\n    int sum = 0;\n    for (int i = 0; i < 4; i++) {\n        for (int j = 0; j < 4; j++) {\n            sum += matrix[i * 4 + j];\n        }\n    }\n    return sum;\n}\n')
    add('variable_large_loop', '\nlong variable_large_loop(int *arr, int n) {\n    long sum = 0;\n    for (int i = 0; i < n; i++) {\n        sum += arr[i];\n    }\n    return sum;\n}\n')
    add('while_loop_variable', '\nint while_loop_variable(int *arr, int n) {\n    int i = 0, sum = 0;\n    while (i < n) {\n        sum += arr[i];\n        i++;\n    }\n    return sum;\n}\n')
    add('compute_only_loop', '\nlong compute_only_loop(int n) {\n    long acc = 1;\n    for (int i = 1; i <= n; i++) {\n        acc = (acc * 31 + i) % 1000000007;\n    }\n    return acc;\n}\n')
    add('fixed_compute_16', '\nlong fixed_compute_16(long start) {\n    long acc = start;\n    for (int i = 0; i < 16; i++) {\n        acc = acc * 3 + 1;\n    }\n    return acc;\n}\n')
    for size in [2, 3, 6, 10, 12, 20, 32, 64]:
        add(f'fixed_loop_{size}', f'\nint fixed_loop_{size}(int *arr) {{\n    int sum = 0;\n    for (int i = 0; i < {size}; i++) {{\n        sum += arr[i] + i;\n    }}\n    return sum;\n}}\n')
    add('loop_with_break', '\nint loop_with_break(int *arr, int n, int target) {\n    int idx = -1;\n    for (int i = 0; i < n; i++) {\n        if (arr[i] == target) {\n            idx = i;\n            break;\n        }\n    }\n    return idx;\n}\n')
    add('loop_with_continue', '\nint loop_with_continue(int *arr, int n) {\n    int sum = 0;\n    for (int i = 0; i < n; i++) {\n        if (arr[i] < 0) continue;\n        sum += arr[i];\n    }\n    return sum;\n}\n')
    add('float_accumulate', '\nfloat float_accumulate(float *arr, int n) {\n    float sum = 0.0f;\n    for (int i = 0; i < n; i++) {\n        sum += arr[i] * 0.5f;\n    }\n    return sum;\n}\n')
    add('double_dot_product', '\ndouble double_dot_product(double *a, double *b, int n) {\n    double sum = 0.0;\n    for (int i = 0; i < n; i++) {\n        sum += a[i] * b[i];\n    }\n    return sum;\n}\n')
    add('fixed_float_8', '\nfloat fixed_float_8(float *arr) {\n    float sum = 0.0f;\n    for (int i = 0; i < 8; i++) {\n        sum += arr[i] * arr[i];\n    }\n    return sum;\n}\n')
    return functions

def write_sources(functions):
    for name, code in functions:
        with open(os.path.join(SRC_DIR, f'{name}.c'), 'w') as f:
            f.write(code)

def harness_main_bodies():
    bodies = {'sum_array_small': '\nint arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = (k * 37 + 5) % 100;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += sum_array_small(arr, 32);\nprintf("%ld\\n", acc);\n', 'max_array': '\nint arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = (k * 53 + 7) % 1000;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += max_array(arr, 32);\nprintf("%ld\\n", acc);\n', 'copy_array': '\nint src[64], dst[64];\nfor (int k = 0; k < 64; k++) src[k] = k;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) { copy_array(dst, src, 32); acc += dst[0]; }\nprintf("%ld\\n", acc);\n', 'count_positive': '\nint arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = (k * 17) % 41 - 20;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += count_positive(arr, 32);\nprintf("%ld\\n", acc);\n', 'fixed_small_loop_4': '\nint arr[8] = {1,2,3,4,5,6,7,8};\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += fixed_small_loop_4(arr);\nprintf("%ld\\n", acc);\n', 'fixed_small_loop_8': '\nint arr[8] = {1,2,3,4,5,6,7,8};\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += fixed_small_loop_8(arr);\nprintf("%ld\\n", acc);\n', 'apply_sqrt_like': '\nint arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = (k * 13) % 50;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += apply_square(arr, 32);\nprintf("%ld\\n", acc);\n', 'apply_external_call': '\nint arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = (k * 13) % 50;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += apply_external(arr, 32);\nprintf("%ld\\n", acc);\n', 'string_length_like': '\nchar s[65];\nfor (int k = 0; k < 64; k++) s[k] = \'a\' + (k % 26);\ns[64] = \'\\0\';\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += count_chars(s);\nprintf("%ld\\n", acc);\n', 'large_body_loop': '\nint arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = (k * 29 + 3) % 200;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += large_body_loop(arr, 32);\nprintf("%ld\\n", acc);\n', 'matrix_row_sum': '\nint row[64];\nfor (int k = 0; k < 64; k++) row[k] = (k * 41) % 300 - 150;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += matrix_row_sum(row, 32);\nprintf("%ld\\n", acc);\n', 'nested_sum': '\nint mat[64];\nfor (int k = 0; k < 64; k++) mat[k] = k;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += nested_sum(mat, 8, 8);\nprintf("%ld\\n", acc);\n', 'nested_fixed_small': '\nint mat[16];\nfor (int k = 0; k < 16; k++) mat[k] = k;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += nested_fixed_small(mat);\nprintf("%ld\\n", acc);\n', 'variable_large_loop': '\nint arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = (k * 19) % 80;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += variable_large_loop(arr, 32);\nprintf("%ld\\n", acc);\n', 'while_loop_variable': '\nint arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = (k * 23) % 90;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += while_loop_variable(arr, 32);\nprintf("%ld\\n", acc);\n', 'compute_only_loop': '\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += compute_only_loop(30);\nprintf("%ld\\n", acc);\n', 'fixed_compute_16': '\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += fixed_compute_16(r % 97);\nprintf("%ld\\n", acc);\n', 'loop_with_break': '\nint arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = k;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += loop_with_break(arr, 32, 17);\nprintf("%ld\\n", acc);\n', 'loop_with_continue': '\nint arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = (k * 7) % 20 - 10;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += loop_with_continue(arr, 32);\nprintf("%ld\\n", acc);\n', 'float_accumulate': '\nfloat arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = (float)(k % 10);\nvolatile float acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += float_accumulate(arr, 32);\nprintf("%f\\n", acc);\n', 'double_dot_product': '\ndouble a[64], b[64];\nfor (int k = 0; k < 64; k++) { a[k] = k % 10; b[k] = (k+1) % 7; }\nvolatile double acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += double_dot_product(a, b, 32);\nprintf("%f\\n", acc);\n', 'fixed_float_8': '\nfloat arr[8] = {1.0f,2.0f,3.0f,4.0f,5.0f,6.0f,7.0f,8.0f};\nvolatile float acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += fixed_float_8(arr);\nprintf("%f\\n", acc);\n'}
    for size in [2, 3, 6, 10, 12, 20, 32, 64]:
        bodies[f'fixed_loop_{size}'] = f'\nint arr[64];\nfor (int k = 0; k < 64; k++) arr[k] = (k * 11) % 40;\nvolatile long acc = 0;\nfor (long r = 0; r < __REPEATS__; r++) acc += fixed_loop_{size}(arr);\nprintf("%ld\\n", acc);\n'
    return bodies

def write_harness_files(functions, bodies):
    for name, source_code in functions:
        if name not in bodies:
            print(f'  WARNING: no harness body for {name}, skipping harness generation')
            continue
        main_body = bodies[name].replace('__REPEATS__', str(REPEATS))
        harness_code = f'#include <stdio.h>\n\n{source_code}\nint main(void) {{\n{main_body}\n    return 0;\n}}\n'
        with open(os.path.join(HARNESS_DIR, f'{name}.c'), 'w') as f:
            f.write(harness_code)

def compile_variant(src_path, out_path, extra_flags):
    cmd = ['gcc', '-O2', *extra_flags, src_path, '-o', out_path, '-lm']
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        return (False, result.stderr)
    return (True, '')

def measure_runtime(binary_path, n_trials):
    times = []
    for _ in range(n_trials):
        t0 = time.perf_counter()
        subprocess.run([binary_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        t1 = time.perf_counter()
        times.append(t1 - t0)
    return statistics.median(times)

def extract_basic_blocks(gimple_text):
    blocks = {}
    current_bb = None
    for line in gimple_text.splitlines():
        m = re.match('\\s*<bb (\\d+)>', line)
        if m:
            current_bb = m.group(1)
            blocks[current_bb] = []
            continue
        if current_bb is not None and line.strip():
            blocks[current_bb].append(line.strip())
    return blocks

def find_loop_block(blocks):
    for bb_id, lines in blocks.items():
        for line in lines:
            m = re.search('goto <bb (\\d+)>', line)
            if m and int(m.group(1)) <= int(bb_id):
                return (bb_id, lines)
    return None

def extract_features(gimple_text):
    blocks = extract_basic_blocks(gimple_text)
    loop = find_loop_block(blocks)
    if loop is None:
        return {'has_loop': 0, 'instruction_count': 0, 'has_function_call': 0, 'has_memory_access': 0, 'phi_count': 0, 'num_basic_blocks': len(blocks)}
    bb_id, lines = loop
    instruction_count = len([l for l in lines if not l.startswith('#') and (not l.startswith('if'))])
    has_function_call = int(any((re.search('\\w+\\s*\\([^)]*\\);', l) for l in lines)))
    has_memory_access = int(any(('MEM[' in l for l in lines)))
    phi_count = len([l for l in lines if l.startswith('#') and 'PHI' in l])
    return {'has_loop': 1, 'instruction_count': instruction_count, 'has_function_call': has_function_call, 'has_memory_access': has_memory_access, 'phi_count': phi_count, 'num_basic_blocks': len(blocks)}

def get_gimple_dump(name, src_path):
    work_dir = os.path.join(DUMP_DIR, name)
    os.makedirs(work_dir, exist_ok=True)
    obj_path = os.path.join(work_dir, f'{name}.o')
    cmd = ['gcc', '-O2', '-fdump-tree-optimized', '-c', src_path, '-o', obj_path]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=work_dir)
    if result.returncode != 0:
        return ''
    dump_files = [f for f in os.listdir(work_dir) if f.endswith('.optimized')]
    if not dump_files:
        return ''
    with open(os.path.join(work_dir, dump_files[0])) as f:
        return f.read()

def run_measurement_pipeline(functions, log_lines):
    rows = []
    for name, _ in functions:
        harness_path = os.path.join(HARNESS_DIR, f'{name}.c')
        if not os.path.exists(harness_path):
            continue
        log_lines.append(f'### `{name}`\n')
        base_bin = os.path.join(BUILD_DIR, f'{name}_base')
        unroll_bin = os.path.join(BUILD_DIR, f'{name}_unroll')
        ok_base, err_base = compile_variant(harness_path, base_bin, [])
        ok_unroll, err_unroll = compile_variant(harness_path, unroll_bin, ['-funroll-loops'])
        if not (ok_base and ok_unroll):
            log_lines.append(f'- SKIPPED (compile failure): `{err_base or err_unroll}`\n')
            continue
        t_base = measure_runtime(base_bin, N_TRIALS)
        t_unroll = measure_runtime(unroll_bin, N_TRIALS)
        speedup = (t_base - t_unroll) / t_base if t_base > 0 else 0.0
        label = 1 if speedup > MARGIN else 0
        log_lines.append(f'- base = `{t_base * 1000:.3f} ms`, unroll = `{t_unroll * 1000:.3f} ms`, speedup = `{speedup * 100:+.2f}%`, label = **{('UNROLL' if label else 'NO-UNROLL')}**\n')
        original_src = os.path.join(SRC_DIR, f'{name}.c')
        gimple_text = get_gimple_dump(name, original_src)
        features = extract_features(gimple_text)
        row = {'name': name, 'time_base_ms': round(t_base * 1000, 5), 'time_unroll_ms': round(t_unroll * 1000, 5), 'speedup': round(speedup, 5), 'label': label, **features}
        rows.append(row)
    return rows

def train_and_evaluate(valid_rows):
    try:
        from sklearn.tree import DecisionTreeClassifier, export_text
        from sklearn.model_selection import LeaveOneOut
        from sklearn.metrics import accuracy_score, confusion_matrix
    except ImportError:
        return None
    X = [[float(r[c]) for c in FEATURE_COLS] for r in valid_rows]
    y = [r['label'] for r in valid_rows]
    names = [r['name'] for r in valid_rows]
    if len(X) < 4:
        return None
    majority_baseline_acc = sum(y) / len(y) if sum(y) >= len(y) / 2 else 1 - sum(y) / len(y)
    loo = LeaveOneOut()
    y_true_all, y_pred_all = ([], [])
    for train_idx, test_idx in loo.split(X):
        X_train = [X[i] for i in train_idx]
        y_train = [y[i] for i in train_idx]
        X_test = [X[i] for i in test_idx]
        clf = DecisionTreeClassifier(max_depth=3, class_weight='balanced', random_state=42)
        clf.fit(X_train, y_train)
        pred = clf.predict(X_test)
        y_true_all.extend([y[i] for i in test_idx])
        y_pred_all.extend(pred)
    acc = accuracy_score(y_true_all, y_pred_all)
    cm = confusion_matrix(y_true_all, y_pred_all, labels=[0, 1])
    final_clf = DecisionTreeClassifier(max_depth=3, class_weight='balanced', random_state=42)
    final_clf.fit(X, y)
    rules_text = export_text(final_clf, feature_names=FEATURE_COLS)
    importances = dict(zip(FEATURE_COLS, final_clf.feature_importances_))
    per_sample = [{'name': n, 'true': yt, 'pred': yp, 'correct': yt == yp} for n, yt, yp in zip(names, y_true_all, y_pred_all)]
    return {'n_samples': len(X), 'n_unroll': sum(y), 'n_no_unroll': len(y) - sum(y), 'majority_baseline_acc': majority_baseline_acc, 'loocv_accuracy': acc, 'confusion_matrix': cm.tolist(), 'per_sample': per_sample, 'rules_text': rules_text, 'importances': importances}

def write_results_md(env_info, valid_rows, excluded_rows, eval_result, log_lines):
    lines = []
    lines.append('# GCC Loop Unrolling ML — Full Experiment Results\n')
    lines.append(f'_Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}_\n')
    lines.append('## 1. Environment\n')
    for k, v in env_info.items():
        lines.append(f'- **{k}:** `{v}`')
    lines.append('')
    lines.append('## 2. Dataset Summary\n')
    lines.append(f'- Total functions generated: **{len(valid_rows) + len(excluded_rows)}**')
    lines.append(f'- Valid samples (used for training): **{len(valid_rows)}**')
    lines.append(f'- Excluded samples (GCC resolved loop statically): **{len(excluded_rows)}**')
    if valid_rows:
        n_unroll = sum((r['label'] for r in valid_rows))
        n_no_unroll = len(valid_rows) - n_unroll
        lines.append(f'- Label distribution: **{n_unroll} UNROLL / {n_no_unroll} NO-UNROLL**')
    lines.append('')
    if excluded_rows:
        lines.append('### Excluded functions and reason\n')
        lines.append('| Function | Reason |')
        lines.append('|---|---|')
        for r in excluded_rows:
            lines.append(f'| `{r['name']}` | GCC fully resolved the loop at compile time (no back-edge in optimized GIMPLE) |')
        lines.append('')
    lines.append('## 3. Per-Function Measurement Log\n')
    lines.extend(log_lines)
    lines.append('## 4. Raw Data Table (valid samples)\n')
    if valid_rows:
        cols = ['name', 'label', 'speedup', 'instruction_count', 'has_function_call', 'has_memory_access', 'phi_count', 'num_basic_blocks']
        lines.append('| ' + ' | '.join(cols) + ' |')
        lines.append('|' + '---|' * len(cols))
        for r in valid_rows:
            row_vals = [str(r.get(c, '')) for c in cols]
            lines.append('| ' + ' | '.join(row_vals) + ' |')
    lines.append('')
    lines.append('## 5. Model Evaluation (Decision Tree, LOOCV)\n')
    if eval_result is None:
        lines.append('_Not enough valid samples to train/evaluate a model (need >= 4), or scikit-learn is not installed (`pip install scikit-learn --break-system-packages`)._\n')
    else:
        lines.append(f'- Samples used: **{eval_result['n_samples']}** ({eval_result['n_unroll']} UNROLL / {eval_result['n_no_unroll']} NO-UNROLL)')
        lines.append(f'- Majority-class baseline accuracy: **{eval_result['majority_baseline_acc'] * 100:.1f}%**')
        lines.append(f'- Decision Tree LOOCV accuracy: **{eval_result['loocv_accuracy'] * 100:.1f}%**')
        diff = eval_result['loocv_accuracy'] - eval_result['majority_baseline_acc']
        verdict = 'ABOVE' if diff > 0 else 'BELOW' if diff < 0 else 'EQUAL TO'
        lines.append(f'- Verdict: model is **{verdict}** the baseline ({diff * 100:+.1f} percentage points)\n')
        cm = eval_result['confusion_matrix']
        lines.append('### Confusion Matrix\n')
        lines.append('| | Predicted NO-UNROLL | Predicted UNROLL |')
        lines.append('|---|---|---|')
        lines.append(f'| **True NO-UNROLL** | {cm[0][0]} | {cm[0][1]} |')
        lines.append(f'| **True UNROLL** | {cm[1][0]} | {cm[1][1]} |')
        lines.append('')
        lines.append('### Per-Sample Predictions\n')
        lines.append('| Function | True Label | Predicted | Correct? |')
        lines.append('|---|---|---|---|')
        for s in eval_result['per_sample']:
            mark = 'Correct' if s['correct'] else 'Wrong'
            lines.append(f'| `{s['name']}` | {s['true']} | {s['pred']} | {mark} |')
        lines.append('')
        lines.append('### Learned Decision Rules (trained on full dataset)\n')
        lines.append('```')
        lines.append(eval_result['rules_text'])
        lines.append('```\n')
        lines.append('### Feature Importances\n')
        lines.append('| Feature | Importance |')
        lines.append('|---|---|')
        for feat, imp in eval_result['importances'].items():
            lines.append(f'| `{feat}` | {imp:.3f} |')
        lines.append('')
    lines.append('## 6. Notes for the Paper\n')
    lines.append('- Copy the **Dataset Summary** numbers into Abstract/Results placeholders (`N`, `X%`, `Y%`, `below/above`).')
    lines.append('- Copy the **Environment** block into the Experimental Setup section.')
    lines.append("- The **Learned Decision Rules** and **Feature Importances** support the discussion of which features drove the model's decisions.")
    lines.append('- Any misclassified sample (marked "Wrong" above) is worth discussing individually in Limitations, especially if it contains a branch (`if`) without a function call.')
    with open(RESULTS_MD, 'w') as f:
        f.write('\n'.join(lines))

def get_env_info():

    def run(cmd):
        try:
            return subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
        except Exception:
            return 'unknown'
    return {'GCC version': run(['gcc', '--version']).splitlines()[0] if run(['gcc', '--version']) else 'unknown', 'Python version': sys.version.split()[0], 'CPU cores': run(['nproc']) or 'unknown', 'OS': run(['uname', '-a']) or 'unknown'}

def main():
    print('=' * 60)
    print('STEP 1/5: Generating source dataset (30 functions)...')
    print('=' * 60)
    functions = build_function_list()
    write_sources(functions)
    print(f'  -> {len(functions)} source files written to {SRC_DIR}')
    print('\n' + '=' * 60)
    print('STEP 2/5: Generating measurement harness files...')
    print('=' * 60)
    bodies = harness_main_bodies()
    write_harness_files(functions, bodies)
    print(f'  -> harness files written to {HARNESS_DIR}')
    print('\n' + '=' * 60)
    print('STEP 3/5: Running empirical measurement + feature extraction...')
    print('(this compiles and runs each function ~14M times total - may take a few minutes)')
    print('=' * 60)
    log_lines = []
    all_rows = run_measurement_pipeline(functions, log_lines)
    valid_rows = [r for r in all_rows if r['has_loop'] == 1]
    excluded_rows = [r for r in all_rows if r['has_loop'] == 0]
    if valid_rows:
        fieldnames = list(valid_rows[0].keys())
        with open(RESULTS_CSV, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(valid_rows)
    if excluded_rows:
        fieldnames = list(excluded_rows[0].keys())
        with open(EXCLUDED_CSV, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(excluded_rows)
    print(f'  -> {len(valid_rows)} valid samples, {len(excluded_rows)} excluded')
    print(f'  -> saved to {RESULTS_CSV} and {EXCLUDED_CSV}')
    print('\n' + '=' * 60)
    print('STEP 4/5: Training Decision Tree + LOOCV evaluation...')
    print('=' * 60)
    eval_result = train_and_evaluate(valid_rows)
    if eval_result:
        print(f'  -> LOOCV accuracy: {eval_result['loocv_accuracy'] * 100:.1f}% (baseline: {eval_result['majority_baseline_acc'] * 100:.1f}%)')
    else:
        print('  -> skipped (not enough samples or scikit-learn missing)')
    print('\n' + '=' * 60)
    print('STEP 5/5: Writing RESULTS.md report...')
    print('=' * 60)
    env_info = get_env_info()
    write_results_md(env_info, valid_rows, excluded_rows, eval_result, log_lines)
    print(f'  -> full report written to {RESULTS_MD}')
    print('\nDONE. Open RESULTS.md for the complete report.')
if __name__ == '__main__':
    main()
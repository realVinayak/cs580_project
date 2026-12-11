# CS580 Project: Query Processing on Database Systems

This repository contain all the code implementions of different join problems for CS 580 project. 

## Directory structure

```
cs580_project/
├── README.md
├── Project_CS580-5.pdf            # assignment
├── CS_580_Project_Report.pdf      # report
├── utils.py                       # argument parsing, table loading, output helpers
├── problem_1.py                   # binary hash join 
├── yk.py                          # Yannakakis semijoin reduction
├── problem_2.py                   # line join with Yannakakis
├── problem_3.py                   # line join as a sequence of binary joins
├── problem_7_generic_join.py      # GenericJoin for the triangle-tail query
├── problem_7_ghw.py               # GHW: binary-join for triangle bag + Yannakakis
├── problem_7_fhw.py               # FHW: GenericJoin for triangle bag + Yannakakis
└── data/
    ├── problem1_hash_join/        # R1, R2 (1000 tuples each)
    ├── problem4_random_4line/     # R1–R4 (1000 tuples each)
    ├── problem5_selective_4line/  # R1–R4 (5000 tuples each)
    └── problem7_triangle_tail/    # R1–R10 (500 tuples each)
```

## Running

Every script takes the same arguments:

| Argument | Required | Meaning |
|---|---|---|
| `--data_dir` | yes | Dataset folder containing `schema.json` and the relation files |
| `--out_result` | no | Output file. Defaults to `<data_dir>/result.txt` |

Run all commands from the repository root.

| Problem | Task | Command |
|---|---|---|
| 1 | Binary hash join | `python problem_1.py --data_dir data/problem1_hash_join` |
| 2 | Line join with Yannakakis | `python problem_2.py --data_dir <line-join dataset>` |
| 3 | Line join as a sequence of binary joins | `python problem_3.py --data_dir <line-join dataset>` |
| 4 | 4-line join, Yannakakis | `python problem_2.py --data_dir data/problem4_random_4line --out_result data/problem4_random_4line/result_yannakakis.txt` |
| 4 | 4-line join, binary joins | `python problem_3.py --data_dir data/problem4_random_4line --out_result data/problem4_random_4line/result_binary.txt` |
| 5 | Selective 4-line join, Yannakakis | `python problem_2.py --data_dir data/problem5_selective_4line --out_result data/problem5_selective_4line/result_yannakakis.txt` |
| 5 | Selective 4-line join, binary joins | `python problem_3.py --data_dir data/problem5_selective_4line --out_result data/problem5_selective_4line/result_binary.txt` |
| 6 | 4-line join on MySQL | Run in MySQL on the Problem 5 dataset (details in the report) |
| 7 | Triangle tail, GenericJoin | `python problem_7_generic_join.py --data_dir data/problem7_triangle_tail` |
| 7 | Triangle tail, GHW | `python problem_7_ghw.py --data_dir data/problem7_triangle_tail` |
| 7 | Triangle tail, FHW | `python problem_7_fhw.py --data_dir data/problem7_triangle_tail` |

Problems 2 and 3 both write to `result.txt` by default, so the Problem 4 and 5 commands pass `--out_result` to keep the two outputs apart.

The Problem 7 scripts add a suffix to the output file name, so their results are written to:

- `data/problem7_triangle_tail/result_generic_join.txt`
- `data/problem7_triangle_tail/result_ghw.txt`
- `data/problem7_triangle_tail/result_fhw.txt`

Each script prints the join result, its running time, and write the results to folder. We exclude data loading times from runtime. 

## Output format

Each result file contains the table name, its columns and row count, followed by one tab-separated row per output tuple.

# Python Speed Challenge: Optimized Project

Ei project-ti Python code-ke Vectorization ebong Cython use kore optimize korar ekti proyash. 

## Performance Evaluation Report
| Paddhati | Somoy (1 Million Records) | Goti Briddhi (Speedup) |
| :--- | :--- | :--- |
| Sadharon Loop (Python) | ~3.5 Second | 1x (Baseline) |
| Vectorized (NumPy) | 0.1023 Second | ~34x |
| Cython Optimized | 0.0482 Second | ~72x |

## Projct-er Boishishto
- **Vectorization:** NumPy use kore loop-mukt gonona.
- **Cython Conversion:** Python code-ke C-te rupantor kore performance briddhi.
- **Hardware Efficiency:** Intel Core i5-6500-e kom CPU resource use.

## Installation O User Manual
1. Virtual Environment toiri korun: `python3 -m venv myenv`
2. Environment activate korun: `source myenv/bin/activate`
3. Dependency install korun: `pip install numpy cython setuptools`
4. Cython build korun: `python setup.py build_ext --inplace`

## Bonus Task & Multi-threading
Amra Dask ebong PySpark explore korechi distributed computing-er jonno. Asyncio use kore IO-bound task-e somoy komano hoyeche. Missing value handling-er jonno `fillna()` use kora hoyeche ja preprocessing-e somoy bachay.

## GitHub Action Triggers
GitHub Actions trigger korar jonno `.github/workflows/main.yml` file-ti check korun. `git push origin Optimized_Project` command-er maddhome workflow autometically run hobe.

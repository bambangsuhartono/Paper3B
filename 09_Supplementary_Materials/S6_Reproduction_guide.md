# S6. Reproduction guide

From the repository root, run `python reproduce.py`. Python 3.13.5 was used for the original suite; no external Python packages are required. The script reruns tests in a temporary folder without overwriting archived results and compares the regenerated CSVs with the archived files. Four negative robustness findings are expected to remain. A successful reproduction is not the same as all tests passing.

For manual inspection, open the calculation workbook, select Summary, and check the Combined data using COUNTIF/COUNTIFS. Pass rate = pass count divided by total count. Open Failures for observed defects. Do not interpret these as participant responses or effectiveness data.

# Performance benchmark

[Return to README](../README.md)

## Method

The original preoptimization snapshot used `adb shell dumpsys meminfo` and `adb shell dumpsys cpuinfo`. After final reboot acceptance and hardware checks, the final benchmark used a five-minute settling interval followed by three samples separated by approximately 62 seconds (60-second waits plus capture time). USB power remained connected. The display reported Awake / ON for every sample; these are screen-on idle samples, not standby samples.

The commands used also recorded `/proc/meminfo`, `/proc/swaps` and battery state. RAM values are the Android-reported `Free RAM` (including reclaimable caches) and `Used RAM` aggregates, not simply the kernel `MemFree` counter. Reported kB values are divided by 1024 to express MiB. CPU percentages are sampled `dumpsys cpuinfo` totals; they do not measure CPU throughput.

## Results

| Metric | Baseline snapshot | Final sample 1 | Final sample 2 | Final sample 3 |
|---|---:|---:|---:|---:|
| Free/reclaimable RAM (MiB) | 2470.71 | 2752.65 | 2752.33 | 2752.31 |
| Used RAM (MiB) | 1312.58 | 1077.89 | 1078.18 | 1078.29 |
| CPU (%) | 3.2 | 0.7 | 0.9 | 4.5 |
| Swap used (MiB) | 0 | 0 | 0 | 0 |

| Final statistic | Free/reclaimable RAM (MiB) | Used RAM (MiB) | CPU (%) |
|---|---:|---:|---:|
| Mean | 2752.43 | 1078.12 | 2.03 |
| Median | 2752.33 | 1078.18 | 0.90 |
| Range (max − min) | 0.33 | 0.40 | 3.80 pp |

Free/reclaimable RAM increased by 281.72 MiB (+11.40%) and used RAM decreased by 234.47 MiB (−17.86%), calculated from unrounded raw data. The final three-sample mean CPU reading was 1.17 percentage points below the baseline reading. Battery temperature was 27.8 °C and charge 100% throughout the final samples; this does not establish battery health or runtime.

## Reproduce the calculations

The sanitized measurements are in [`data/benchmark.csv`](../data/benchmark.csv). From the repository root, with Python 3 installed:

```sh
python scripts/summarize_benchmarks.py
```

The script uses only the Python standard library. It reads the CSV and prints statistics without connecting to a device or modifying any files.

## Interpretation

The final memory values were consistent across the short sampling window. The baseline was a single snapshot, with no matched display state, workload or repeated measurements. Uptime and caching also differ. Treat improvements as observed resource differences after the complete optimization, not controlled causal estimates or guaranteed speedups. Interim snapshots with higher available memory are deliberately not used as the final comparison. The animation adjustment changes transition duration rather than computational throughput.

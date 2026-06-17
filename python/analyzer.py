import pandas as pd
import matplotlib.pyplot as plt
import os

def analyze_benchmark(files):
    results = []
    plt.figure(figsize=(10, 6))

    print("[INFO] Starting metrics analysis...")

    for lang, file in files.items():
        if not os.path.exists(file):
            print(f"[WARNING]⚠️ File {file} not found. Skipping {lang.upper()}.")
            continue

        df = pd.read_csv(file)

        # Converting nanoseconds to microseconds
        latency_us = df['processing_time_ns'] / 1000

        stats = {
            "Language": lang.upper(),
            "Mean (µs)": latency_us.mean(),
            "Median (µs)": latency_us.median(),
            "P95 (µs)": latency_us.quantile(0.95),
            "P99 (µs)": latency_us.quantile(0.99),
            "Max (µs)": latency_us.max(),
            "Packets": len(df)
        }
        results.append(stats)

        plt.hist(latency_us, bins=100, alpha=0.5, label=f'Latency {lang.upper()}')

    if results:
        summary = pd.DataFrame(results)
        print("\n📊 BENCHMARK RESULTS (MICROSECONDS)")
        print("=" * 60)
        print(summary.to_string(index=False))
        print("=" * 60)

        plt.title("Latency Distribution: C++ vs Java (F1 25 Telemetry)")
        plt.xlabel("Processing Time (µs)")
        plt.ylabel("Packet Frequency")
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.savefig("benchmark_result.png")
        print("\n📈 Graph 'benchmark_result.png' generated successfully!")
    else:
        print("❌ No data found to analyze.")

if __name__ == "__main__":
    files_to_analyze = {
        "cpp": "logs/benchmark_cpp.csv",
        "java": "logs/benchmark_java.csv"
    }
    analyze_benchmark(files_to_analyze)
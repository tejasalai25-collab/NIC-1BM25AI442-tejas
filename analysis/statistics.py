import numpy as np

def summarize(results):
    summary = {}
    for name, values in results.items():
        x = np.asarray(values, dtype=float)
        summary[name] = {"mean": float(x.mean()), "median": float(np.median(x)),
                         "std": float(x.std(ddof=1)) if len(x)>1 else 0.0,
                         "best": float(x.min()), "worst": float(x.max())}
    try:
        from scipy.stats import mannwhitneyu
        names = list(results)
        if len(names) >= 2:
            test = mannwhitneyu(results[names[0]], results[names[1]], alternative="two-sided")
            summary["mann_whitney"] = {"U": float(test.statistic), "p_value": float(test.pvalue)}
    except (ImportError, ValueError):
        summary["mann_whitney"] = None
    return summary

import os
import csv
from collections import Counter
import math


def load_csv(file_path):
    data = []
    with open(file_path, 'r', encoding='utf-8') as file:
        csv_reader = csv.DictReader(file)
        for row in csv_reader:
            data.append(row)
    return data


def calc_mean(numbers):
    return sum(numbers) / len(numbers) if numbers else 0


def calc_median(numbers):
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2 if n % 2 == 0 else sorted_nums[mid]


def calculate_std(numbers):
    if len(numbers) < 2:
        return 0
    mean = calc_mean(numbers)
    variance = sum((x - mean) ** 2 for x in numbers) / (len(numbers) - 1)
    return math.sqrt(variance)


def calc_percentile(numbers, percentile):
    if not numbers:
        return 0
    sorted_nums = sorted(numbers)
    index = (percentile / 100) * (len(sorted_nums) - 1)
    lower = math.floor(index)
    upper = math.ceil(index)
    if lower == upper:
        return sorted_nums[lower]
    else:
        weight = index - lower
        return sorted_nums[lower] * (1 - weight) + sorted_nums[upper] * weight


def summary_table(data):
    print("="*80)
    print("🚀 MINI MANUAL EDA 🚀".center(80))
    print("="*80)
    
    numeric_cols = ['Age', 'Fare']
    
    # Numerical Analysis
    stats = {}
    for col in numeric_cols:
        values = [float(row[col]) for row in data if row.get(col) and row.get(col).strip()]
        if not values:
            continue
        stats[col] = {
            "Count": len(values),
            "Mean": calc_mean(values),
            "Std": calculate_std(values),
            "Min": min(values),
            "25%": calc_percentile(values, 25),
            "50%": calc_median(values),
            "75%": calc_percentile(values, 75),
            "Max": max(values)
        }
    
    print("\n📊 NUMERICAL ANALYSIS")
    print("-"*80)
    print(f"{'Statistic':<12} {'Age':>14} {'Fare':>12}")
    print("-"*80)
    
    stat_names = ["Count", "Mean", "Std", "Min", "25%", "50%", "75%", "Max"]
    
    for stat in stat_names:
        row = f"{stat:<12} :"
        for col in numeric_cols:
            value = stats[col][stat]
            if stat == "Count":
                row += f" {value:12,.0f}"
            else:
                row += f" {value:12.2f}"
        print(row)
    
    print("-"*80)

    # Categorical Analysis - Improved Spacing
    print("\n📊 CATEGORICAL ANALYSIS")
    print("-"*80)
    
    cat_cols = ['Survived', 'Pclass', 'Sex', 'Embarked']
    for col in cat_cols:
        values = [row.get(col) for row in data if row.get(col) and row.get(col).strip()]
        if not values:
            continue
        freq = Counter(values)
        print(f"{col} Distribution:")
        for value, count in freq.most_common():
            percentage = count / len(values) * 100
            print(f"  {value:>10} : {count:6,} ({percentage:5.1f}%)")
        print("-"*80)


if __name__ == "__main__":
    file_path = "data\\titanic.csv"
    
    if not os.path.exists(file_path):
        print("❌ Dataset not found!")
        print("Download via link: https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")
    else:
        print("\nLoading dataset...")
        data = load_csv(file_path)
        print(f"✅ Loaded {len(data)} rows successfully!\n")
        summary_table(data)
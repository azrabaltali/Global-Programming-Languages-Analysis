import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# -----------------------------
# DOSYA YOLLARI
# -----------------------------

DATA_PATH = "../data/global_programming_languages_dataset_2020_2026.csv"

OUTPUT_DIR = Path("../outputs")
FIGURES_DIR = OUTPUT_DIR / "figures"
RESULTS_DIR = OUTPUT_DIR / "results"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


# -----------------------------
# VERİYİ OKUMA
# -----------------------------

df = pd.read_csv(DATA_PATH)


# -----------------------------
# VERİYİ TANIMA
# -----------------------------

print("Dataset shape:")
print(df.shape)

print("\nDataset columns:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())


# -----------------------------
# 1. PROGRAMLAMA DİLLERİ
# -----------------------------

print("\nProgramming languages:")
print(df["language"].unique())

print("\nNumber of programming languages:")
print(df["language"].nunique())


# -----------------------------
# 2. YILLAR
# -----------------------------

print("\nYears:")
print(df["year"].unique())

print("\nNumber of records per year:")
print(df["year"].value_counts().sort_index())


# -----------------------------
# 3. GENEL İSTATİSTİKLER
# -----------------------------

print("\nDescriptive statistics:")
print(df.describe())


# -----------------------------
# 4. DEMAND SCORE ANALİZİ
# -----------------------------

language_demand = (
    df.groupby("language", as_index=False)["demand_score"]
    .mean()
    .sort_values("demand_score", ascending=False)
)

print("\nTop programming languages by demand:")
print(language_demand.head(10))


# Sonuçları CSV olarak kaydet
language_demand.to_csv(
    RESULTS_DIR / "average_demand_by_language.csv",
    index=False
)


# Grafik
top10_demand = language_demand.head(10)

plt.figure(figsize=(10, 6))

plt.bar(
    top10_demand["language"],
    top10_demand["demand_score"]
)

plt.title("Top 10 Programming Languages by Demand Score")
plt.xlabel("Programming Language")
plt.ylabel("Average Demand Score")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(
    FIGURES_DIR / "top_10_demand_languages.png",
    dpi=150
)

plt.close()


# -----------------------------
# 5. ORTALAMA MAAŞ ANALİZİ
# -----------------------------

language_salary = (
    df.groupby("language", as_index=False)["average_salary_usd"]
    .mean()
    .sort_values("average_salary_usd", ascending=False)
)

print("\nTop programming languages by average salary:")
print(language_salary.head(10))


language_salary.to_csv(
    RESULTS_DIR / "average_salary_by_language.csv",
    index=False
)


# -----------------------------
# 6. AI POPULARITY ANALİZİ
# -----------------------------

language_ai = (
    df.groupby("language", as_index=False)["ai_popularity_score"]
    .mean()
    .sort_values("ai_popularity_score", ascending=False)
)

print("\nTop programming languages for AI:")
print(language_ai.head(10))


language_ai.to_csv(
    RESULTS_DIR / "average_ai_popularity_by_language.csv",
    index=False
)


# AI grafiği

top10_ai = language_ai.head(10)

plt.figure(figsize=(10, 6))

plt.bar(
    top10_ai["language"],
    top10_ai["ai_popularity_score"]
)

plt.title("Top 10 Programming Languages by AI Popularity")
plt.xlabel("Programming Language")
plt.ylabel("AI Popularity Score")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(
    FIGURES_DIR / "top_10_ai_languages.png",
    dpi=150
)

plt.close()


# -----------------------------
# 7. PYTHON ANALİZİ
# -----------------------------

python_data = (
    df[df["language"].str.lower() == "python"]
    .sort_values("year")
)

print("\nPython data:")
print(python_data)


# Python sonuçlarını kaydet

python_data.to_csv(
    RESULTS_DIR / "python_yearly_data.csv",
    index=False
)


# -----------------------------
# 8. PYTHON DEMAND TRENDİ
# -----------------------------

if not python_data.empty:

    plt.figure(figsize=(10, 6))

    plt.plot(
        python_data["year"],
        python_data["demand_score"],
        marker="o"
    )

    plt.title("Python Demand Score (2020–2026)")
    plt.xlabel("Year")
    plt.ylabel("Demand Score")

    plt.grid(True, alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "python_demand_trend.png",
        dpi=150
    )

    plt.close()


# -----------------------------
# 9. PYTHON AI TRENDİ
# -----------------------------

if not python_data.empty:

    plt.figure(figsize=(10, 6))

    plt.plot(
        python_data["year"],
        python_data["ai_popularity_score"],
        marker="o"
    )

    plt.title("Python AI Popularity Score (2020–2026)")
    plt.xlabel("Year")
    plt.ylabel("AI Popularity Score")

    plt.grid(True, alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "python_ai_trend.png",
        dpi=150
    )

    plt.close()


# -----------------------------
# 10. KULLANIM ALANLARI
# -----------------------------

usage_columns = [
    "ai_popularity_score",
    "web_development_score",
    "data_science_score",
    "mobile_score",
    "game_dev_score",
    "embedded_score"
]

usage_means = (
    df[usage_columns]
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage scores by technology area:")
print(usage_means)


usage_result = usage_means.reset_index()

usage_result.columns = [
    "technology_area",
    "average_score"
]


usage_result.to_csv(
    RESULTS_DIR / "average_usage_area_scores.csv",
    index=False
)


# -----------------------------
# 11. PROJE TAMAMLANDI
# -----------------------------

print("\n--------------------------------")
print("Analysis completed successfully!")
print("--------------------------------")

print("\nFigures saved to:")
print(FIGURES_DIR.resolve())

print("\nResults saved to:")
print(RESULTS_DIR.resolve())
# Exploratory Data Analysis (EDA)
#Mantığımız:

#"Bu veri setinin içinde tam olarak ne var?"
#"Veriler düzgün mü?"
#"Hangi sütunları kullanabiliriz?"
#"Sonra hangi soruları araştırabiliriz?"
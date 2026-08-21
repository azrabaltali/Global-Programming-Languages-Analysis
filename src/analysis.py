import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# Dataset yolu
DATA_PATH = "../data/global_programming_languages_dataset_2020_2026.csv"

# Grafiklerin kaydedileceği klasör
OUTPUT_DIR = Path("../outputs/figures")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# Dataset'i oku
df = pd.read_csv(DATA_PATH)


# Kullanıcıdan programlama dili al
language_input = input("Bir programlama dili girin: ").strip()


# Kullanıcının yazdığı dili dataset içerisinde ara
language_data = df[
    df["language"].str.lower() == language_input.lower()
]


# Dil bulunamadıysa
if language_data.empty:

    print(f"\n'{language_input}' dataset içerisinde bulunamadı.")
    print("\nMevcut diller:")

    print(df["language"].unique())

else:

    # Dataset'teki gerçek dil adını al
    language_name = language_data["language"].iloc[0]

    print(f"\n{language_name} için analiz hazırlanıyor...")


    # Dil için klasör oluştur
    language_folder = OUTPUT_DIR / language_name
    language_folder.mkdir(parents=True, exist_ok=True)


    # --------------------------------
    # 1. Demand Score
    # --------------------------------

    plt.figure(figsize=(10, 6))

    plt.plot(
        language_data["year"],
        language_data["demand_score"],
        marker="o"
    )

    plt.title(f"{language_name} - Demand Score")
    plt.xlabel("Year")
    plt.ylabel("Demand Score")

    plt.grid(True, alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        language_folder / "demand_score.png"
    )

    plt.close()


    # --------------------------------
    # 2. AI Popularity
    # --------------------------------

    plt.figure(figsize=(10, 6))

    plt.plot(
        language_data["year"],
        language_data["ai_popularity_score"],
        marker="o"
    )

    plt.title(f"{language_name} - AI Popularity Score")
    plt.xlabel("Year")
    plt.ylabel("AI Popularity Score")

    plt.grid(True, alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        language_folder / "ai_popularity.png"
    )

    plt.close()


    # --------------------------------
    # 3. GitHub Stars
    # --------------------------------

    plt.figure(figsize=(10, 6))

    plt.plot(
        language_data["year"],
        language_data["github_stars"],
        marker="o"
    )

    plt.title(f"{language_name} - GitHub Stars")
    plt.xlabel("Year")
    plt.ylabel("GitHub Stars")

    plt.grid(True, alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        language_folder / "github_stars.png"
    )

    plt.close()


    # --------------------------------
    # 4. Average Salary
    # --------------------------------

    plt.figure(figsize=(10, 6))

    plt.plot(
        language_data["year"],
        language_data["average_salary_usd"],
        marker="o"
    )

    plt.title(f"{language_name} - Average Salary")
    plt.xlabel("Year")
    plt.ylabel("Average Salary (USD)")

    plt.grid(True, alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        language_folder / "average_salary.png"
    )

    plt.close()


    # --------------------------------
    # 5. Technology Areas
    # --------------------------------

    technology_columns = [
        "ai_popularity_score",
        "web_development_score",
        "data_science_score",
        "mobile_score",
        "game_dev_score",
        "embedded_score"
    ]

    technology_scores = language_data[
        technology_columns
    ].mean()

    plt.figure(figsize=(10, 6))

    plt.bar(
        technology_scores.index,
        technology_scores.values
    )

    plt.title(f"{language_name} - Technology Areas")
    plt.xlabel("Technology Area")
    plt.ylabel("Average Score")

    plt.xticks(
        rotation=45,
        ha="right"
    )

    plt.tight_layout()

    plt.savefig(
        language_folder / "technology_areas.png"
    )

    plt.close()


    print("\nAnaliz tamamlandı!")
    print(f"Grafikler şu klasöre kaydedildi:")
    print(language_folder.resolve())
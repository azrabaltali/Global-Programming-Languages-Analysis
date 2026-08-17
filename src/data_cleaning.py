import pandas as pd

DATA_PATH = "../data/global_programming_languages_dataset_2020_2026.csv"


def load_data():
    """CSV dosyasını okur."""
    return pd.read_csv(DATA_PATH)


def clean_data(df):
    """Temel veri temizleme işlemlerini yapar."""
    df = df.copy()

    # Tekrarlanan satırları kaldır
    df = df.drop_duplicates()

    # Temel sütunlarda eksik veri olan satırları kaldır
    df = df.dropna(subset=["language", "year"])

    return df


if __name__ == "__main__":
    df = load_data()
    df = clean_data(df)

    print("Temizleme tamamlandı.")
    print("Satır sayısı:", len(df))
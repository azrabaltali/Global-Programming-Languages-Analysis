import matplotlib.pyplot as plt


def show_histogram(df, column, title):
    """
    Bir sütunun dağılımını histogram olarak gösterir.
    """

    plt.figure(figsize=(10, 6))

    plt.hist(
        df[column].dropna(),
        bins=15
    )

    plt.title(title)
    plt.xlabel(column)
    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.show()


def show_bar_chart(df, x_column, y_column, title):
    """
    Basit bar grafik oluşturur.
    """

    plt.figure(figsize=(10, 6))

    plt.bar(
        df[x_column],
        df[y_column]
    )

    plt.title(title)
    plt.xlabel(x_column)
    plt.ylabel(y_column)

    plt.xticks(
        rotation=45,
        ha="right"
    )

    plt.tight_layout()

    plt.show()
import pandas as pd
import matplotlib.pyplot as plt


def wczytaj_dane(sciezka):
    """Wczytuje dane z pliku CSV bez usuwania wierszy."""
    return pd.read_csv(sciezka)


def rysuj_wykres(df, plik_wyjsciowy):
    """Rysuje wykres HR w czasie i zapisuje go do pliku PNG."""
    plt.figure(figsize=(10, 5))
    plt.plot(df["czas (s)"], df["HR (bpm)"], marker="o", linestyle="-")
    plt.xlabel("Czas (s)")
    plt.ylabel("HR (bpm)")
    plt.title("Sygnal tetna (HR) w czasie")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(plik_wyjsciowy)
    plt.close()
    return plik_wyjsciowy
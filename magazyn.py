%%writefile magazyn.py
import pandas as pd
import random

def generuj_towary(seed=42):
    """
    Generuje początkową listę 8 przykładowych towarów dla magazynu części samochodowych.
    Używa seedu dla powtarzalności wyników.
    """
    rnd = random.Random(seed)
    nazwy_towarow = [
        "Klocki hamulcowe",
        "Tarcze hamulcowe",
        "Filtry oleju",
        "Filtry powietrza",
        "Świece zapłonowe",
        "Amortyzatory",
        "Paski rozrządu",
        "Akumulatory"
    ]
    
    # Losujemy początkowy stan dla każdego towaru (od 5 do 50 sztuk)
    dane = []
    for towar in nazwy_towarow:
        ilosc = rnd.randint(5, 50)
        dane.append({"nazwa": towar, "liczba": ilosc})
        
    return pd.DataFrame(dane)

def przyjecie(df, nazwa, n):
    """
    Przyjmuje towar do magazynu. Zwraca nową kopię DataFrame.
    """
    if n <= 0:
        raise ValueError("Ilość przyjmowanego towaru musi być większa od zera.")
        
    df_kopia = df.copy()
    nazwa_szukana = nazwa.strip()
    
    # Sprawdzamy czy towar już istnieje w bazie (ignorując wielkość liter)
    maska = df_kopia["nazwa"].str.lower() == nazwa_szukana.lower()
    
    if maska.any():
        # Aktualizujemy istniejący towar
        indeks = df_kopia[maska].index[0]
        obecna_ilosc = df_kopia.at[indeks, "liczba"]
        df_kopia.at[indeks, "liczba"] = obecna_ilosc + n
    else:
        # Dodajemy nowy wiersz za pomocą pd.concat zgodnie z wymaganiami
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_szukana, "liczba": n}])
        df_kopia = pd.concat([df_kopia, nowy_wiersz], ignore_index=True)
        
    return df_kopia

def wydanie(df, nazwa, n):
    """
    Wydaje towar z magazynu. Zwraca nową kopię DataFrame.
    Zgłasza ValueError w przypadku braku towaru lub zbyt małej ilości.
    """
    if n <= 0:
        raise ValueError("Ilość wydawanego towaru musi być większa od zera.")
        
    df_kopia = df.copy()
    nazwa_szukana = nazwa.strip()
    
    maska = df_kopia["nazwa"].str.lower() == nazwa_szukana.lower()
    
    if not maska.any():
        raise ValueError(f"Błąd: Towar '{nazwa_szukana}' nie istnieje w magazynie.")
        
    indeks = df_kopia[maska].index[0]
    obecna_ilosc = df_kopia.at[indeks, "liczba"]
    
    if obecna_ilosc < n:
        raise ValueError(f"Błąd: Niewystarczająca ilość towaru '{nazwa_szukana}' w magazynie. Dostępne: {obecna_ilosc}, żądane: {n}.")
        
    df_kopia.at[indeks, "liczba"] = obecna_ilosc - n
    return df_kopia

def pobierz_statystyki(df):
    """
    Dodatkowa funkcja analityczna (wymóg 6):
    Oblicza sumaryczną liczbę wszystkich sztuk oraz liczbę unikalnych pozycji w magazynie.
    """
    total_sztuk = int(df["liczba"].sum())
    unikalne_pozycje = int(df["nazwa"].nunique())
    return total_sztuk, unikalne_pozycje

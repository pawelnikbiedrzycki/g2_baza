import pandas as pd
import random

def generuj_towary(seed=42):
    """
    Generuje początkową listę 8 przykładowych towarów z losowymi ilościami i cenami jednostkowymi.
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
    
    dane = []
    for towar in nazwy_towarow:
        ilosc = rnd.randint(5, 50)
        # Losowa cena od 10 do 350 zł, zaokrąglona do 2 miejsc po przecinku
        cena = round(rnd.uniform(10.0, 350.0), 2)
        dane.append({"nazwa": towar, "liczba": ilosc, "cena": cena})
        
    return pd.DataFrame(dane)

def przyjecie(df, nazwa, n, cena=None):
    """
    Przyjmuje towar do magazynu. Zwraca nową kopię DataFrame.
    Jeśli towar istnieje, opcjonalnie aktualizuje jego cenę. Jeśli jest nowy, cena jest wymagana.
    """
    if n <= 0:
        raise ValueError("Ilość przyjmowanego towaru musi być większa od zera.")
        
    df_kopia = df.copy()
    nazwa_szukana = nazwa.strip()
    
    maska = df_kopia["nazwa"].str.lower() == nazwa_szukana.lower()
    
    if maska.any():
        indeks = df_kopia[maska].index[0]
        obecna_ilosc = df_kopia.at[indeks, "liczba"]
        df_kopia.at[indeks, "liczba"] = obecna_ilosc + n
        if cena is not None and cena > 0:
            df_kopia.at[indeks, "cena"] = cena
    else:
        if cena is None or cena <= 0:
            raise ValueError("Dla nowego towaru należy podać poprawną cenę jednostkową.")
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_szukana, "liczba": n, "cena": round(cena, 2)}])
        df_kopia = pd.concat([df_kopia, nowy_wiersz], ignore_index=True)
        
    return df_kopia

def wydanie(df, nazwa, n):
    """
    Wydaje towar z magazynu. Zwraca nową kopię DataFrame.
    Jeśli stan towaru po wydaniu wynosi 0, towar jest usuwany z listy.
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
        
    nowa_ilosc = obecna_ilosc - n
    if nowa_ilosc == 0:
        # Usuwamy wiersz, jeśli ilość spadła do 0
        df_kopia = df_kopia.drop(indeks).reset_index(drop=True)
    else:
        df_kopia.at[indeks, "liczba"] = nowa_ilosc
        
    return df_kopia

def pobierz_statystyki(df):
    """
    Oblicza sumę sztuk, liczbę unikalnych pozycji oraz całkowitą wartość finansową magazynu.
    """
    total_sztuk = int(df["liczba"].sum())
    unikalne_pozycje = int(df["nazwa"].nunique())
    calkowita_wartosc = round(float((df["liczba"] * df["cena"]).sum()), 2)
    return total_sztuk, unikalne_pozycje, calkowita_wartosc

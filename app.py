import streamlit as st
import pandas as pd
import magazyn

st.set_page_config(page_title="System WMS - Zarządzanie Magazynem", layout="centered")

st.title("📦 System WMS - Kontrola Magazynu (Etap 1)")
st.write("Aplikacja demonstracyjna dla magazynu części samochodowych z cenami towarów.")

# Inicjalizacja stanu sesji
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

# Formularz operacji magazynowych
st.subheader("📥/📤 Panel Operacji")
with st.form(key="formularz_operacji"):
    typ_operacji = st.selectbox("Wybierz rodzaj operacji:", ["Przyjęcie", "Wydanie"])
    nazwa_towaru = st.text_input("Nazwa towaru:", placeholder="np. Filtry oleju").strip()
    ilosc_towaru = st.number_input("Ilość (sztuki):", min_value=1, value=1, step=1)
    
    # Warunkowe wyświetlanie ceny jednostkowej - tylko dla Przyjęcia
    cena_towaru = 0.0
    if typ_operacji == "Przyjęcie":
        st.write("*Opcjonalne / Wymagane tylko dla nowego towaru przy przyjęciu:*")
        cena_towaru = st.number_input("Cena jednostkowa (zł):", min_value=0.0, value=0.0, step=0.50, format="%.2f")
    
    submit_button = st.form_submit_button(label="Zatwierdź")

# Obsługa formularza
if submit_button:
    if not nazwa_towaru:
        st.error("Nazwa towaru nie może być pusta!")
    else:
        try:
            if typ_operacji == "Przyjęcie":
                cena_opt = cena_towaru if cena_towaru > 0 else None
                nowy_stan = magazyn.przyjecie(st.session_state["towary"], nazwa_towaru, ilosc_towaru, cena_opt)
                st.session_state["towary"] = nowy_stan
                st.success(f"Pomyślnie przyjęto {ilosc_towaru} szt. towaru: '{nazwa_towaru}'.")
            elif typ_operacji == "Wydanie":
                nowy_stan = magazyn.wydanie(st.session_state["towary"], nazwa_towaru, ilosc_towaru)
                st.session_state["towary"] = nowy_stan
                st.success(f"Pomyślnie wydano {ilosc_towaru} szt. towaru: '{nazwa_towaru}'.")
        except ValueError as e:
            st.error(str(e))

# Statystyki i całkowita wartość magazynu
st.subheader("📊 Statystyki magazynowe")
total_sztuk, unikalne, calkowita_wartosc = magazyn.pobierz_statystyki(st.session_state["towary"])

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Suma wszystkich sztuk", f"{total_sztuk} szt.")
with col2:
    st.metric("Unikalne asortymenty", f"{unikalne} pozycji")
with col3:
    st.metric("Łączna wartość magazynu", f"{calkowita_wartosc:,.2f} zł")

# Prezentacja aktualnego stanu magazynowego z kolumną ceny
st.subheader("📋 Aktualny stan asortymentu")
df_wyswietlany = st.session_state["towary"].copy()
if not df_wyswietlany.empty:
    # Dodanie pomocniczej kolumny na łączną wartość danej pozycji
    df_wyswietlany["wartość łącznie"] = (df_wyswietlany["liczba"] * df_wyswietlany["cena"]).round(2)

st.dataframe(df_wyswietlany, use_container_width=True)

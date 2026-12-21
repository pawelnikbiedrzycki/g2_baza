%%writefile app.py
import streamlit as st
import pandas as pd
import magazyn

st.set_page_config(page_title="System WMS - Zarządzanie Magazynem", layout="centered")

st.title("📦 System WMS - Kontrola Magazynu (Etap 1)")
st.write("Aplikacja demonstracyjna dla magazynu części samochodowych (dane w pamięci RAM).")

# Inicjalizacja stanu sesji (wymóg 5)
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

# Formularz operacji magazynowych
st.subheader("📥/📤 Panel Operacji")
with st.form(key="formularz_operacji"):
    typ_operacji = st.selectbox("Wybierz rodzaj operacji:", ["Przyjęcie", "Wydanie"])
    nazwa_towaru = st.text_input("Nazwa towaru:", placeholder="np. Filtry oleju").strip()
    ilosc_towaru = st.number_input("Ilość (sztuki):", min_value=1, value=1, step=1)
    
    submit_button = st.form_submit_button(label="Zatwierdź")

# Obsługa zdarzenia po zatwierdzeniu formularza
if submit_button:
    if not nazwa_towaru:
        st.error("Nazwa towaru nie może być pusta!")
    else:
        try:
            if typ_operacji == "Przyjęcie":
                nowy_stan = magazyn.przyjecie(st.session_state["towary"], nazwa_towaru, ilosc_towaru)
                st.session_state["towary"] = nowy_stan
                st.success(f"Pomyślnie przyjęto {ilosc_towaru} szt. towaru: '{nazwa_towaru}'.")
            elif typ_operacji == "Wydanie":
                nowy_stan = magazyn.wydanie(st.session_state["towary"], nazwa_towaru, ilosc_towaru)
                st.session_state["towary"] = nowy_stan
                st.success(f"Pomyślnie wydano {ilosc_towaru} szt. towaru: '{nazwa_towaru}'.")
        except ValueError as e:
            # Wyświetlenie błędów biznesowych z logiki magazynowej (wymóg 5)
            st.error(str(e))

# Dodatkowa sekcja statystyk podsumowujących (wymóg 6)
st.subheader("📊 Statystyki magazynowe")
total_sztuk, unikalne = magazyn.pobierz_statystyki(st.session_state["towary"])
col1, col2 = st.columns(2)
with col1:
    st.metric("Suma wszystkich sztuk", f"{total_sztuk} szt.")
with col2:
    st.metric("Unikalne asortymenty", f"{unikalne} pozycji")

# Prezentacja aktualnego stanu magazynowego
st.subheader("📋 Aktualny stan asortymentu")
st.dataframe(st.session_state["towary"], use_container_width=True)

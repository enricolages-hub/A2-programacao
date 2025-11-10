import streamlit as st
import feedparser
import pandas as pd
from urllib.parse import quote_plus

st.set_page_config(page_title="A2 – Rastreador de Notícias Jurídicas", layout="wide")

st.title("📰 Rastreador de Notícias Jurídicas")

tema = st.text_input("Tema jurídico (ex.: CVM, BACEN, governança corporativa, M&A):")

def buscar_noticias(tema):
    query = quote_plus(tema)
    url = f"https://news.google.com/rss/search?q={query}&hl=pt-BR&gl=BR&ceid=BR:pt-419"
    feed = feedparser.parse(url)

    dados = []
    for entry in feed.entries:
        dados.append({
            "Título": entry.title,
            "Link": entry.link,
            "Publicado": entry.published if "published" in entry else "N/D",
            "Fonte": entry.source.title if "source" in entry else "N/D",
        })
    return pd.DataFrame(dados)

if st.button("Buscar notícias"):
    if not tema:
        st.warning("Digite um tema jurídico.")
    else:
        df = buscar_noticias(tema)
        st.success(f"{len(df)} notícias encontradas.")
        st.dataframe(df)



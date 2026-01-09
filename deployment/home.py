import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px


st.set_page_config(page_title='Prediksi Risiko Kredit Pada Debitur', layout='wide', initial_sidebar_state='expanded')

def run():


    # Membuat Sub Header
    st.subheader('Prediksi Risiko Kredit Pada Debitur')

    # Menambahkan Deskripsi
    st.write('Dashboard ini dibuat untuk final project saya sebagai Data Scientist Intern di ID/X Partners. Fokus utama proyek ini adalah membangun model prediksi risiko kredit menggunakan dataset yang disediakan oleh perusahaan tersebut. Dataset ini mencakup informasi tentang pinjaman. Tujuan akhirnya adalah menyediakan solusi teknologi yang dapat membantu perusahaan dalam mengambil keputusan yang lebih baik terkait dengan penilaian risiko kredit.')

    # Membuat pembatas
    st.markdown('---')


    st.write('Created by: [Dwi Putra Satria Utama](https://www.linkedin.com/in/dwiputra3500/)')

if __name__ == '__main__':
    run()
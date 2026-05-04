import streamlit as st
import pandas as pd
import pickle
from scipy.sparse import csr_matrix

st.set_page_config(page_title='🎶 Find new music', page_icon='🎶', layout='centered')

@st.cache_resource
def cargar_modelo():
    with open('modelo/modelo_als_recomendaciones.pkl', 'rb') as f:
        modelo_recomendaciones = pickle.load(f)
    with open('modelo/matriz_usuario_artista.pkl', 'rb') as f:
        matriz_usuario_artista = pickle.load(f)
    with open('modelo/datos_modelo.pkl', 'rb') as f:
        datos_modelo = pickle.load(f)
    return modelo_recomendaciones, matriz_usuario_artista, datos_modelo

modelo, matriz, datos = cargar_modelo()

usuario_a_id = datos['usuario_a_id']
id_a_artista = datos['id_a_artista']

#___
@st.cache_data
def cargar_datos():
    df = pd.read_csv('data/lastfm_data(clean).csv')
    return df
df = cargar_datos()

st.title('🎶Encuentra nueva música')
st.markdown('Sistema de recomendacion de música basado en lo que escuchas')
st.divider()

usuario = st.selectbox('Selecciona tu usuario', options=usuario_a_id.keys())

if st.button('🎧Recomendar Música'):
    col1, col2, = st.columns(2)
    
    with col1:
        st.subheader('🎤Tus artistas más escuchados')
        top_artistas = (
            df[df['Username'] == usuario]
            .groupby('Artist')
            .size()
            .reset_index(name='Reproducciones')
            .sort_values('Reproducciones', ascending=False)
            .head(10)
            .reset_index(drop=True)
        )
        top_artistas.index += 1
        st.dataframe(top_artistas, use_container_width=True)
    
    with col2:
        st.subheader('✨Nuestras recomendaciones\n')
        user_id = usuario_a_id[usuario]
        historial = csr_matrix(matriz[user_id])
        
        ids, scores = modelo.recommend(user_id, historial, N=10, filter_already_liked_items=True)
        recomendaciones = pd.DataFrame({'Artista' : [id_a_artista[i] for i in ids],
                                        'Scores' : scores.round(4)  
        })
        recomendaciones.index += 1
        st.dataframe(recomendaciones, use_container_width=True)
        
        st.divider()
        st.caption('Modelo: Implicit ALS | Dataset: last.fm')
        
import streamlit as st
import Funciones as fun

st.title("aplicacion de funciones")

capital= st.number_input("Ingrese el capital:",100,1000000,1000)
tiempo= st.number_input("Ingrese el tiempo:", value=12)
tasa= st.number_input("Ingrese la tasa de interes anual (en %):")      

interes = fun.interes_simple(capital_inicial=capital, tiempo_meses=tiempo, tasa_interes= tasa)
st.write("El interés simple es:",int(interes))


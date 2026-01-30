import streamlit as st

st.title("Formulario registro estudiantil ip-2026")
nombre = st.text_input("Ingrese nombre completo")
edad = st.number_input("Ingrese edad", min_value=0,max_value=80)
carrera = st.selectbox("Ingrese carrera", ["Ingeniería en Sistemas", "Ingeniería en Computación", "Ingeniería en Electrónica"])
comentario = st.text_area("comentario adicional")


if st.button("Enviar"):
    st.write("###datos registrados")
    st.write(f"**Nombre:** {nombre}")   
    st.write(f"**Edad:** {edad}")
    st.write(f"**Carrera:** {carrera}")
    st.write(f"**Comentario adicional:** {comentario}") 
    st.success("¡Registro exitoso!")
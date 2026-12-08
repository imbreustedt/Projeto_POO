import streamlit as st
import base64
from service import Service
import time

class AbrirContaUI:
    def main():
        st.header("Abrir Conta no Sistema")
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o fone")
        senha = st.text_input("Informe a senha", type="password")
        arquivo_foto = st.file_uploader("Foto de perfil (opcional)", type=["png", "jpg", "jpeg"])

        if st.button("Inserir"):
            try:
                foto = base64.b64encode(arquivo_foto.getvalue()).decode("utf-8") if arquivo_foto else ""
                Service.cliente_inserir(nome, email, fone, senha, foto)
                st.success("Conta criada com sucesso")
            except ValueError as erro:
                st.error(erro)
            else:
                time.sleep(2)
                st.rerun()
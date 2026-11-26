import streamlit as st
import base64
import time
from service import Service

class PerfilProfissionalUI:
    def profissional_main():
        st.header("Meus Dados")
        op = Service.profissional_listar_id(st.session_state["usuario_id"])
        if op.get_foto():
            st.image(base64.b64decode(op.get_foto()), width=150, caption="Minha foto")
        else:
            st.info("Nenhuma foto de perfil cadastrada.")

        nome = st.text_input("Informe o novo nome", op.get_nome())
        email = st.text_input("Informe o novo e-mail", op.get_email())
        especialidade = st.text_input("Informe a nova especialidade", op.get_especialidade())
        senha = st.text_input("Informe a nova senha", op.get_senha(), type="password")
        arquivo_foto = st.file_uploader("Alterar foto de perfil", type=["png", "jpg", "jpeg"])

        if st.button("Atualizar"):
            try:
                id = op.get_id()
                foto = base64.b64encode(arquivo_foto.getvalue()).decode("utf-8") if arquivo_foto else op.get_foto()
                Service.profissional_atualizar(id, nome, email, especialidade, senha, foto)
                st.session_state["usuario_nome"] = nome
                st.success("Profissional atualizado com sucesso")
            except ValueError as erro:
                st.error(erro)
            time.sleep(2)
            st.rerun()
import streamlit as st
import pandas as pd
import base64
import time
from service import Service

class ManterProfissionalUI:
    def main():
        st.subheader("Cadastro de profissionais")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterProfissionalUI.listar()
        with tab2: ManterProfissionalUI.inserir()
        with tab3: ManterProfissionalUI.atualizar()
        with tab4: ManterProfissionalUI.excluir()
    def listar():
        profissionais = Service.profissional_listar()
        if len(profissionais) == 0: st.write("Nenhum profissional cadastrado")
        else:
            list_dic = []
            for obj in profissionais:
                list_dic.append({"id": obj.get_id(), "nome": obj.get_nome(), "email": obj.get_email(), "especialidade": obj.get_especialidade(), "foto": "Sim" if obj.get_foto() else "Não"})
            df = pd.DataFrame(list_dic)
            st.dataframe(df)
    def inserir():
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        especialidade = st.text_input("Informe a especialidade")
        senha = st.text_input("Informe a senha", type="password")
        arquivo_foto = st.file_uploader("Foto do profissional (opcional)", type=["png", "jpg", "jpeg"], key="foto_prof_ins")
        if st.button("Inserir"):
            try:
                foto = base64.b64encode(arquivo_foto.getvalue()).decode("utf-8") if arquivo_foto else ""
                Service.profissional_inserir(nome, email, especialidade, senha, foto)
                st.success("Profissional inserido com sucesso")
            except ValueError as erro:
                st.error(erro)
            time.sleep(2)
            st.rerun()
    def atualizar():
        profissionais = Service.profissional_listar()
        if len(profissionais) == 0: st.write("Nenhum Profissional cadastrado")
        else: 
            op = st.selectbox("Atualização de profissionais", profissionais)
            if op.get_foto():
                st.image(base64.b64decode(op.get_foto()), width=120, caption="Foto atual")
            nome = st.text_input("Novo nome", op.get_nome())
            email = st.text_input("Novo e-mail", op.get_email())
            especialidade = st.text_input("Nova especialidade", op.get_especialidade())
            senha = st.text_input("Nova senha", op.get_senha(), type="password")
            arquivo_foto = st.file_uploader("Alterar foto", type=["png", "jpg", "jpeg"], key="foto_prof_atu")
            if st.button("Atualizar"):
                try:
                    foto = base64.b64encode(arquivo_foto.getvalue()).decode("utf-8") if arquivo_foto else op.get_foto()
                    id = op.get_id()
                    Service.profissional_atualizar(id, nome, email, especialidade, senha, foto)
                    st.success("Profissional atualizado com sucesso")
                except ValueError as erro:
                    st.error(erro)
                time.sleep(2)
                st.rerun()
    def excluir():
        profissionais = Service.profissional_listar()
        if len(profissionais) == 0: st.write("Nenhum profissional cadastrado")
        else: 
            op = st.selectbox("Exclusão de profissionais", profissionais)
            if st.button("Excluir"):
                try:
                    id = op.get_id()
                    Service.profissional_excluir(id)
                    st.success("Profissional excluído com sucesso")
                except ValueError as erro:
                    st.error(erro)
                time.sleep(2)
                st.rerun()
import streamlit as st
from service import Service

class HistoricoPacienteUI:
    def main():
        st.header("Histórico Clínico do Paciente")
        clientes = [c for c in Service.cliente_listar() if c.get_email() != "admin"]
        if len(clientes) == 0:
            st.write("Nenhum cliente cadastrado.")
            return

        cliente = st.selectbox("Selecione o paciente", clientes)
        historico = Service.historico_paciente(cliente.get_id())

        if len(historico) == 0:
            st.info("Este paciente ainda não possui atendimentos registrados.")
        else:
            st.write(f"**Total de atendimentos encontrados:** {len(historico)}")
            for item in historico:
                a = item["atendimento"]
                data_str = a.get_data().strftime("%d/%m/%Y %H:%M")
                titulo = f"{data_str} — {item['servico']} (Prof. {item['profissional']})"
                with st.expander(titulo, expanded=True):
                    st.write(f"**Queixa principal:** {a.get_queixa_principal()}")
                    st.write(f"**Histórico de saúde:** {a.get_historico_saude()}")
                    st.write(f"**Avaliação clínica:** {a.get_avaliacao()}")
                    st.write(f"**Prescrição:** {a.get_prescricao()}")
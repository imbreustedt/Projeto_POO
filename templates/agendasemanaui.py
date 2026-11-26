import streamlit as st
import pandas as pd
from service import Service

class AgendaSemanaUI:
    def main():
        st.header("Agenda da Semana (Próximos 7 dias)")
        horarios = Service.agenda_semana()
        if len(horarios) == 0:
            st.write("Nenhum horário agendado para os próximos 7 dias.")
        else:
            dados = []
            for h in horarios:
                cliente = Service.cliente_listar_id(h.get_id_cliente())
                servico = Service.servico_listar_id(h.get_id_servico())
                profissional = Service.profissional_listar_id(h.get_id_profissional())
                dados.append({
                    "id": h.get_id(),
                    "data e hora": h.get_data().strftime("%d/%m/%Y %H:%M"),
                    "cliente": cliente.get_nome() if cliente else "",
                    "serviço": servico.get_descricao() if servico else "",
                    "profissional": profissional.get_nome() if profissional else ""
                })
            df = pd.DataFrame(dados)
            st.dataframe(df, hide_index=True)
import streamlit as st
import pandas as pd
from datetime import datetime
from streamlit_gsheets import GSheetsConnection

st.set_page_config(page_title="Formulário", layout="centered")

# Configuração do Google Sheets
SPREADSHEET_ID = "1ZAwt9yKKiKw2hJq9_fjL2HBXj6NnZIQdPpW_O7hZwQQ"

conn = st.connection("gsheets", type=GSheetsConnection)


@st.cache_resource
def get_gsheet_client():
    """Inicializa o cliente do Google Sheets"""
    try:
        df = conn.read(worksheet="test")
        return df
    except Exception as e:
        return None

def get_next_id():
    """Gera o próximo ID baseado nos dados existentes"""
    try:
        client = get_gsheet_client()
        if client is None:
            return 1
        
        sheet = client.open_by_key(SPREADSHEET_ID)
        worksheet = sheet.get_worksheet(0)
        
        data = worksheet.get_all_values()
        if len(data) <= 1:
            return 1
        
        try:
            last_id = int(data[-1][0])
            return last_id + 1
        except (ValueError, IndexError):
            return len(data)
    except Exception as e:
        return 1

def save_to_gsheet(data):
    """Salva os dados no Google Sheets"""
    try:
        sheet = get_gsheet_client()
        row = data
        #print("Saving row:", row)
        #print("Current sheet:", sheet)
        updated_df = pd.concat([sheet, pd.DataFrame([row])], ignore_index=True)
        print(updated_df)
        conn.update(worksheet="test", data=updated_df)
        st.success("Item adicionado!")

        return True
    except Exception as e:
        st.error(f"Erro ao salvar: {e}")
        return False

@st.cache_data(ttl=3600)
def load_opcoes():
    """Carrega as opções do Google Sheets"""
    try:
        client = get_gsheet_client()
        if client is None:
            raise Exception("Cliente não disponível")
        
        sheet = client.open_by_key(SPREADSHEET_ID)
        worksheet = sheet.get_worksheet(0)
        
        data = worksheet.get_all_values()
        if len(data) > 1:
            df = pd.DataFrame(data[1:], columns=data[0])
            
            opcoes = {
                "estados": "Achado,Perdido".split(","),
                "categorias": sorted([x for x in df["Categoria"].unique().tolist() if x]),
                "edificios": sorted([x for x in df["Edíficio"].unique().tolist() if x]),
            }
            return opcoes
    except Exception as e:
        pass
    
    return {
        "estados": ["Achado", "Perdido", "Recuperado"],
        "categorias": ["Acessórios (roupa)", "Documentos", "Livro", "Material Escolar", "Outros"],
        "edificios": ["D1", "D2", "NE", "SM"],
    }

opcoes = load_opcoes()

st.subheader("Nova Entrada")
item = st.text_input("Nome do Item")

with st.form("data_form"):
    st.write("Preencha os detalhes do item perdido ou encontrado.")
    col1, col2 = st.columns(2)
    with col1:
        status = st.selectbox("Estado", opcoes["estados"])
        categoria = st.selectbox("Categoria", opcoes["categorias"])
        edificio = st.selectbox("Edifício", opcoes["edificios"])
        sala = st.text_input("Sala", placeholder="ex: 101")

    with col2:
        data_perda = st.date_input("Data da Perda", format="DD/MM/YYYY")
        hora_reporte = st.time_input("Hora do Reporte")
        cor_item = st.text_input("Cor do item", placeholder="ex: Preto")
        local_especifico = st.text_input("Local Específico (opcional)")

    mensagem_adicional = st.text_area("Mensagem Adicional (opcional)")
    uploaded_files = st.file_uploader(
        "Foto do Item (opcional)", accept_multiple_files=False, type=["jpg", "png", "jpeg"]
    )
    if uploaded_files:
        st.image(uploaded_files)

    submitted = st.form_submit_button(label="Próximo")
    
    if submitted:
        if not item:
            st.error("Por favor, preencha o nome do item")
        else:
            st.session_state.form_data = {
                "item": item, 
                "status": status, 
                "categoria": categoria,
                "edificio": edificio,
                "sala": sala,
                "data_perda": data_perda,
                "hora_reporte": hora_reporte,
                "cor_item": cor_item,
                "local_especifico": local_especifico
            }


@st.dialog("Informações de Contato")
def contact_modal():
    st.write("Preencha suas informações de contato para completar a submissão")
    nome = st.text_input("Nome", placeholder="Anónimo")
    numero = st.text_input("Número de Telemóvel")
    email = st.text_input("E-mail")
    
    if st.button("Submeter", use_container_width=True):
        form_data = st.session_state.form_data
        
        new_row = {
            "ID": get_next_id(),
            "Item": form_data["item"],
            "Estado": form_data["status"],
            "Edíficio": form_data["edificio"],
            "Sala": form_data["sala"],
            "Data": form_data["data_perda"].strftime("%d/%m/%Y"),
            "Hora do reporte": form_data["hora_reporte"].strftime("%H:%M"),
            "Categoria": form_data["categoria"],
            "Cor": form_data["cor_item"]
        }
        
        if save_to_gsheet(new_row):
            del st.session_state.form_data
            st.success(f"✅ Entrada #{new_row['ID']} registrada com sucesso!")
            st.balloons()
            st.rerun()
        else:
            st.error("Erro ao salvar a entrada")

if "form_data" in st.session_state:
    contact_modal()

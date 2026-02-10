import streamlit as st
from streamlit_gsheets import GSheetsConnection

# Título e Ícones
st.set_page_config(page_title="P&A", layout="centered")
st.title("Perdidos e Achados - ISUTC")


url = "https://docs.google.com/spreadsheets/d/1ZAwt9yKKiKw2hJq9_fjL2HBXj6NnZIQdPpW_O7hZwQQ/edit?usp=sharing"

conn = st.connection("gsheets", type=GSheetsConnection)

st.set_page_config(page_title="P&A", layout="centered")
st.title("Já alguma vez perdeu um objeto no ISUTC?")
st.info("Todos sabemos como é fácil esquecer um casaco na biblioteca, um carregador no corredor B ou perder as chaves. Mas não se preocupe! O nosso portal de Perdidos e Achados está aqui para o ajudar. Caso tenha perdido um objeto, consulte a lista abaixo ou dirija-se ao Infodesk para obter informações. " \
"Se encontrou um objeto, entregue-o no Infodesk, biblioteca ou a um dos seguranças do campus para que possa ser devidamente devolvido. " \
"O Infodesk encontra-se localizado no Edifício A, entrada principal, e está disponível para atendimento de 09h30 às 13h00 e 14h00 às 17h00. ")

try: 
    data = conn.read(spreadsheet=url, usecols=[1,2,3,4,5,6,7,8])
    st.dataframe(data)
except Exception as e:
    st.error("Ocorreu um erro ao carregar os dados. Por favor, tente novamente mais tarde.")
    st.write(f"Detalhes do erro: {e}")

st.title("Advertência")
st.info("Avisem se encontrarem o objecto ou se entregarem o objecto. " \
"Não serve para colocar mensagens de qualquer outro tipo (por exemplo: compra e venda).")
st.text("Decorrido um (1) ano, desde o anúncio ou aviso, sem que o bem seja reclamado, a FEUP ficará proprietária do mesmo, nos termos do disposto no n.º 4 do artigo 1323.º do Código Civil. " \
"Os Perdidos e Achados não identificados, que não sejam considerados de valor, serão doados a Instituições de Solidariedade Social, a escolher pelo Conselho Executivo da FEUP, findo o prazo acima referido. A FEUP goza do direito de retenção e não responde, no caso de perda ou deterioração do bem, salvo haja da sua parte dolo ou culpa grave, conforme estabelecido no n.º 6 do artigo 1323.º do Código Civil. A FEUP não se responsabiliza por objetos de valor, como dinheiro, chaves, cartões de crédito, documentos pessoais, entre outros. Recomendamos que os estudantes e funcionários evitem deixar objetos de valor em locais públicos do campus. Em caso de perda desses itens, é importante reportar imediatamente ao Infodesk para que possam ser tomadas as medidas adequadas. Agradecemos a compreensão e colaboração de todos para manter o nosso campus seguro e organizado.")
st.link_button("Ler Regulamento", "http://fe.up.pt/perdidoseachados/regulamento_perdidos_achados_2023.pdf", type="primary")
st.warning("A informação apresentada é atualizada diariamente, mas pode haver um atraso na atualização. Se o seu item perdido ou encontrado não aparecer imediatamente, por favor, seja paciente e verifique novamente mais tarde. Agradecemos a sua compreensão e colaboração para manter o nosso campus seguro e organizado.")
st.info("Se tiver alguma dúvida ou precisar de assistência, não hesite em contactar o Infodesk ou a equipa de segurança do campus. Estamos aqui para ajudar!")  
st.divider()
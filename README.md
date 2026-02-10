# perdidos_achados

source .venv/bin/activate
python3 -m venv .venv
source .venv/bin/activate
pip install st-gsheets-connection streamlit
streamlit run main.py [-- script args]


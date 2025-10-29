import subprocess
import os

def run_streamlit():
    #obtiene la ruta del script de streamlit
    script_path = os.path.join(os.path.dirname(__file__), "app_dashboard.py")
    #ejecuta la aplicacion stramlit
    subprocess.run(["streamlit", "run", script_path])
    
if __name__ == "__main__":
    run_streamlit()    
    
    #se utiliza pip install auto-py-to-exe
    #tambien pip freeze > requirements.txt
    #ultimo aouto-py-to-exe
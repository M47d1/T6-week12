import pandas as pd
import os

def fetch_data_as_df():
    # Sesuaikan dengan nama file di folder kamu
    file_name = "SuperMarket Analysis.csv"
    
    # Mencari file di root folder (T7-WEEK12)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(current_dir)
    file_path = os.path.join(base_dir, file_name)
    
    if os.path.exists(file_path):
        try:
            df = pd.read_csv(file_path)
            # Penting: Menghapus spasi tak terlihat di nama kolom
            df.columns = df.columns.str.strip()
            return df
        except Exception as e:
            print(f"Gagal membaca CSV: {e}")
            return pd.DataFrame()
    else:
        print(f"Error: File '{file_name}' tidak ditemukan di {file_path}")
        return pd.DataFrame()

def init_db():
    pass
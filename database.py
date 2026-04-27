import os
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

# --- SINGLETON DE CONEXIÓN ---
class SupabaseBrain:
    _instance = None

    @classmethod
    def get_client(cls) -> Client:
        if cls._instance is None:
            url = os.getenv("SUPABASE_URL")
            key = os.getenv("SUPABASE_KEY")
            cls._instance = create_client(url, key)
        return cls._instance

# --- CLASE BASE PARA TODAS LAS TABLAS (DRY) ---
class BaseService:
    def __init__(self, table_name: str):
        self.db = SupabaseBrain.get_client()
        self.table_name = table_name

    def listar_todo(self):
        return self.db.table(self.table_name).select("*").execute().data

    def obtener_por_id(self, col_id, valor):
        return self.db.table(self.table_name).select("*").eq(col_id, valor).execute().data

    def insertar(self, datos: dict):
        return self.db.table(self.table_name).insert(datos).execute().data

    def eliminar(self, col_id, valor):
        return self.db.table(self.table_name).delete().eq(col_id, valor).execute().data

import os
from supabase import create_client

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_ANON_KEY")
supabase = create_client(url, key)

def registrar_oportunidad(data):
    return supabase.table("oportunidades").insert(data).execute()

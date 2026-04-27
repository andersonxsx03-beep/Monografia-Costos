from servicios import MaterialesService, PersonalService

def test_conexion():
    print("--- Probando Conexión al Cerebro Central (Supabase) ---")
    try:
        # Intentamos obtener los materiales para verificar la conexión
        materiales = MaterialesService.listar_todo()
        print(f"[OK] Conexion exitosa.")
        print(f"--- Tienes {len(materiales)} materiales registrados en 'tablamateriales'.")
        
        # También probamos con la tabla de personal
        personal = PersonalService.listar_todo()
        print(f"--- Tienes {len(personal)} trabajadores registrados en 'tablapersonal'.")
        
        print("\n--- Estructura Centralizada funcionando correctamente ---")
        
    except Exception as e:
        print(f"[ERROR] Error al conectar o consultar la base de datos: {e}")
        print("Asegúrate de tener instaladas las dependencias: pip install supabase python-dotenv")

if __name__ == "__main__":
    test_conexion()

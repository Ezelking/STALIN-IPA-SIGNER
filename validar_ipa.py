import  sys
import  os
import  zipfile
CARPETA = "uploads"

def validar_ipa(ruta):
    print(f"\nAnalizando: {ruta}")

    if not zipfile.is_zipfile(ruta):
        print("ERROR: El archivo no es un IPA válido.")
        return False

    try:
        with zipfile.ZipFile(ruta, "r") as ipa:
            archivos = ipa.namelist()

            tiene_payload = any(
                nombre.startswith("Payload/") and ".app/" in nombre
                for nombre in archivos
            )

            if not tiene_payload:
                print("ERROR: No se encontró una aplicación dentro del IPA.")
                return False

            tiene_info = any(
                nombre.startswith("Payload/")
                and nombre.endswith(".app/Info.plist")
                for nombre in archivos
            )

            if not tiene_info:
                print("ERROR: Falta Info.plist.")
                return False

            print("VALIDACION CORRECTA")
            print("La estructura principal del IPA está presente.")
            return True

    except zipfile.BadZipFile:
        print("ERROR: El archivo ZIP está dañado.")
        return False

def main():
    os.makedirs(CARPETA, exist_ok=True)

    archivos = [
        os.path.join(CARPETA, nombre)
        for nombre in os.listdir(CARPETA)
        if nombre.lower().endswith(".ipa")
        and os.path.isfile(os.path.join(CARPETA, nombre))
    ]

    if not archivos:
        print("STALIN IPA STUDIO")
        print("ESPERANDO ARCHIVO IPA")
        print("Sube un archivo .ipa a la carpeta uploads.")
        return 0

    errores = 0

    for archivo in archivos:
        if not validar_ipa(archivo):
            errores += 1

    if errores:
        print(f"\nVALIDACION FALLIDA: {errores} archivo(s).")
        return 1

    print("\nTODOS LOS ARCHIVOS IPA SON VALIDOS.")
    return 0

if __name__ == "__main__":
    sys.exit(main())

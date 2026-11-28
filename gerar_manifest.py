import os
import hashlib
import json

# Configurações já apontadas para o seu repositório
PASTA_MODPACK = "modpack"
URL_BASE = "https://raw.githubusercontent.com/Duffyto/naruto-rp-updates/main/modpack"

def calcular_sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()

def main():
    if not os.path.exists(PASTA_MODPACK):
        print(f"ERRO: A pasta '{PASTA_MODPACK}' nao foi encontrada nesta pasta.")
        return

    manifest = {
        "server_name": "One Piece / Naruto RP - BUILD 01",
        "files": []
    }

    for raiz, _, arquivos in os.walk(PASTA_MODPACK):
        for nome in arquivos:
            caminho_completo = os.path.join(raiz, nome)
            caminho_relativo = os.path.relpath(caminho_completo, PASTA_MODPACK).replace("\\", "/")
            
            manifest["files"].append({
                "path": caminho_relativo,
                "sha256": calcular_sha256(caminho_completo),
                "size": os.path.getsize(caminho_completo),
                "url": f"{URL_BASE}/{caminho_relativo}"
            })

    with open("manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    print(f"Sucesso! 'manifest.json' gerado com {len(manifest['files'])} arquivo(s).")

if __name__ == "__main__":
    main()
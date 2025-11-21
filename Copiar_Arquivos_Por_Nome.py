import os
import shutil
from tqdm import tqdm

def copiar_arquivos_por_nome(origem, destino, parte_nome):
    os.makedirs(destino, exist_ok=True)

    parte_nome = parte_nome.lower()
    arquivos_para_copiar = []

    for raiz, _, arquivos in os.walk(origem):
        for arquivo in arquivos:
            if parte_nome in arquivo.lower():
                caminho_origem = os.path.join(raiz, arquivo)
                arquivos_para_copiar.append(caminho_origem)

    for caminho_origem in tqdm(arquivos_para_copiar, desc="Copiando arquivos", unit="arquivo"):
        nome_pasta_origem = os.path.basename(os.path.dirname(caminho_origem))
        novo_nome_arquivo = f"{nome_pasta_origem}_{os.path.basename(caminho_origem)}"
        caminho_destino = os.path.join(destino, novo_nome_arquivo)
        shutil.copy2(caminho_origem, caminho_destino)

origem = r"C:\Users\arthur.ferreira\Desktop\Vortx\Eud Fictor\4T2024\Pendencias EUD e FCT"
destino = r"C:\Users\arthur.ferreira\Desktop\Vortx\Eud Fictor\4T2024\Documentos"
parte_nome = "ccb"

copiar_arquivos_por_nome(origem, destino, parte_nome)
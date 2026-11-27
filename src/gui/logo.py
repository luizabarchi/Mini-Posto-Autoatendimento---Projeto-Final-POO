from pathlib import Path
import tkinter as tk


def adicionar_logo(janela, fator_reducao=3):
    pasta_gui = Path(__file__).resolve().parent

    # Aceita tanto 'logo.png' quanto 'logo_img.png'
    for nome in ["logo.png", "logo_img.png"]:
        caminho = pasta_gui / nome
        if caminho.exists():
            img = tk.PhotoImage(file=str(caminho)).subsample(fator_reducao, fator_reducao)
            janela.logo_img = img
            label_logo = tk.Label(janela, image=img)
            label_logo.pack(side="top", pady=(2, 10))
            return

    raise FileNotFoundError(f"Coloque 'logo.png' ou 'logo_img.png' dentro de: {pasta_gui}")

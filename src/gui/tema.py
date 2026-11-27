#Identidade visual do SmartGas: paleta azul + logo.

import os

class Cores:
    AZUL_ESCURO = "#0B3C8C"   # cabeçalhos, barra superior
    AZUL = "#1565C0"          # cor principal (botões)
    AZUL_CLARO = "#42A5F5"    # hover, destaques
    AZUL_GELO = "#E3F2FD"     # fundo de cartões
    CIANO = "#7FDBFF"         # gota da logo
    FUNDO = "#F5F9FF"         # fundo das telas
    TEXTO = "#0D1B2A"
    BRANCO = "#FFFFFF"
    SUCESSO = "#2E7D32"
    ALERTA = "#F9A825"
    ERRO = "#C62828"


os.system("")  #para windows

_RESET = "\033[0m"
_ESTILOS = {
    "azul": "\033[38;5;33m",
    "azul_escuro": "\033[38;5;25m",
    "ciano": "\033[38;5;117m",
    "verde": "\033[38;5;34m",
    "amarelo": "\033[38;5;220m",
    "vermelho": "\033[38;5;160m",
    "negrito": "\033[1m",
}


def colorir(texto: str, *estilos: str) -> str:
    codigos = "".join(_ESTILOS[e] for e in estilos)
    return f"{codigos}{texto}{_RESET}"


def titulo(texto): return colorir(texto, "negrito", "azul")
def destaque(texto): return colorir(texto, "ciano")
def sucesso(texto): return colorir(texto, "verde")
def aviso(texto): return colorir(texto, "amarelo")
def erro(texto): return colorir(texto, "vermelho")


def desenhar_logo(canvas, x: int = 10, y: int = 10, escala: float = 1.0, com_texto: bool = True) -> None:
    """Desenha a logo num tkinter.Canvas. (x, y) é o canto superior esquerdo.

    A logo é projetada numa grade de 100x100; `escala` aumenta ou diminui o desenho.
    """
    def X(v): return x + v * escala
    def Y(v): return y + v * escala

    # fundo azul
    canvas.create_rectangle(X(0), Y(0), X(100), Y(100), fill=Cores.AZUL, outline=Cores.AZUL_ESCURO, width=2)
    # corpo da bomba + visor
    canvas.create_rectangle(X(25), Y(16), X(60), Y(78), fill=Cores.BRANCO, outline="")
    canvas.create_rectangle(X(31), Y(24), X(54), Y(40), fill=Cores.AZUL_ESCURO, outline="")
    # gota de combustível
    canvas.create_polygon(X(42), Y(46), X(35), Y(60), X(49), Y(60), fill=Cores.CIANO, outline="")
    canvas.create_oval(X(35), Y(54), X(49), Y(68), fill=Cores.CIANO, outline="")
    # base
    canvas.create_rectangle(X(20), Y(78), X(65), Y(84), fill=Cores.BRANCO, outline="")
    # mangueira e bico
    canvas.create_line(X(60), Y(34), X(74), Y(34), X(74), Y(62),
                       fill=Cores.BRANCO, width=max(2, int(4 * escala)))
    canvas.create_rectangle(X(70), Y(62), X(78), Y(72), fill=Cores.BRANCO, outline="")

    if com_texto:
        tamanho = max(8, int(26 * escala))
        canvas.create_text(X(110), Y(38), anchor="w", text="Smart",
                           font=("Helvetica", tamanho, "bold"), fill=Cores.AZUL_ESCURO)
        canvas.create_text(X(110), Y(68), anchor="w", text="Gas",
                           font=("Helvetica", tamanho, "bold"), fill=Cores.AZUL_CLARO)

def centralizar(janela, largura, altura):
    # posiciona janela no centro da tela
    janela.update_idletasks()
    x = (janela.winfo_screenwidth() - largura) // 2
    y = (janela.winfo_screenheight() - altura) // 2
    janela.geometry(f"{largura}x{altura}+{x}+{y}")

def configurar_filtro_digitos(janela, entry, max_caracteres=None):
    # permite apenas números no Entry
    def validar(novo_texto):
        if novo_texto == "":
            return True
        if max_caracteres and len(novo_texto) > max_caracteres:
            return False
        return novo_texto.isdigit()

    vcmd = (janela.register(validar), "%P")
    entry.config(validate="key", validatecommand=vcmd)

def configurar_filtro_letras(janela, entry):
    # bloqueia números no Entry de nome
    def validar(novo_texto):
        if novo_texto == "":
            return True
        return all(c.isalpha() or c.isspace() for c in novo_texto)

    vcmd = (janela.register(validar), "%P")
    entry.config(validate="key", validatecommand=vcmd)

def configurar_filtro_data(janela, entry):
    # permite apenas dígitos e '/' até 10 caracteres
    def validar(novo_texto):
        if novo_texto == "":
            return True
        if len(novo_texto) > 10:
            return False
        return all(c.isdigit() or c == "/" for c in novo_texto)

    vcmd = (janela.register(validar), "%P")
    entry.config(validate="key", validatecommand=vcmd)

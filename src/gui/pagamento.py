import tkinter as tk
from tkinter import messagebox
from src.dominio.excecoes import PagamentoInvalidoError # exceção específica
from src.dominio.pagamento import PagamentoFactory # padrão Factory
from src.dominio.transacao import Transacao
from src.gui.utils import centralizar, configurar_filtro_digitos


class TelaPagamento(tk.Toplevel):
    def __init__(self, master: tk.Tk, transacao: Transacao, ao_concluir_pagamento=None):
        super().__init__(master)
        self.title("SmartGas - Pagamento")
        centralizar(self, 550, 620) # centraliza tela        self.janela_principal = master
        self.transacao = transacao
        self.ao_concluir_pagamento = ao_concluir_pagamento
        self.pago = False

        self.protocol("WM_DELETE_WINDOW", self._voltar_menu)

        titulo = tk.Label(self, text="Pagamento e emissão da nota fiscal", font=("Arial", 14, "bold"))
        titulo.pack(side="top", pady=10)

        painel_botoes = tk.Frame(self)

        self.botao_pagar = tk.Button(painel_botoes, text="PAGAR", command=self.pagar)
        self.botao_pagar.pack(side="left", padx=5)

        self.botao_nota = tk.Button(
            painel_botoes, text="Emitir Nota Fiscal", state="disabled", command=self.emitir_nota
        )
        self.botao_nota.pack(side="left", padx=5)

        self.botao_voltar = tk.Button(painel_botoes, text="Voltar ao Menu", command=self._voltar_menu)
        self.botao_voltar.pack(side="left", padx=5)

        painel_botoes.pack(side="bottom", pady=12)

        painel = tk.Frame(self)

        rotulo_cpf = tk.Label(painel, text="CPF do Cliente:")
        rotulo_cpf.grid(row=0, column=0, sticky="w", padx=5, pady=5)
        valor_cpf = tk.Label(painel, text=self.transacao.cpf_cliente)
        valor_cpf.grid(row=0, column=1, sticky="e", padx=5, pady=5)

        rotulo_combustivel = tk.Label(painel, text="Combustível:")
        rotulo_combustivel.grid(row=1, column=0, sticky="w", padx=5, pady=5)
        combustivel = f"{self.transacao.combustivel.nome} ({self.transacao.litros:.2f}L)"
        valor_combustivel = tk.Label(painel, text=combustivel)
        valor_combustivel.grid(row=1, column=1, sticky="e", padx=5, pady=5)

        rotulo_valorTotal = tk.Label(painel, text="Valor total a pagar:")
        rotulo_valorTotal.grid(row=2, column=0, sticky="w", padx=5, pady=5)
        valor = f"R$ {self.transacao.valor_total:.2f}"
        valor_total = tk.Label(painel, text=valor)
        valor_total.grid(row=2, column=1, sticky="e", padx=5, pady=5)

        rotulo_metodoPagamento = tk.Label(painel, text="Método de Pagamento:")
        rotulo_metodoPagamento.grid(row=3, column=0, sticky="w", padx=5, pady=5)

        self.metodo = tk.StringVar(self, value="")
        self.menuMetodo = tk.OptionMenu(
            painel,
            self.metodo,
            "Pix",
            "Cartão de Débito",
            "Cartão de Crédito",
            command=self.mudar_metodo,
        )

        self.menuMetodo.config(width=18)
        self.menuMetodo.grid(row=3, column=1, sticky="w", padx=5, pady=5)

        self.rotulo_pix = tk.Label(painel, text="Chave Pix: smartgas@pix.com")

        self.rotulo_cartao = tk.Label(painel, text="Número do Cartão:")
        self.campo_cartao = tk.Entry(painel, width=20)
        configurar_filtro_digitos(self, self.campo_cartao, max_caracteres=19) # só números

        self.rotulo_parcelas = tk.Label(painel, text="Parcelas (1 a 12):")
        self.campo_parcelas = tk.Entry(painel, width=20)
        configurar_filtro_digitos(self, self.campo_parcelas, max_caracteres=2) # só números
        self.campo_parcelas.insert(0, "1")

        rotulo_nota = tk.Label(painel, text="Nota fiscal:")
        rotulo_nota.grid(row=6, column=0, sticky="w", padx=5, pady=5)

        self.texto_nota = tk.Text(painel, width=44, height=13, state="disabled")
        self.texto_nota.grid(row=7, column=0, columnspan=2, padx=5, pady=5)

        self.rotulo_status = tk.Label(painel, text="", fg="green")
        self.rotulo_status.grid(row=8, column=0, columnspan=2, pady=5)

        painel.pack(expand=True)

    def _voltar_menu(self):
        if self.pago and self.ao_concluir_pagamento:
            self.destroy()
            self.ao_concluir_pagamento()
        else:
            self.janela_principal.deiconify()
            self.destroy()

    def mudar_metodo(self, opcao_escolhida):
        self.rotulo_pix.grid_remove()
        self.rotulo_cartao.grid_remove()
        self.campo_cartao.grid_remove()
        self.rotulo_parcelas.grid_remove()
        self.campo_parcelas.grid_remove()

        if opcao_escolhida == "Pix":
            self.rotulo_pix.grid(row=4, column=0, columnspan=2, pady=5)
        elif opcao_escolhida == "Cartão de Crédito":
            self.rotulo_cartao.grid(row=4, column=0, sticky="w", padx=5, pady=5)
            self.campo_cartao.grid(row=4, column=1, sticky="w", padx=5, pady=5)
            self.rotulo_parcelas.grid(row=5, column=0, sticky="w", padx=5, pady=5)
            self.campo_parcelas.grid(row=5, column=1, sticky="w", padx=5, pady=5)

    def pagar(self):
        escolha = self.metodo.get()
        valor = self.transacao.valor_total

        if escolha == "":
            messagebox.showwarning("Atenção!", "Escolha um método de pagamento antes de pagar", parent=self)
            return

        try:
            parcelas_texto = self.campo_parcelas.get().strip()
            parcelas = int(parcelas_texto) if parcelas_texto else 0
            pagamento = PagamentoFactory.criar( # cria via Factory
                escolha, valor, self.campo_cartao.get(), parcelas
            )
        except PagamentoInvalidoError as erro: # captura específica
            messagebox.showerror("Erro", str(erro), parent=self)
            return

        if self.transacao.registrar_pagamento(pagamento):
            self.pago = True
            messagebox.showinfo("Sucesso", "Pagamento aprovado! A bomba está liberada.", parent=self)
            self.rotulo_status.config(text="Obrigado pela preferência!")
            self.emitir_nota()
            self.botao_pagar.config(state="disabled")
            self.botao_nota.config(state="normal")
        else:
            messagebox.showerror("Erro", "Pagamento não efetuado", parent=self)

    def emitir_nota(self):
        notinha = self.transacao.gerar_nota_fiscal()

        self.texto_nota.config(state="normal")
        self.texto_nota.delete("1.0", "end")
        self.texto_nota.insert("1.0", notinha)
        self.texto_nota.config(state="disabled")

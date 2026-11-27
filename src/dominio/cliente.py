from datetime import datetime
from src.dominio.excecoes import DadosClienteInvalidosError

class Cliente:
    def __init__(self, nome: str, data_nascimento: datetime | str, cpf: str):
        self.__nome = self.validar_nome(nome)
        self.__data_nascimento = self.validar_nascimento(data_nascimento)
        self.__cpf = self.validar_cpf(cpf)

    @staticmethod
    def validar_cpf(cpf: str) -> str:
        cpf_limpo = cpf.strip()
        if not cpf_limpo.isdigit() or len(cpf_limpo) != 11 or len(set(cpf_limpo)) == 1:
            raise DadosClienteInvalidosError("CPF inválido. Digite exatamente 11 números válidos.")
        return cpf_limpo

    @staticmethod
    def validar_nome(nome: str) -> str:
        nome_limpo = " ".join(nome.strip().split())
        if len(nome_limpo) < 2 or not all(parte.isalpha() for parte in nome_limpo.split()):
            raise DadosClienteInvalidosError("Nome inválido. Digite apenas letras (sem números).")
        return nome_limpo

    @staticmethod
    def validar_nascimento(data_nascimento: datetime | str) -> datetime:
        if isinstance(data_nascimento, str):
            try:
                data_nascimento = datetime.strptime(data_nascimento.strip(), "%d/%m/%Y")
            except ValueError as erro:
                raise DadosClienteInvalidosError("Data inválida. Use o formato dd/mm/aaaa.") from erro

        if not isinstance(data_nascimento, datetime) or data_nascimento > datetime.now():
            raise DadosClienteInvalidosError("Data de nascimento inválida.")
        return data_nascimento

    @property
    def nome(self) -> str:
        return self.__nome

    @property
    def data_nascimento(self) -> datetime:
        return self.__data_nascimento

    @property
    def cpf(self) -> str:
        return self.__cpf

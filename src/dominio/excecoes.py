class SmartGasError(Exception):
    ...


class DadosClienteInvalidosError(SmartGasError):
    ...


class EstoqueInsuficienteError(SmartGasError):
    ...


class LimiteAbastecimentoError(SmartGasError):
    ...


class PrecoInvalidoError(SmartGasError):
    ...


class PagamentoInvalidoError(SmartGasError):
    ...


class SenhaIncorretaError(SmartGasError):
    ...

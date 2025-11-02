from enum import Enum
"""
    1. Definição da Prioridade com Enum
    Usamos números inteiros para que o Enum possa ser comparado.
    EMERGENCIA=1 (menor valor) terá a maior prioridade no Min-Heap.

"""
class Prioridade(Enum):
    EMERGENCIA = 1
    URGENTE = 2
    NORMAL = 3
    CONSULTA = 4


import heapq
from datetime import datetime
from dataclasses import dataclass, field

# Importa o Enum do arquivo separado
from model.prioridade import Prioridade
"""
    2. Classe Paciente
    Usamos @dataclass para criar __init__ e __repr__ automaticamente.
    'order=True' diz ao dataclass para criar os métodos de comparação (__lt__, __gt__, etc.)
    'init=False' significa que o campo será preenchido após a criação.

"""

@dataclass(order=True)
class Paciente:
    # O campo 'sort_index' é o que o heapq realmente usará para ordenar.
    # Nós o definimos como 'init=False' para preenchê-lo manualmente.
    sort_index: tuple = field(init=False)
    
    nome: str
    prioridade: Prioridade
    # 'default_factory' chama a função para obter o valor padrão (a hora atual)
    data_hora_chegada: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        """
        Este método é chamado logo após o __init__ ser executado.
        Aqui, nós criamos o nosso índice de ordenação.
        O heapq irá ordenar por esta tupla:
        1. Pelo valor da prioridade (ex: 1 para EMERGENCIA)
        2. Se a prioridade for igual, desempata pela data_hora_chegada
        """
        self.sort_index = (self.prioridade.value, self.data_hora_chegada)

    def __repr__(self):
        """Método para formatar a exibição do paciente."""
        chegada = self.data_hora_chegada.strftime('%H:%M:%S')
        return (f"Paciente(nome='{self.nome}', "
                f"prioridade={self.prioridade.name}, "
                f"chegada='{chegada}')")

# 3. Classe da Fila de Atendimento
class FilaDeAtendimento:
    def __init__(self):
        # A fila é uma lista simples que será gerenciada pelo heapq
        self.fila_heap = []

    def adicionar_paciente(self, paciente: Paciente):
        """Adiciona um paciente à fila de prioridade."""
        print(f"[+] Chegou: {paciente}")
        # heapq.heappush usa a tupla 'sort_index' do paciente para ordená-lo
        heapq.heappush(self.fila_heap, paciente)

    def chamar_proximo_paciente(self):
        """Remove e retorna o paciente de maior prioridade da fila."""
        if not self.fila_heap:
            print("\nFila de atendimento vazia!")
            return None
        
        # heapq.heappop sempre remove e retorna o menor item (maior prioridade)
        proximo = heapq.heappop(self.fila_heap)
        print(f"\n[*] Próximo a ser atendido: {proximo}")
        return proximo

    def ver_fila(self):
        """Mostra o estado atual da fila, em ordem, sem remover ninguém."""
        print("\n--- Fila de Espera Atual ---")
        if not self.fila_heap:
            print("(Vazia)")
            return
        
        # O heap não é uma lista ordenada, é uma árvore.
        # Para ver em ordem, precisamos copiá-lo e ordenar a cópia.
        fila_ordenada_para_ver = sorted(self.fila_heap)
        for i, paciente in enumerate(fila_ordenada_para_ver):
            print(f"  {i+1}. {paciente}")
        print("------------------------------")
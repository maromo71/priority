import time

# Importa as definições dos outros arquivos
from model.prioridade import Prioridade
from model.paciente import Paciente, FilaDeAtendimento

# 4. Simulação de Atendimento
def main():
    
    fila_hospital = FilaDeAtendimento()

    print("--- Simulação de Chegada de Pacientes ---")
    
    # Adicionando pacientes. Usamos time.sleep(1) para garantir
    # que a 'data_hora_chegada' seja diferente e sirva como desempate.
    
    fila_hospital.adicionar_paciente(Paciente("João", Prioridade.NORMAL))
    time.sleep(1)
    
    fila_hospital.adicionar_paciente(Paciente("Maria (Acidente)", Prioridade.EMERGENCIA))
    time.sleep(1)
    
    fila_hospital.adicionar_paciente(Paciente("José (Idoso)", Prioridade.URGENTE))
    time.sleep(1)
    
    fila_hospital.adicionar_paciente(Paciente("Ana (Consulta)", Prioridade.CONSULTA))
    time.sleep(1)

    fila_hospital.adicionar_paciente(Paciente("Carlos (Corte)", Prioridade.URGENTE))
    
    # Verificando a fila antes de começar o atendimento
    fila_hospital.ver_fila()
    
    # Iniciando o atendimento
    print("\n\n--- Iniciando Atendimento ---")
    
    # Atendendo todos na fila
    # (CORREÇÃO: O loop original estava `while not fila_hospital.fila_heap:`,
    # o que estava incorreto. O correto é processar *enquanto* a fila tiver itens)
    while fila_hospital.fila_heap:
        fila_hospital.chamar_proximo_paciente()
        # Simula o tempo de atendimento
        time.sleep(2)
        
    fila_hospital.chamar_proximo_paciente() # Tenta chamar mais um para mostrar a fila vazia


if __name__ == "__main__":
    main()
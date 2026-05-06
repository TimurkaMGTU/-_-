import threading
import time
from typing import List, Dict
import random


class AssemblyMachine:
    def __init__(self, machine_id: int, component_type: str, assembly_time: float, total_components: int):
        self.machine_id = machine_id
        self.component_type = component_type
        self.assembly_time = assembly_time
        self.total_components = total_components
        self.total_time = 0.0
        self.components_produced = 0
        self._lock = threading.Lock()

    def assemble(self) -> str:
        """Выполняет сборку одной детали и симулирует задержку"""
        time.sleep(self.assembly_time)
        component = f"{self.component_type} машиной {self.machine_id}"

        with self._lock:
            self.components_produced += 1

        print(f"Машина {self.machine_id} сделала: {component}")
        return component

    def start_production(self) -> List[str]:
        """Запускает процесс сборки всех деталей, фиксируя общее время"""
        start_time = time.time()
        components = []

        print(
            f"Машина {self.machine_id} начала производство {self.total_components} деталей типа '{self.component_type}'")

        for i in range(self.total_components):
            component = self.assemble()
            components.append(component)

        end_time = time.time()
        self.total_time = end_time - start_time

        print(f"Машина {self.machine_id} завершила производство за {self.total_time:.2f} секунд")
        return components


class FinalAssemblyMachine:
    def __init__(self, machine_id: int):
        self.machine_id = machine_id

    def assemble_final_product(self, components: Dict[str, List[str]]) -> str:
        """Выполняет сборку итогового продукта из переданных компонентов"""
        print(f"\nФинальная машина {self.machine_id} начала сборку итогового продукта...")

        # Симулируем время сборки финального продукта
        assembly_time = random.uniform(1.0, 3.0)
        time.sleep(assembly_time)

        # Создаем описание итогового продукта
        product_description = f"Итоговый продукт собран из:\n"
        for component_type, comp_list in components.items():
            product_description += f"- {component_type}: {len(comp_list)} деталей\n"

        product_description += f"\nОбщее время обработки финального продукта: {assembly_time:.2f} секунд"

        print(f"Финальная машина {self.machine_id} завершила работу над итоговым продуктом")
        return product_description


class Factory:
    def __init__(self):
        self.machines = []
        self.final_machine = None
        self._results = {}
        self._lock = threading.Lock()

    def add_machine(self, machine: AssemblyMachine):
        """Добавляет новую машину на фабрику"""
        self.machines.append(machine)
        print(f"Добавлена машина {machine.machine_id} для производства '{machine.component_type}'")

    def set_final_machine(self, final_machine: FinalAssemblyMachine):
        """Устанавливает финальную машину для сборки итогового продукта"""
        self.final_machine = final_machine
        print(f"Установлена финальная машина {final_machine.machine_id}")

    def _machine_worker(self, machine: AssemblyMachine):
        """Рабочая функция для потока машины"""
        components = machine.start_production()

        with self._lock:
            self._results[machine.component_type] = components

    def start_production(self) -> str:
        """Запускает сборку всех машин параллельно, а затем собирает итоговый продукт"""
        if not self.machines:
            raise ValueError("Нет машин на фабрике")

        if not self.final_machine:
            raise ValueError("Не установлена финальная машина")

        print("=" * 50)
        print("Запуск производственной линии...")
        print("=" * 50)

        start_time = time.time()

        # Запускаем все машины в отдельных потоках
        threads = []
        for machine in self.machines:
            thread = threading.Thread(target=self._machine_worker, args=(machine,))
            threads.append(thread)
            thread.start()

        # Ожидаем завершения всех потоков
        for thread in threads:
            thread.join()

        # Собираем итоговый продукт
        final_product = self.final_machine.assemble_final_product(self._results)

        end_time = time.time()
        total_factory_time = end_time - start_time

        # Добавляем общую статистику
        final_product += f"\n\nОбщее время работы фабрики: {total_factory_time:.2f} секунд"
        final_product += f"\nКоличество машин: {len(self.machines)}"

        return final_product


# Демонстрация работы программы
def main():
    # Создаем фабрику
    factory = Factory()

    # Добавляем машины для производства различных компонентов
    factory.add_machine(AssemblyMachine(1, "Упаковки чипсов Московский картофель со вкусом Сладкий чили", 0.5, 5))
    factory.add_machine(AssemblyMachine(2, "Чистка картошки", 0.9, 4))
    factory.add_machine(AssemblyMachine(3, "Нарезка картошки на слайсы", 0.7, 4))
    factory.add_machine(AssemblyMachine(4, "Обсыпка приправами", 0.2, 4))

    # Устанавливаем финальную машину
    factory.set_final_machine(FinalAssemblyMachine(100))

    # Запускаем производство
    try:
        result = factory.start_production()
        print("\n" + "=" * 50)
        print("РЕЗУЛЬТАТ ПРОИЗВОДСТВА:")
        print("=" * 50)
        print(result)

    except Exception as e:
        print(f"Ошибка при запуске производства: {e}")


if __name__ == "__main__":
    main()
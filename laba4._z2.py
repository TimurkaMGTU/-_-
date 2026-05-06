import pickle
import os


class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def add(self, value):
        if self.root is None:
            self.root = TreeNode(value)
        else:
            self._add_recursive(self.root, value)

    def _add_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._add_recursive(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._add_recursive(node.right, value)
        # Если значение уже существует, ничего не делаем

    def find(self, value):
        return self._find_recursive(self.root, value)

    def _find_recursive(self, node, value):
        if node is None:
            return False
        if value == node.value:
            return True
        elif value < node.value:
            return self._find_recursive(node.left, value)
        else:
            return self._find_recursive(node.right, value)

    def delete(self, value):
        self.root = self._delete_recursive(self.root, value)

    def _delete_recursive(self, node, value):
        if node is None:
            return None

        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
        else:
            # Узел для удаления найден
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                # Узел имеет двух потомков
                min_node = self._find_min(node.right)
                node.value = min_node.value
                node.right = self._delete_recursive(node.right, min_node.value)

        return node

    def _find_min(self, node):
        while node.left is not None:
            node = node.left
        return node

    def print_tree(self):
        elements = []
        self._inorder_traversal(self.root, elements)
        print("Дерево:", elements)

    def _inorder_traversal(self, node, elements):
        if node is not None:
            self._inorder_traversal(node.left, elements)
            elements.append(node.value)
            self._inorder_traversal(node.right, elements)

    def clear(self):
        self.root = None
        print("Дерево очищено")

    def dump(self, filename):
        try:
            with open(filename, 'wb') as file:
                pickle.dump(self.root, file)
            print(f"Резервная копия сохранена в файл: {filename}")
            return True
        except Exception as e:
            print(f"Ошибка при сохранении резервной копии: {e}")
            return False

    def load(self, filename):
        try:
            with open(filename, 'rb') as file:
                self.root = pickle.load(file)
            print(f"Дерево восстановлено из файла: {filename}")
            return True
        except Exception as e:
            print(f"Ошибка при загрузке резервной копии: {e}")
            return False


def main():
    # Название файла для резервной копии
    BACKUP_FILE = "tree_backup.pkl"

    # Создание дерева
    bst = BinarySearchTree()

    # Попытка восстановить состояние из резервной копии
    if os.path.exists(BACKUP_FILE):
        print("Обнаружена резервная копия. Пытаюсь восстановить...")
        if not bst.load(BACKUP_FILE):
            print("Не удалось восстановить из резервной копии. Начинаю с пустого дерева.")
            bst = BinarySearchTree()
    else:
        print("Резервная копия не найдена. Начинаю с пустого дерева.")

    print("\nДоступные команды:")
    print("add X - добавить элемент X")
    print("find X - найти элемент X")
    print("delete X - удалить элемент X")
    print("print - распечатать все элементы")
    print("clear - очистить дерево")
    print("dump - создать резервную копию")
    print("exit - завершить работу")

    while True:
        try:
            command = input("\nВведите команду: ").strip().split()

            if not command:
                continue

            if command[0] == "exit":
                # Автоматическое сохранение при выходе
                bst.dump(BACKUP_FILE)
                print("Выход из программы.")
                break

            elif command[0] == "add" and len(command) == 2:
                try:
                    value = int(command[1])
                    bst.add(value)
                    print(f"Элемент {value} добавлен в дерево")
                except ValueError:
                    print("Ошибка: X должен быть целым числом")

            elif command[0] == "find" and len(command) == 2:
                try:
                    value = int(command[1])
                    if bst.find(value):
                        print(f"Элемент {value} найден в дереве")
                    else:
                        print(f"Элемент {value} не найден в дереве")
                except ValueError:
                    print("Ошибка: X должен быть целым числом")

            elif command[0] == "delete" and len(command) == 2:
                try:
                    value = int(command[1])
                    bst.delete(value)
                    print(f"Элемент {value} удален из дерева")
                except ValueError:
                    print("Ошибка: X должен быть целым числом")

            elif command[0] == "print":
                bst.print_tree()

            elif command[0] == "clear":
                bst.clear()

            elif command[0] == "dump":
                bst.dump(BACKUP_FILE)

            else:
                print("Неизвестная команда или неверное количество аргументов")

        except KeyboardInterrupt:
            print("\n\nПрограмма прервана пользователем")
            bst.dump(BACKUP_FILE)
            break
        except Exception as e:
            print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()
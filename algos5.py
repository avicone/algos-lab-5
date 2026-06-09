class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def preorder(root):
    result = []
    
    def traverse(node):
        if node is None:
            return
        result.append(node.value)
        traverse(node.left)
        traverse(node.right)
    
    traverse(root)
    return result


def inorder(root):
    result = []
    
    def traverse(node):
        if node is None:
            return
        traverse(node.left)
        result.append(node.value)
        traverse(node.right)
    
    traverse(root)
    return result


def postorder(root):
    result = []
    
    def traverse(node):
        if node is None:
            return
        traverse(node.left)
        traverse(node.right)
        result.append(node.value)
    
    traverse(root)
    return result


def level_order(root):
    if root is None:
        return []
    
    result = []
    queue = [root]
    
    while queue:
        node = queue.pop(0)
        result.append(node.value)
        
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    return result


def sum_paths(root):
    if root is None:
        return 0
    
    total_sum = 0
    
    def dfs(node, current_sum):
        nonlocal total_sum
        if node is None:
            return
        
        current_sum += node.value
        
        if node.left is None and node.right is None:
            total_sum += current_sum
            return
        
        dfs(node.left, current_sum)
        dfs(node.right, current_sum)
    
    dfs(root, 0)
    return total_sum


def print_tree(root, level=0, prefix="Корень: "):
    if root is None:
        return
    
    print(" " * (level * 4) + prefix + str(root.value))
    if root.left or root.right:
        if root.left:
            print_tree(root.left, level + 1, "Л--- ")
        else:
            print(" " * ((level + 1) * 4) + "Л--- None")
        
        if root.right:
            print_tree(root.right, level + 1, "П--- ")
        else:
            print(" " * ((level + 1) * 4) + "П--- None")


def input_tree():
    print("\n=== ВВОД БИНАРНОГО ДЕРЕВА ===")
    print("Вводите узлы. Для каждого узла укажите значение и детей.")
    print("Если ребенок отсутствует, введите 'нет' или 'None'")
    
    root_value = input("\nВведите значение корня: ")
    root = Node(int(root_value))
    
    nodes_to_process = [(root, "корень")]
    
    while nodes_to_process:
        current_node, node_name = nodes_to_process.pop(0)
        
        print(f"\nУзел '{node_name}' со значением {current_node.value}:")
        
        left_input = input("  Левый ребенок (значение или 'нет'): ").strip().lower()
        if left_input not in ['none', 'нет', 'no', '']:
            current_node.left = Node(int(left_input))
            nodes_to_process.append((current_node.left, f"левый ребенок {current_node.value}"))
        
        right_input = input("  Правый ребенок (значение или 'нет'): ").strip().lower()
        if right_input not in ['none', 'нет', 'no', '']:
            current_node.right = Node(int(right_input))
            nodes_to_process.append((current_node.right, f"правый ребенок {current_node.value}"))
    
    return root


def show_menu():
    print("\n" + "="*50)
    print("ДОСТУПНЫЕ ОПЕРАЦИИ:")
    print("1. Показать дерево")
    print("2. Прямой обход (preorder)")
    print("3. Симметричный обход (inorder)")
    print("4. Обратный обход (postorder)")
    print("5. Обход в ширину (level-order)")
    print("6. Все обходы")
    print("7. Сумма значений по всем путям")
    print("8. Ввести новое дерево")
    print("0. Выход")
    print("="*50)


def main():
    print("ОБХОД БИНАРНОГО ДЕРЕВА")
    print("="*50)
    
    root = input_tree()
    print("\nДерево создано успешно!")
    print("Структура введенного дерева:")
    print_tree(root)
    
    while True:
        show_menu()
        choice = input("\nВыберите операцию (0-8): ").strip()
        
        if choice == "0":
            print("\nПрограмма завершена.")
            break
            
        elif choice == "1":
            print("\nСтруктура дерева:")
            print_tree(root)
            
        elif choice == "2":
            result = preorder(root)
            print(f"\nПрямой обход (preorder): {result}")
            
        elif choice == "3":
            result = inorder(root)
            print(f"\nСимметричный обход (inorder): {result}")
            
        elif choice == "4":
            result = postorder(root)
            print(f"\nОбратный обход (postorder): {result}")
            
        elif choice == "5":
            result = level_order(root)
            print(f"\nОбход в ширину (level-order): {result}")
            
        elif choice == "6":
            print("\n=== ВСЕ ОБХОДЫ ===")
            print(f"Прямой обход (preorder):      {preorder(root)}")
            print(f"Симметричный обход (inorder):  {inorder(root)}")
            print(f"Обратный обход (postorder):    {postorder(root)}")
            print(f"Обход в ширину (level-order):  {level_order(root)}")
            
        elif choice == "7":
            result = sum_paths(root)
            print(f"\nСумма значений по всем путям от корня до листьев: {result}")
            
        elif choice == "8":
            print("\nВвод нового дерева...")
            root = input_tree()
            print("\nНовое дерево создано!")
            print("Структура дерева:")
            print_tree(root)
            
        else:
            print("\nНеверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()

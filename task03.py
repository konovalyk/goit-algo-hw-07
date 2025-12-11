class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root

def find_sum(root):

    if root is None:
        return 0
    
    # Рекурсивно підсумовуємо значення поточного вузла та всіх його нащадків
    return root.val + find_sum(root.left) + find_sum(root.right)


def find_sum_iterative(root):

    if root is None:
        return 0
    
    total_sum = 0
    stack = [root]
    
    while stack:
        node = stack.pop()
        total_sum += node.val
        
        # Додаємо дочірні вузли до стеку
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    return total_sum


# Тестування
if __name__ == "__main__":
 
    
    root = Node(5)
    root = insert(root, 3)
    root = insert(root, 2)
    root = insert(root, 4)
    root = insert(root, 7)
    root = insert(root, 6)
    root = insert(root, 8)
    
    # Тестування пошуку суми значень
    print(f"Сума всіх значень (рекурсивно): {find_sum(root)}")
    print(f"Сума всіх значень (ітеративно): {find_sum_iterative(root)}")
    
    
    print(f"Очікувана сума: {5 + 3 + 2 + 4 + 7 + 6 + 8}")
    
    # Додаткові тести
    print("\n--- Додаткові тести ---")
    
    # Тест з порожним деревом
    empty_tree = None
    print(f"Сума в порожному дереві: {find_sum(empty_tree)}")
    
    # Тест з одним вузлом
    single_node = Node(42)
    print(f"Сума в дереві з одним вузлом: {find_sum(single_node)}")
    
    # Тест з більшим деревом
    large_tree = Node(10)
    values = [5, 15, 3, 7, 12, 20, 1, 4, 6, 8, 11, 13, 18, 25]
    for value in values:
        large_tree = insert(large_tree, value)
    
    expected_sum = 10 + sum(values)
    print(f"\nБільше дерево:")
    print(f"Сума всіх значень (рекурсивно): {find_sum(large_tree)}")
    print(f"Сума всіх значень (ітеративно): {find_sum_iterative(large_tree)}")
    print(f"Очікувана сума: {expected_sum}")
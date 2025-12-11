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

def find_max(root):
 
    if root is None:
        return None
    
    if root.right is None:
        return root.val
    
    return find_max(root.right)

def find_max_iterative(root):

    if root is None:
        return None
    
    current = root
    while current.right is not None:
        current = current.right
    
    return current.val


# Тестування
if __name__ == "__main__":

    
    root = Node(5)
    root = insert(root, 3)
    root = insert(root, 2)
    root = insert(root, 4)
    root = insert(root, 7)
    root = insert(root, 6)
    root = insert(root, 8)
    
 
    # Тестування пошуку максимального значення
    print(f"\nМаксимальне значення (рекурсивно): {find_max(root)}")
    print(f"Максимальне значення (ітеративно): {find_max_iterative(root)}")
    
    # Додаткові тести
    print("\n--- Додаткові тести ---")
    
    # Тест з порожним деревом
    empty_tree = None
    print(f"Максимум в порожному дереві: {find_max(empty_tree)}")
    
    # Тест з одним вузлом
    single_node = Node(42)
    print(f"Максимум в дереві з одним вузлом: {find_max(single_node)}")
    
    # Тест з більшим деревом
    large_tree = Node(10)
    values = [5, 15, 3, 7, 12, 20, 1, 4, 6, 8, 11, 13, 18, 25]
    for value in values:
        large_tree = insert(large_tree, value)
    
    print(f"Максимум в більшому дереві: {find_max(large_tree)}")
    print(f"Максимум в більшому дереві (ітеративно): {find_max_iterative(large_tree)}")

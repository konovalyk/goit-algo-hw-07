
class Comment:
    
    def __init__(self, text, author):

        self.text = text
        self.author = author
        self.replies = []  
        self.is_deleted = False
        self.parent = None  
    
    def add_reply(self, reply):

        self.replies.append(reply)
        reply.parent = self  
    
    def remove_reply(self):

        self.text = "Цей коментар було видалено."
        self.is_deleted = True
    
    def display(self, indent=0):

        # Формуємо відступ
        prefix = "    " * indent
        
        # Виводимо коментар
        if self.is_deleted:
            print(f"{prefix}{self.text}")
        else:
            # Якщо є батьківський коментар, показуємо кому відповідь
            if self.parent and indent > 0:
                parent_author = self.parent.author if not self.parent.is_deleted else "[видалений коментар]"
                print(f"{prefix}{self.author} ---> {parent_author}: {self.text}")
            else:
                print(f"{prefix}{self.author}: {self.text}")
        
        # Рекурсивно виводимо всі відповіді
        for reply in self.replies:
            reply.display(indent + 1)


# Тестування згідно з прикладом
if __name__ == "__main__":
    print("=== Приклад використання системи коментарів ===\n")
    
    # Створюємо кореневий коментар
    root_comment = Comment("Яка чудова книга!", "Бодя")
    
    # Створюємо відповіді на кореневий коментар
    reply1 = Comment("Книга повне розчарування :(", "Андрій")
    reply2 = Comment("Що в ній чудового?", "Марина")
    
    # Додаємо відповіді до кореневого коментаря
    root_comment.add_reply(reply1)
    root_comment.add_reply(reply2)
    
    # Створюємо відповідь на відповідь
    reply1_1 = Comment("Не книжка, а перевели купу паперу ні нащо...", "Сергій")
    reply1.add_reply(reply1_1)
    
    # Видаляємо коментар
    reply1.remove_reply()
    
    # Виводимо всю ієрархію коментарів
    root_comment.display()
    
    print("\n" + "="*50 + "\n")
    print("=== Додатковий приклад з більш складною ієрархією ===\n")
    
    # Створюємо більш складну структуру
    post = Comment("Чи варто вивчати Python у 2025 році?", "Олексій")
    
    # Перший рівень відповідей
    r1 = Comment("Однозначно так! Python дуже популярний.", "Іван")
    r2 = Comment("Краще вивчати JavaScript.", "Петро")
    r3 = Comment("Залежить від ваших цілей.", "Катерина")
    
    post.add_reply(r1)
    post.add_reply(r2)
    post.add_reply(r3)
    
    # Другий рівень відповідей
    r1_1 = Comment("Особливо для Data Science!", "Марія")
    r1_2 = Comment("Згоден, Python - чудовий вибір.", "Дмитро")
    r1.add_reply(r1_1)
    r1.add_reply(r1_2)
    
    r2_1 = Comment("JavaScript теж добрий, але для веб-розробки.", "Ольга")
    r2.add_reply(r2_1)
    
    # Третій рівень
    r1_1_1 = Comment("А ще для Machine Learning!", "Сергій")
    r1_1.add_reply(r1_1_1)
    
    # Виводимо структуру
    post.display()
    
    print("\n" + "="*50 + "\n")
    print("=== Демонстрація видалення коментаря ===\n")
    
    # Видаляємо один з коментарів
    r1_1.remove_reply()
    
    # Виводимо оновлену структуру
    post.display()

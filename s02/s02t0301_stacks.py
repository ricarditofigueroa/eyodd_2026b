
# importar el elemento
from s02t0201_linked_list import Node

# empezar la definicion de stack
class Stack:
    # constructor
    def __init__(self):
        self.top = None
        self.size = 0

    # verifica si esta vacia
    def is_empty(self):
        return self.size == 0

    # metodo push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    # metodo pop
    def pop(self):
        # si esta vacio el stack
        if self.is_empty():
            return None

        # tomo la referencia del top
        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value

    # metodo peek
    # inspecciona el elemento del top
    # sin retirarlo
    def peek(self):
        if self.is_empty():
            return None

        return self.top.data

    # borrado de la pila
    def clear(self):
        self.top = None
        self.size = 0

    # retornar el tamaño de la pila
    def get_size(self):
        return self.size

    # imprimir el stack
    def print_stack(self):
        current = self.top
        stack_values = []

        while current:
            stack_values.append(current.data)
            current = current.next

        print(stack_values)


# crear una funcion principal
def main():
    # creo el stack
    book_stack = Stack()

    # agregar libros
    book_stack.push("investor coach")
    book_stack.push("vivir de las fibras")
    book_stack.push("pequeño cerdo capitalista")
    book_stack.push("money coach")
    book_stack.push("padre rico padre pobre")

    # orden para leer los libros
    print("Para volverte un maestro")
    print("de las finanzas personales")
    print("debes leer los libros en el siguiente orden:")

    while not book_stack.is_empty():
        print(f"empty: {book_stack.is_empty()}")
        print(book_stack.pop())


# ejecutar programa
if __name__ == "__main__":
    main()

# Name: Shantal Marie Regidor
# Assessment 3.2 - Linked List Implementation


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def delete_head(self):
        if not self.head:
            return None
        deleted_data = self.head.data
        self.head = self.head.next
        return deleted_data

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return " -> ".join(elements) + " -> NULL" if elements else "NULL"


def main():
    print("Student: Shantal Marie Regidor")
    print("Assessment 3.2 - Linked List Implementation\n")

    default_elements = list("SHANTAL MARIE REGIDOR".replace(" ", ""))

    choice = input("Use default sequence 'SHANTAL MARIE REGIDOR'? (y/n): ").strip().lower()
    if choice == "n":
        raw_input = input("Enter elements (e.g., SHANTAL MARIE REGIDOR or A,B,C): ").strip()
        if not raw_input:
            print("No input entered. Using default sequence.")
            elements = default_elements
        elif "," in raw_input:
            elements = [item.strip() for item in raw_input.split(",") if item.strip()]
        else:
            elements = list(raw_input.replace(" ", ""))
    else:
        elements = default_elements

    ll = LinkedList()

    print("\n--- Inserting Nodes into Linked List ---")
    for item in elements:
        ll.insert_end(item)
        print(f"Inserted Node '{item}': Head -> {ll.display()}")

    print("\n--- Deleting Head Nodes from Linked List ---")
    while ll.head is not None:
        deleted = ll.delete_head()
        print(f"Deleted head Node '{deleted}': Head -> {ll.display()}")

    print("\nLinked List is now Empty (Head = NULL). End.")


if __name__ == "__main__":
    main()
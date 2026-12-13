# Name: Shantal Marie Regidor
# Assessment 3.2 - Stack Implementation (LIFO)


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def is_empty(self):
        return len(self.items) == 0

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None


def main():
    print("Student: Shantal Marie Regidor")
    print("Assessment 3.2 - Stack Implementation (LIFO)\n")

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

    stack = Stack()

    print("\n--- Pushing Elements onto Stack ---")
    for item in elements:
        stack.push(item)
        print(f"Pushed '{item}' into Stack | Top of Stack: '{stack.peek()}' | Stack: {stack.items}")

    print("\n--- Popping Elements from Stack ---")
    while not stack.is_empty():
        popped = stack.pop()
        top_str = f"'{stack.peek()}'" if not stack.is_empty() else "None"
        print(f"Popped '{popped}' from Stack | Top of Stack: {top_str} | Stack: {stack.items}")

    print("\nStack is now Empty. End.")


if __name__ == "__main__":
    main()
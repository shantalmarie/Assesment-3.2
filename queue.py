# Name: Shantal Marie Regidor
# Assessment 3.2 - Queue Implementation (FIFO)

from collections import deque


class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.popleft()
        return None

    def is_empty(self):
        return len(self.items) == 0

    def front(self):
        if not self.is_empty():
            return self.items[0]
        return None


def main():
    print("Student: Shantal Marie Regidor")
    print("Assessment 3.2 - Queue Implementation (FIFO)\n")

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

    queue = Queue()

    print("\n--- Enqueueing Elements into Queue ---")
    for item in elements:
        queue.enqueue(item)
        print(f"Enqueued '{item}' into Queue | Front of Queue: '{queue.front()}' | Queue: {list(queue.items)}")

    print("\n--- Dequeueing Elements from Queue ---")
    while not queue.is_empty():
        dequeued = queue.dequeue()
        front_str = f"'{queue.front()}'" if not queue.is_empty() else "None"
        print(f"Dequeued '{dequeued}' from Queue | Front of Queue: {front_str} | Queue: {list(queue.items)}")

    print("\nQueue is now Empty. End.")


if __name__ == "__main__":
    main()
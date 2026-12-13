# Name: Shantal Marie Regidor
# Assessment 3.2 - Array Implementation


def main():
    print("Student: Shantal Marie Regidor")
    print("Assessment 3.2 - Array Implementation\n")

    default_add = list("SHANTAL MARIE REGIDOR".replace(" ", ""))
    default_remove = list(reversed(default_add))

    choice = input("Use default sequence 'SHANTAL MARIE REGIDOR'? (y/n): ").strip().lower()
    if choice == "n":
        raw_input = input("Enter elements (e.g., SHANTAL MARIE REGIDOR or A,B,C): ").strip()
        if not raw_input:
            print("No input entered. Using default sequence.")
            elements_to_add = default_add
            elements_to_remove = default_remove
        elif "," in raw_input:
            elements_to_add = [item.strip() for item in raw_input.split(",") if item.strip()]
            elements_to_remove = list(reversed(elements_to_add))
        else:
            elements_to_add = list(raw_input.replace(" ", ""))
            elements_to_remove = list(reversed(elements_to_add))
    else:
        elements_to_add = default_add
        elements_to_remove = default_remove

    array = []

    print("\n--- Adding Elements to Array ---")
    for item in elements_to_add:
        array.append(item)
        print(f"Added '{item}': Current Array = {array}")

    print(f"\nFinal filled array: {array}\n")

    print("--- Removing Elements from Array ---")
    for item in elements_to_remove:
        if item in array:
            array.remove(item)
            print(f"Removed '{item}': Current Array = {array}")
        else:
            print(f"'{item}' not found: Current Array = {array}")

    print("\nArray is now Empty. End.")


if __name__ == "__main__":
    main()
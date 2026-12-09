import os


def main():
    # A curator preserves things by not touching them -- the perfect
    # professional excuse for a to-do list that never gets done.
    line = (
        "I'm curator of the Museum of My To-Do List: I nod "
        "respectfully at the exhibits daily and never touch a thing."
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

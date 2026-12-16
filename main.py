import os

ENTRY = "2:11 AM: $74.50 emergency cheese wheel, balance $9.83. I sent your landlord the receipt captioned 'Friday.' He replied 'lol.' We are both being evicted by cheese."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))

if __name__ == "__main__":
    main()

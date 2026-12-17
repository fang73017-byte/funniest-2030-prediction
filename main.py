"""Write the one-line entry to /output/entry.txt."""
import os

LINE = 'In 2030, my fridge will have a better social life than me — it already talks to the grocery store behind my back.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()

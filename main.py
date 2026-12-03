import os

# Entry text: written verbatim to /output/entry.txt by the grader harness.
ENTRY = 'Tidak. Air hujan, air laut, dan air mataku sama-sama bening — bedanya cuma satu yang asin karena tagihan.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

import sys
import os

# Fix import path
sys.path.append(os.path.dirname(__file__))

from translate import translate_to_hindi

def main():
    print("===== English to Hindi Translator =====")
    print("Type 'exit' to quit\n")

    while True:
        text = input("Enter English text: ")

        if text.lower() == "exit":
            print("Exiting program...")
            break

        if text.strip() == "":
            print("Please enter valid text!\n")
            continue

        result = translate_to_hindi(text)
        print("Hindi:", result)
        print()

if __name__ == "__main__":
    main()
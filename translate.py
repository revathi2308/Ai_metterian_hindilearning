from transformers import MarianMTModel, MarianTokenizer
import os

print("Starting program...")

model_path = os.path.join(os.path.dirname(__file__), "../en-hi-model")
print("Model path:", model_path)

print("Loading tokenizer...")
tokenizer = MarianTokenizer.from_pretrained(model_path)

print("Loading model...")
model = MarianMTModel.from_pretrained(model_path)

print("Model loaded successfully ✅")

def translate_to_hindi(text):
    inputs = tokenizer(text, return_tensors="pt", padding=True)
    translated = model.generate(**inputs)
    return tokenizer.decode(translated[0], skip_special_tokens=True)


if __name__ == "__main__":
    print("English to Hindi Translator (type 'exit' to quit)\n")

    while True:
        text = input("Enter English text: ")

        if text.lower() == "exit":
            print("Exiting...")
            break

        if text.strip() == "":
            print("Please enter some text!\n")
            continue

        result = translate_to_hindi(text)
        print("Hindi:", result, "\n")
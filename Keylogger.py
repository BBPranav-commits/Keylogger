from datetime import datetime

log_file = "Log.txt"

print("Safe Input Logger")
print("Type something and press Enter.")
print("Type 'exit' to quit.\n")

with open(log_file, "a", encoding="utf-8") as file:
    while True:
        text = input("Input: ")

        if text.lower() == "exit":
            break

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] {text}\n")

print(f"\nInputs have been saved to '{log_file}'.")
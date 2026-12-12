with open("Messy-Notes.txt", "r") as file:
    preview = file.read(25)
    print("=== FILE PREVIEW (FIRST 25 CHARACTERS) ===")
    print(preview)
    print("------------------------------------------")

with open("Messy-Notes.txt", "r") as file:
    all_lines = file.readlines()

clean_lines = []

for line in all_lines:
    clean_text = line.strip()
    if clean_text.startswith("IMPORTANT") or clean_text.startswith("TODO"):
        clean_lines.append(line)

with open("clean_notes.txt", "w") as file:
    for line in clean_lines:
        file.write(line)

print("Organized Notes Written to 'clean_notes.txt':\n")
with open("clean_notes.txt", "r") as file:
    for line in file:
        print(line.strip())
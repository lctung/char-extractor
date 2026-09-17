# please paste absolute path
# manuscript_path = r'C:\CTL\AI\font_extract\char-extractor\manuscript.txt'
handwriting_path = r"./0_written_newline.txt" 
moe_file_path = r"./1_MOE4808_newline.txt"
output_file_path = r"./115-1_emba_training_content"

with open(handwriting_path, "r", encoding="utf-8") as file:
    text = file.read()
with open(moe_file_path, "r", encoding="utf-8") as file:
    moe_content = "".join(file.read().split())

clean_text = "".join(text.lstrip('\ufeff')  .split()) # delete all elements which is not char
unique_characters = set(clean_text)

set_moe_file = set(moe_content)


unseen_char_simple = set_moe_file - unique_characters

with open(output_file_path, "w", encoding="utf-8") as file:
    file.write("\n".join(sorted(unseen_char_simple)))

print("moe: ", len(set_moe_file))

print("手寫字形數量: ", len(unique_characters))
print("MOE4808 - 手寫過的 字數共有: ", len(unseen_char_simple))


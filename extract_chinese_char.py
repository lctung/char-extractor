import re

def extract_chinese_from_txt(input_path, output_path):
    try:
        # 讀取原本的 txt 檔案
        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 使用正則表達式匹配所有中文字元 (涵蓋 CJK 基本區塊)
        chinese_chars = re.findall(r'[\u4e00-\u9fff]', content)
        
        # 去除重複字元並排序（若有需要）
        unique_chinese_chars = sorted(set(chinese_chars))
        
        # 將過濾出的中文字元寫入新檔案
        with open(output_path, 'w', encoding='utf-8') as f:
            for char in unique_chinese_chars:
                f.write(char + '\n')
                
        print(f"成功提取了 {len(unique_chinese_chars)} 個中文字元，並已儲存至 {output_path}")

    except Exception as e:
        print(f"讀取或寫入時發生錯誤: {e}")

if __name__ == "__main__":
    input_file = "AoyagiKouzanT_newline.txt"  # 來源檔案
    output_file = "AoyagiKouzanT_chinese_only.txt"          # 輸出的純中文檔案

    extract_chinese_from_txt(input_file, output_file)
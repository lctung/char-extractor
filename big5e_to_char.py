from pathlib import Path

def load_cns_to_unicode(unicode_dir: Path) -> dict:
    """讀取 MapingTables/Unicode 下所有的 CNS 對照表並合併為字典"""
    mapping_files = [
        "CNS2UNICODE_Unicode BMP.txt",
        "CNS2UNICODE_Unicode 2.txt",
        "CNS2UNICODE_Unicode 3.txt",
        "CNS2UNICODE_Unicode 15.txt",
    ]
    
    cns_map = {}
    for filename in mapping_files:
        file_path = unicode_dir / filename
        if not file_path.exists():
            continue
            
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) >= 2:
                    cns_code, u_hex = parts[0], parts[1]
                    try:
                        cns_map[cns_code] = chr(int(u_hex, 16))
                    except ValueError:
                        continue
    return cns_map

def main():
    # 設定相對路徑
    base_dir = Path(__file__).resolve().parent
    unicode_dir = base_dir / "MapingTables" / "Unicode"
    big5e_file = base_dir / "MapingTables" / "Big5" / "CNS2BIG5_Big5E.txt"
    output_file = base_dir / "4_big5e_newline.txt"

    print("正在讀取 Unicode 對照表...")
    cns_map = load_cns_to_unicode(unicode_dir)

    print("正在轉換 Big5E 字元...")
    chars = []
    with open(big5e_file, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 2:
                cns_code = parts[0]
                char = cns_map.get(cns_code)
                if char:
                    chars.append(char)

    # 輸出純字元（一行一字)
    with open(output_file, "w", encoding="utf-8") as f_out:
        f_out.write("\n".join(chars) + "\n")

    print(f"完成！共抓出 {len(chars)} 個 Big5E 字元，已輸出至: {output_file.name}")

if __name__ == "__main__":
    main()
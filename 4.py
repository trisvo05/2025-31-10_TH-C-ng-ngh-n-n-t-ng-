
import random

free_blocks = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
files = {}

def create_file(filename, n_blocks, method):
    global free_blocks
    if n_blocks > len(free_blocks):
        print("Không đủ block trống!")
        return
    
    if method == "linked":
        allocated = random.sample(free_blocks, n_blocks)
        for b in allocated:
            free_blocks.remove(b)
        linked = {allocated[i]: allocated[i+1] if i+1 < len(allocated) else None for i in range(len(allocated))}
        files[filename] = {"method": "linked", "blocks": linked}
        print(f"Tạo file {filename} (Linked):", linked)

    elif method == "indexed":
        allocated = random.sample(free_blocks, n_blocks + 1)
        index_block = allocated[0]
        data_blocks = allocated[1:]
        for b in allocated:
            free_blocks.remove(b)
        files[filename] = {"method": "indexed", "index": index_block, "data": data_blocks}
        print(f"Tạo file {filename} (Indexed): Index Block {index_block}, Data Blocks {data_blocks}")

def read_file(filename):
    if filename not in files:
        print("File không tồn tại")
        return
    file = files[filename]
    if file["method"] == "linked":
        print(f"File {filename} (Linked):")
        for k, v in file["blocks"].items():
            print(f"Block {k} -> {v}")
    else:
        print(f"File {filename} (Indexed): Index {file['index']} -> Data {file['data']}")

def delete_file(filename):
    global free_blocks
    if filename not in files:
        print("File không tồn tại")
        return
    file = files.pop(filename)
    if file["method"] == "linked":
        free_blocks.extend(file["blocks"].keys())
    else:
        free_blocks.extend([file["index"]] + file["data"])
    free_blocks.sort()
    print(f"Đã xóa file {filename}. Block trống hiện tại: {free_blocks}")

if __name__ == "__main__":
    while True:
        print("\n--- MENU ---")
        print("1. Tạo file (Linked Allocation)")
        print("2. Tạo file (Indexed Allocation)")
        print("3. Đọc file")
        print("4. Xóa file")
        print("5. Xem block trống")
        print("0. Thoát")
        ch = input("Chọn: ")
        if ch == "1":
            f = input("Tên file: ")
            n = int(input("Số block: "))
            create_file(f, n, "linked")
        elif ch == "2":
            f = input("Tên file: ")
            n = int(input("Số block: "))
            create_file(f, n, "indexed")
        elif ch == "3":
            read_file(input("Tên file: "))
        elif ch == "4":
            delete_file(input("Tên file: "))
        elif ch == "5":
            print("Block trống:", free_blocks)
        elif ch == "0":
            break

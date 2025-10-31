
PAGE_SIZE = 1024  # 1KB
page_table = {0: 3, 1: 7, 2: 1, 3: 5}
NUM_FRAMES = 8

def logical_to_physical(logical_address):
    page_number = logical_address // PAGE_SIZE
    offset = logical_address % PAGE_SIZE
    print(f"Số hiệu trang: {page_number}, Offset: {offset}")
    
    if page_number not in page_table:
        print("Lỗi: Page Fault (Trang không tồn tại)")
        return
    
    frame_number = page_table[page_number]
    physical_address = frame_number * PAGE_SIZE + offset
    print(f"Địa chỉ vật lý: {physical_address}")

if __name__ == "__main__":
    logical_address = int(input("Nhập địa chỉ logic (theo byte): "))
    logical_to_physical(logical_address)

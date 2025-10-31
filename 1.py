
def first_fit(memory_blocks, process_size):
    for i in range(len(memory_blocks)):
        if memory_blocks[i] >= process_size:
            print(f"Tiến trình được cấp phát vào vùng {i} (dung lượng {memory_blocks[i]} MB)")
            memory_blocks[i] -= process_size
            return memory_blocks
    print("Không đủ bộ nhớ (First Fit)")
    return memory_blocks

def best_fit(memory_blocks, process_size):
    best_index = -1
    min_diff = float('inf')
    for i in range(len(memory_blocks)):
        if memory_blocks[i] >= process_size and (memory_blocks[i] - process_size) < min_diff:
            min_diff = memory_blocks[i] - process_size
            best_index = i
    if best_index != -1:
        print(f"Tiến trình được cấp phát vào vùng {best_index} (dung lượng {memory_blocks[best_index]} MB)")
        memory_blocks[best_index] -= process_size
    else:
        print("Không đủ bộ nhớ (Best Fit)")
    return memory_blocks

def worst_fit(memory_blocks, process_size):
    worst_index = -1
    max_diff = -1
    for i in range(len(memory_blocks)):
        if memory_blocks[i] >= process_size and (memory_blocks[i] - process_size) > max_diff:
            max_diff = memory_blocks[i] - process_size
            worst_index = i
    if worst_index != -1:
        print(f"Tiến trình được cấp phát vào vùng {worst_index} (dung lượng {memory_blocks[worst_index]} MB)")
        memory_blocks[worst_index] -= process_size
    else:
        print("Không đủ bộ nhớ (Worst Fit)")
    return memory_blocks

if __name__ == "__main__":
    memory = [3, 8, 7, 10]
    print("Vùng nhớ ban đầu:", memory)
    size = int(input("Nhập kích thước tiến trình cần cấp phát (MB): "))
    print("\n--- First Fit ---")
    first_fit(memory.copy(), size)
    print("\n--- Best Fit ---")
    best_fit(memory.copy(), size)
    print("\n--- Worst Fit ---")
    worst_fit(memory.copy(), size)

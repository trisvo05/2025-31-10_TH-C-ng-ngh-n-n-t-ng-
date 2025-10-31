
def fifo(pages, frames):
    memory = []
    faults = 0
    for p in pages:
        if p not in memory:
            faults += 1
            if len(memory) < frames:
                memory.append(p)
            else:
                memory.pop(0)
                memory.append(p)
        print(f"Truy cập {p} -> Bộ nhớ: {memory}")
    print(f"Tổng số lỗi trang (FIFO): {faults}")

def lru(pages, frames):
    memory = []
    faults = 0
    recent = []
    for p in pages:
        if p not in memory:
            faults += 1
            if len(memory) < frames:
                memory.append(p)
            else:
                lru_page = recent.pop(0)
                memory.remove(lru_page)
                memory.append(p)
        else:
            recent.remove(p)
        recent.append(p)
        print(f"Truy cập {p} -> Bộ nhớ: {memory}")
    print(f"Tổng số lỗi trang (LRU): {faults}")

if __name__ == "__main__":
    pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3]
    frames = 3
    print("Dãy trang:", pages)
    fifo(pages, frames)
    print()
    lru(pages, frames)

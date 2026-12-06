"""Chương trình menu dòng lệnh tách chuỗi tìm kiếm Điện Máy Xanh. Chạy: python main.py"""
from tach_tu_khoa import make_keywords, normalize, count_fast, best_split, add_keyword, benchmark

REPEATS = (6, 8, 10)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - TÁCH CHUỖI TÌM KIẾM =====")
    print("1. Tách chuỗi tìm kiếm")
    print("2. Thêm từ khóa")
    print("3. Xem từ điển")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    keywords = make_keywords()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            raw = input("Chuỗi tìm kiếm: ")
            try:
                text = normalize(raw)
                k = count_fast(text, keywords)
                if k == 0:
                    print("Không tách được: có đoạn chưa có trong từ điển.")
                else:
                    split_res = best_split(text, keywords)
                    suggestion = " ".join(split_res) if split_res else ""
                    print(f"Có {k} cách tách. Gợi ý: {suggestion}")
            except ValueError as e:
                print(f"Lỗi: {e}")
                
        elif choice == "2":
            raw = input("Từ khóa mới: ")
            try:
                w = add_keyword(keywords, raw)
                print(f"Đã thêm {w}. Từ điển có {len(keywords)} từ.")
            except ValueError as e:
                print(f"Lỗi: {e}")
                
        elif choice == "3":
            sorted_kw = sorted(keywords)
            print(", ".join(sorted_kw))
            
        elif choice == "4":
            print("số lần lặp | bản cũ (ms) | bản mới (ms)")
            rows = benchmark(REPEATS)
            for r in rows:
                print(f"{r[0]} | {r[1]:.1f} | {r[2]:.2f}")
                
        elif choice == "5":
            print("Đã lưu từ điển. Tạm biệt!")
            break
            
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
"""Nghiệp vụ tách chuỗi tìm kiếm viết liền không dấu thành từ khóa, cho ô tìm kiếm của Điện Máy Xanh.

Khách hay gõ liền không dấu, ví dụ "tainghebluetooth". Hệ thống tách chuỗi thành dãy từ khóa có trong từ điển
(từ khóa là chuỗi chữ cái thường a-z). Một "cách tách" là một dãy từ khóa ghép lại đúng bằng chuỗi.
"""
import timeit
from functools import lru_cache

SAMPLE_KEYWORDS = ["tai", "nghe", "tainghe", "blue", "tooth", "bluetooth", "sac", "du", "phong", "duphong",
                   "sacduphong", "khong", "day", "khongday", "loa", "may", "tinh", "maytinh"]


def make_keywords():
    """Có sẵn. Trả về bản sao từ điển mẫu."""
    return SAMPLE_KEYWORDS[:]


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng, đổi chữ thường; chuỗi rỗng hoặc có ký tự ngoài a-z báo ValueError."""
    text = "".join(text.split()).lower()
    if not text or not all("a" <= ch <= "z" for ch in text):
        raise ValueError("Chuỗi chỉ được gồm chữ cái a-z không dấu")
    return text


def count_slow(text, keywords):
    """Có sẵn. Bản cũ đang chạy, KHÔNG sửa. Số cách tách text thành dãy từ khóa trong keywords."""
    if text == "":
        return 1
    total = 0
    for word in keywords:
        if text.startswith(word):
            total += count_slow(text[len(word):], keywords)
    return total


def count_fast(text, keywords):
    kw_tuple = tuple(keywords)

    @lru_cache(maxsize=None)
    def _count(sub_text):
        if sub_text == "":
            return 1
        total = 0
        for word in kw_tuple:
            if sub_text.startswith(word):
                total += _count(sub_text[len(word):])
        return total

    return _count(text)


def best_split(text, keywords):
    kw_tuple = tuple(keywords)

    @lru_cache(maxsize=None)
    def _solve(sub_text):
        if sub_text == "":
            return []
        res = None
        for word in kw_tuple:
            if sub_text.startswith(word):
                sub_res = _solve(sub_text[len(word):])
                if sub_res is not None:
                    candidate = [word] + sub_res
                    if res is None:
                        res = candidate
                    else:
                        if len(candidate) < len(res):
                            res = candidate
                        elif len(candidate) == len(res) and candidate < res:
                            res = candidate
        return res

    return _solve(text)


def add_keyword(keywords, text):
    try:
        word = normalize(text)
    except ValueError:
        raise ValueError("Từ khóa phải gồm 2 đến 20 chữ cái a-z")
    
    if len(word) < 2 or len(word) > 20:
        raise ValueError("Từ khóa phải gồm 2 đến 20 chữ cái a-z")
    
    if word in keywords:
        raise ValueError(f"Từ khóa {word} đã có")
    
    keywords.append(word)
    return word


def benchmark(repeats, number=1):
    kw = make_keywords()
    res = []
    for k in repeats:
        text = "sacduphong" * k
        t_slow = timeit.timeit(lambda: count_slow(text, kw), number=number) * 1000 / number
        t_fast = timeit.timeit(lambda: count_fast(text, kw), number=number) * 1000 / number
        res.append((k, t_slow, t_fast))
    return res
"""Bộ tự kiểm tra cục bộ cho bài Vietjet Air."""
import subprocess, sys
from len_may_bay import *

def test():
    p = make_passengers()
    assert parse_seat(" 31f ") == (31,"F") and group_rank(" skyboss ") == 1
    assert check_in(p,"vj1007","thường","25d") == "VJ1007"
    try: check_in(p,"vj1002","Thường","30A"); assert False
    except ValueError: pass
    assert [x[0] for x in boarding_order(p)] == ["VJ1004","VJ1002","VJ1006","VJ1005","VJ1003","VJ1007","VJ1001"]
    assert board(p,"2") == ["VJ1004","VJ1002"]
    assert len(p) == 5
    for bad in ("0","99","x"):
        try: board(p,bad); assert False
        except ValueError: pass
    print("ĐẠT | Kiểm tra ghế, nhóm, check-in, thứ tự và mời khách")
    run = subprocess.run([sys.executable,"main.py"], input="1\n4\n", text=True, capture_output=True, timeout=5)
    assert "1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B" in run.stdout
    print("ĐẠT | Chạy thử menu")

if __name__ == "__main__":
    test()

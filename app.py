HOC_PHI = 50000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]

def tim_lop(ma_lop):
    for item in lop:
        if item["ma"] == ma_lop:
            return item
    return None

def dang_ky(ma_lop, ma_sv):
    lop_hoc = tim_lop(ma_lop)
    if lop_hoc is None:
        return False
    if len(lop_hoc["ds_sv"]) >= lop_hoc["si_so"] or ma_sv in lop_hoc["ds_sv"]:
        return False
    lop_hoc["ds_sv"].append(ma_sv)
    return True

def xem_lop():
    tong = 0
    for item in lop:
        so_sv = len(item["ds_sv"])
        print(f'{item["ma"]} - {item["ten"]}: {so_sv}/{item["si_so"]}')
        tong += so_sv * HOC_PHI
    return tong

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    cu = tim_lop(lop_cu)
    moi = tim_lop(lop_moi)
    if cu is None or moi is None or ma_sv not in cu["ds_sv"]:
        return False
       if len(moi["ds_sv"]) >= moi["si_so"] or ma_sv in moi["ds_sv"]:
        return False
    cu["ds_sv"].remove(ma_sv)
    moi["ds_sv"].append(ma_sv)
    return True

if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
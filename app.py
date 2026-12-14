HOC_PHI = 60000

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
    thong_tin_lop = tim_lop(ma_lop)
    if thong_tin_lop is None:
        return False
    if len(thong_tin_lop["ds_sv"]) >= thong_tin_lop["si_so"]:
        return False
    if ma_sv in thong_tin_lop["ds_sv"]:
        return False

    thong_tin_lop["ds_sv"].append(ma_sv)
    return True


def xem_lop():
    tong_hoc_phi = 0
    for item in lop:
        so_sv = len(item["ds_sv"])
        print(f"{item['ma']} - {item['ten']}: {so_sv}/{item['si_so']}")
        tong_hoc_phi += so_sv * HOC_PHI
    return tong_hoc_phi


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    if lop_cu == lop_moi:
        return False

    thong_tin_lop_cu = tim_lop(lop_cu)
    thong_tin_lop_moi = tim_lop(lop_moi)

    if thong_tin_lop_cu is None or thong_tin_lop_moi is None:
        return False
    if ma_sv not in thong_tin_lop_cu["ds_sv"]:
        return False
    if len(thong_tin_lop_moi["ds_sv"]) >= thong_tin_lop_moi["si_so"]:
        return False
    if ma_sv in thong_tin_lop_moi["ds_sv"]:
        return False

    thong_tin_lop_cu["ds_sv"].remove(ma_sv)
    thong_tin_lop_moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    print("ĐK L01 SV01:", dang_ky("L01", "25S1020001"))
    print("ĐK L01 SV02:", dang_ky("L01", "25S1020002"))
    print("ĐK L01 đầy:", dang_ky("L01", "25S1020003"))
    print("Tổng học phí:", xem_lop())
    print("Chuyển L01 -> L02:", chuyen_lop("25S1020001", "L01", "L02"))
    print("Tổng học phí sau chuyển:", xem_lop())

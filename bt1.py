so_chi_nhanh = 3
so_thang = 3
ket_qua = ""

for chi_nhanh in range(1, so_chi_nhanh + 1):

    for thang in range(1, so_thang + 1):

        doanh_thu = int(input(f'Nhập doanh thu chi nhánh {chi_nhanh}, tháng {thang}:'))
        ket_qua += (f'Chinh nhánh {chi_nhanh}, tháng {thang}: {doanh_thu} triệu đồng \n')
    print()

print(ket_qua)
    
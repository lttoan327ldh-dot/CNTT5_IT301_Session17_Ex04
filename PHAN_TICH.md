# PHÂN TÍCH – BÀI 4: VIETJET AIR

## 1. Dữ liệu và chức năng

Mỗi hành khách có dạng `[mã vé, nhóm, ghế]`. Mã vé theo mẫu `VJ` và 4 chữ số. Nhóm và ghế được chuẩn hóa về cách viết thống nhất.

| Chức năng | Input | Output / xử lý |
|---|---|---|
| Xem thứ tự | Không có | In danh sách đã xếp trên bản sao; danh sách rỗng in `Không còn khách chờ`. |
| Check-in | Mã vé, nhóm, ghế | Thêm hành khách nếu mã, nhóm, ghế hợp lệ và không trùng. |
| Mời khách | Số lượng k | Lấy k khách đầu theo thứ tự ưu tiên, xóa khỏi danh sách chờ, trả danh sách mã. |
| Thoát | 4 | In số khách còn chờ và kết thúc. |

## 2. Kiểm tra và các trường hợp biên

- Mã vé phải khớp `VJ` + đúng 4 chữ số; chuẩn hóa chữ hoa.
- Mã đã check-in bị từ chối.
- Nhóm chỉ nhận `Hỗ trợ đặc biệt`, `SkyBoss`, `Thường`, không phân biệt hoa thường.
- Ghế phải có hàng 1–40 và chữ A–F; chuẩn hóa chữ hoa. Ghế trùng bị từ chối.
- Thứ tự kiểm tra check-in: mã vé, mã trùng, nhóm, định dạng ghế, ghế trùng.
- Số khách mời phải là số nguyên từ 1 đến số khách hiện đang chờ. Lỗi không xóa bất kỳ khách nào.
- Xem thứ tự chỉ sắp xếp bản sao; dữ liệu check-in gốc không thay đổi.

## 3. Khóa so sánh ba tiêu chí

Khóa của một hành khách là:

`(hạng_nhóm, -hàng_ghế, chữ_ghế)`

- Hạng nhóm: Hỗ trợ đặc biệt = 0, SkyBoss = 1, Thường = 2 (tăng dần).
- Hàng ghế dùng số âm để hàng lớn hơn đứng trước (giảm dần).
- Chữ ghế tăng dần theo thứ tự A, B, C, D, E, F.

So sánh tuple theo thứ tự từ trái sang phải sẽ áp dụng đúng cả ba tiêu chí.

## 4. Insertion Sort

1. Sao chép danh sách hành khách.
2. Coi phần tử đầu tiên là đoạn đã có thứ tự.
3. Lần lượt lấy khách tại vị trí `i` làm `current`.
4. Dịch các khách đứng trước có khóa lớn hơn sang phải.
5. Chèn `current` vào vị trí trống.
6. Kết thúc khi đã xét hết danh sách.

Lưu đồ dạng chữ:

```text
Bắt đầu
   |
Sao chép danh sách
   |
i = 1
   |
i < n? -- Không --> Trả danh sách mới
   |
  Có
   |
current = phần tử i; j = i - 1
   |
j >= 0 và key(j) > key(current)?
   | Có
Dịch phần tử j sang phải; j = j - 1
   |________________ lặp điều kiện
   |
  Không
   |
Chèn current tại j + 1
   |
i = i + 1
   |________________ quay lại i < n
```

## 5. Chạy tay trên 6 khách mẫu

Viết tắt `mã(nhóm, ghế)`; khóa nhóm là Hỗ trợ = 0, SkyBoss = 1, Thường = 2.

- Ban đầu: `VJ1001(Thường,12C), VJ1002(SkyBoss,2A), VJ1003(Thường,31F), VJ1004(Hỗ trợ,18B), VJ1005(Thường,31A), VJ1006(SkyBoss,1C)`.
- Chèn VJ1002: đứng trước VJ1001 vì SkyBoss ưu tiên hơn.
  `VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006`
- Chèn VJ1003: nhóm Thường vẫn sau SkyBoss; hàng 31 lớn hơn 12 nên VJ1003 đứng trước VJ1001.
  `VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006`
- Chèn VJ1004: Hỗ trợ đặc biệt đứng đầu.
  `VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006`
- Chèn VJ1005: cùng nhóm Thường và hàng 31; ghế A trước F.
  `VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006`
- Chèn VJ1006: SkyBoss đứng sau VJ1002 vì hàng 1 nhỏ hơn hàng 2; vẫn trước nhóm Thường.
  `VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001`

## 6. Mã giả

```text
result = bản sao sâu của passengers
for i từ 1 đến n-1:
    current = result[i]
    j = i - 1
    while j >= 0 và key(result[j]) > key(current):
        result[j+1] = result[j]
        j = j - 1
    result[j+1] = current
trả result
```

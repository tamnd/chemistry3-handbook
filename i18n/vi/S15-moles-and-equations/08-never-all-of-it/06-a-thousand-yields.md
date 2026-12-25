---
title: Một nghìn hiệu suất
source: content/S15-moles-and-equations/08-never-all-of-it/06-a-thousand-yields.md
source_hash: f46c355c
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Đây là bài thực hành trên giấy. Một chương trình nhỏ đã tính các đáp số, và chưa có người nào đi qua từng bước.

## Câu hỏi

Các nhà hoá học thu được hiệu suất bao nhiêu? Một cơ sở dữ liệu có hàng nghìn phản ứng lấy từ các bằng sáng chế mà Hoa Kỳ cấp năm 1976 [@ord1976; @kearnes2021]. Một chương trình đã đọc các bằng sáng chế ấy và ghi lại hiệu suất. Với 2333 sản phẩm, nó tìm được một con số tính theo phần trăm.

Chưa có ai so các con số này với những trang in. Vì vậy một vài con số có thể sai.

Hãy đoán trước. Phần lớn hiệu suất nằm giữa ______ và ______ phần trăm.

::: lab lab:yld-thousand-yields (Bốn mươi hiệu suất đếm bằng tay) {kind=data data=P1/ord-yields}

Bạn cần bút chì, thước kẻ và khoảng 30 phút. Một chương trình đã chọn ngẫu nhiên 40 hiệu suất này trong số 2333. Chúng tính theo phần trăm.

| | | | | | | | | | |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 72 | 78 | 92 | 34 | 89 | 36,6 | 95 | 88,8 | 32 | 30 |
| 49 | 92,1 | 91 | 91 | 59 | 62 | 52,3 | 65,5 | 51 | 9,6 |
| 16 | 88 | 92 | 55 | 100 | 99 | 85 | 80,3 | 11,7 | 84 |
| 95 | 67,9 | 55 | 53,2 | 28 | 81 | 57 | 74 | 76 | 53,8 |

1. Đếm xem có bao nhiêu hiệu suất từ 0 đến dưới 10, từ 10 đến dưới 20, và cứ thế. Hiệu suất 20 thuộc về thanh bắt đầu ở 20. Hiệu suất 100 vào thanh cuối cùng.
2. Kiểm tra số đếm: tất cả các thanh cộng lại phải là 40.
3. Vẽ các thanh vào @fig:yld-data-lab-yields.
4. Xếp 40 con số theo thứ tự, trong đầu hoặc trên giấy. Điểm giữa nằm giữa hai con số nào?
5. Trong 40 con số có bao nhiêu con số từ 90 trở lên? Hãy nói bằng phần trăm.
6. So sánh với @sec:yld-all-of-them. Mẫu nhỏ của bạn có cho một hình ảnh đúng về toàn bộ không?

:::

::: figure fig:yld-data-lab-yields {fig=s15-08-data-lab-yields width=1}
Các trục còn trống cho bước 3. Cứ mười phần trăm thì có một chỗ.
:::

## Toàn bộ {#sec:yld-all-of-them}

Hãy vẽ xong các thanh của bạn trước khi đọc tiếp.

| Hiệu suất, phần trăm | 40 số của bạn | Cả 2333 số |
| --- | ---: | ---: |
| 0 đến dưới 10 | 1 | 57 |
| 10 đến dưới 20 | 2 | 51 |
| 20 đến dưới 30 | 1 | 84 |
| 30 đến dưới 40 | 4 | 117 |
| 40 đến dưới 50 | 1 | 216 |
| 50 đến dưới 60 | 8 | 277 |
| 60 đến dưới 70 | 3 | 315 |
| 70 đến dưới 80 | 4 | 392 |
| 80 đến dưới 90 | 7 | 365 |
| 90 đến 100 | 9 | 446 |
| hơn 100 | 0 | 13 |

Điểm giữa của 40 con số nằm giữa 67,9 và 72, còn điểm giữa của toàn bộ là 70. Chín trong 40 con số từ 90 trở lên. Đó là 22,5 phần trăm. Trong toàn bộ, khoảng 20 phần trăm từ 90 trở lên.

Các thanh của mẫu nhỏ lên xuống nhiều hơn. Thanh này có 4 mà thanh kế bên có 1. Với 40 con số thì đó là ngẫu nhiên. Danh sách lớn đều đặn hơn nhiều.

## Mười ba con số không thể có

Mười ba hiệu suất ở trên 100 phần trăm. Chúng đi từ 101 đến 140, và có một con số là 239. Bạn biết bây giờ nhà hoá học phải hỏi gì: bột còn ướt, bột bị bẩn, hay lời hứa sai?

Ở đây có thêm câu hỏi thứ tư: *chương trình có đọc đúng trang giấy không?* Có thể nó đã tìm thấy một con số mang nghĩa khác. Chỉ có người cầm bằng sáng chế trong tay mới nói được.

## Một mẫu không công bằng

Người ta viết bằng sáng chế để bảo vệ một thứ đã thành công. Ai lại ghi ra chín mươi lần thử chỉ cho một thứ nhựa nâu? Vì vậy những hiệu suất này không cho biết chuyện xảy ra trong mọi phòng thí nghiệm. Chúng cho biết điều người ta muốn in ra.

Ở nơi khác cũng vậy. Những tấm ảnh người ta cho bạn xem không phải là một mẫu công bằng của mọi tấm ảnh họ có. Khi thấy một danh sách thành công, hãy hỏi về những lần thất bại.

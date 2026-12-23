---
title: Hai danh sách cũ
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/08-chains-and-branches/08-two-old-lists.md
source_hash: 134edfba
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần bảng số dưới đây, một tờ giấy và một máy tính bỏ túi. Các con số được gõ lại hai lần từ các trang của hai bài báo cũ, rồi một chương trình so hai bản gõ với nhau. Chưa có người nào đối chiếu chúng với hai bài báo, và cũng chưa có người nào làm bài này.

## Câu hỏi

Năm 1875 và năm 1931, người ta đếm các alkane mà không có máy tính. Trong bảng dưới đây có ba con số sai. Bạn có tìm ra chúng không, và có nói được ai đúng mà không cần tra cứu không?

::: lab lab:chn-1931 (Ba con số sai) {kind=data data=alkane-counts-1931}

**Bảng số liệu.** Đây là số alkane như Arthur Cayley in năm 1875 [@cayley1875], và như Henry Henze và Charles Blair in năm 1931 [@henze1931]. Cayley dừng ở 13 carbon.

| Số carbon | 1875 | 1931 | | Số carbon | 1931 |
| --- | --- | --- | --- | --- | --- |
| 5 | 3 | 3 | | 13 | 802 |
| 6 | 5 | 5 | | 14 | 1858 |
| 7 | 9 | 9 | | 15 | 4347 |
| 8 | 18 | 18 | | 16 | 10 359 |
| 9 | 35 | 35 | | 17 | 24 894 |
| 10 | 75 | 75 | | 18 | 60 523 |
| 11 | 159 | 159 | | 19 | 147 284 |
| 12 | 357 | 355 | | 20 | 366 319 |
| 13 | 799 | 802 | | | |

**Việc của bạn.**

1. **Đặt cạnh nhau.** Hai danh sách khác nhau ở đâu? Lúc này bạn chưa thể biết ở đó danh sách nào sai.
2. **Các tỉ số.** Lấy mỗi số của năm 1931 chia cho số đứng trước nó, từ 14 đến 20 carbon. Giữ bốn chữ số sau dấu phẩy.
3. **Bước lạ.** Ghi lại mỗi tỉ số lớn hơn tỉ số trước nó bao nhiêu. Một con số trong danh sách làm hỏng hai tỉ số. Đó là số nào?
4. **Sửa.** Đổi một chữ số của số ấy, sao cho các tỉ số lại tăng đều.
5. **Cùng phép thử cho năm 1875.** Tính các tỉ số ở 12 và ở 13 carbon, trước hết với các số của Cayley, rồi với các số của năm 1931. Phép thử này có cho bạn biết ai đúng không?
6. **Tự mình đếm.** Bây giờ hãy đếm các alkane chín carbon theo cách mà Henze và Blair làm với những trường hợp như thế. Chất nào trong số đó cũng có một *carbon ở giữa*: không nhánh nào trên nó có hơn bốn carbon. Còn lại tám carbon cho bốn nhánh của nó. Hãy viết mọi cách tách 8 thành bốn số từ 0 đến 4, không kể thứ tự. Có tám cách.
7. **Từ số carbon đến số loại.** Nhánh một hay hai carbon có một dạng, nhánh ba carbon có hai dạng, và nhánh bốn carbon có bốn dạng (@fig:chn-branch-counts). Hãy tìm xem mỗi cách trong tám cách ấy ứng với bao nhiêu alkane, rồi cộng lại.

:::

## So sánh

Hãy làm xong phần của bạn trước đã. Các tỉ số nằm trong @fig:chn-lab-ratios.

::: figure fig:chn-lab-ratios {fig=f4-08-lab-ratios width=1}
Mỗi số của năm 1931 chia cho số đứng trước nó. Hai dấu chéo tính từ số của 19 carbon như đã in, các vòng tròn rỗng tính từ số đã sửa.
:::

| Số carbon | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tỉ số, như đã in | 2,3167 | 2,3396 | 2,3830 | 2,4031 | 2,4312 | 2,4335 | 2,4872 |
| Tỉ số, đã sửa | 2,3167 | 2,3396 | 2,3830 | 2,4031 | 2,4312 | 2,4500 | 2,4704 |

- **Lỗi in.** Từ 17 đến 18 carbon, tỉ số tăng 0,028, rồi tăng 0,002, rồi tăng 0,054. Nếu số của 19 carbon quá nhỏ thì tỉ số ở 19 quá thấp và tỉ số ở 20 quá cao. Với 148 284, hai bước cuối là 0,019 và 0,020. Phép đếm của chính chúng tôi cũng cho 148 284. Sai một chữ số thì trông giống lỡ tay khi viết hoặc khi xếp chữ, và chúng tôi không biết ai đã lỡ tay.
- **Phép thử không nói gì.** Ở 12 và 13 carbon, các số của năm 1875 cho 2,2453 và 2,2381, còn các số của năm 1931 cho 2,2327 và 2,2592. Tỉ số của những con số nhỏ thì đằng nào cũng nhảy lên nhảy xuống. Sai 2 trong 355 thì lẫn vào những bước nhảy ấy, và không đồ thị trơn nào chỉ nó ra cho bạn.
- **Phép đếm của bạn.** @fig:chn-lab-nonanes có tám cách, với 35 alkane. Nếu bạn được 31, hãy nhìn hàng đầu tiên. Hai nhánh bốn carbon, mỗi nhánh có bốn loại, tạo thành mười cặp: bốn cặp có hai nhánh giống nhau và sáu cặp có hai nhánh khác nhau.
- **Ai đúng.** Làm theo cách của hai bước cuối cho 12 carbon, bạn được 355. Vậy các lỗi ở 12 và 13 nằm trong danh sách năm 1875.

::: figure fig:chn-lab-nonanes {fig=f4-08-lab-nonanes width=1}
Chín carbon của một nonane: một ở giữa và tám trong các nhánh. Mỗi hàng là một cách chia tám carbon ấy.
:::

Ở đây bạn đã dùng hai phép thử, và mỗi phép nhìn ra một loại lỗi khác nhau. Tỉ số tìm ra một chữ số sai trong vài giây mà không cần biết gì về hoá học, nhưng chỉ ở đoạn mà dãy số tăng đều. Đếm lại từ đầu thì tìm được lỗi ở bất cứ đâu, và mất nhiều thời gian hơn hẳn.

Phép thử thứ ba trông có vẻ tốt mà vẫn có thể hỏng. Cũng trong năm 1875, Hugo Schiff đếm các alkane theo một cách khác, và với 12 carbon ông cũng được 357 [@henze1931]. Hai người khớp nhau, và cả hai đều sai. Henze và Blair kể chuyện này trong bài báo của mình. Một vài tổng của chính họ cũng không khớp với số trong các bài báo cũ hơn. Vì thế họ vẽ hết mọi alkane có 11, 12, 13 và 14 carbon rồi đếm các hình vẽ. Tất cả là 3174 cấu trúc trên giấy, và lần đếm nào cũng ra đúng con số mà công thức của họ đã nói.

## Thay đổi một điều

- Hãy đếm các decane. Một alkane có số carbon chẵn còn có thể có một *liên kết ở giữa*, với hai nửa, mỗi nửa năm carbon. Tám loại nửa tạo thành bao nhiêu cặp? Sau đó cộng thêm các alkane có carbon ở giữa, với những nhánh không quá bốn carbon.
- Hãy tự mình giải quyết câu hỏi của năm 1875. Với 12 carbon, có các cặp gồm hai nửa sáu carbon, và có 11 cách chia 11 carbon còn lại. Nhánh năm carbon có 8 loại và nhánh sáu carbon có 17 loại.
- Với 40 carbon, bài báo năm 1931 in 62 491 178 805 831. Chương trình của chúng tôi cho 62 481 801 147 341. Hai số lệch nhau chưa đến hai phần vạn. Phép thử bằng tỉ số có tìm ra điều này không? Bạn sẽ làm gì để biết số nào đúng?

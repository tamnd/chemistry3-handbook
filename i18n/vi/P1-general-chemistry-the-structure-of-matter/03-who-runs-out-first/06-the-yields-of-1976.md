---
title: Các hiệu suất của năm 1976
source: content/P1-general-chemistry-the-structure-of-matter/03-who-runs-out-first/06-the-yields-of-1976.md
source_hash: 0c57e551
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây, một cây bút chì và một máy tính bỏ túi. Các con số lấy từ cơ sở dữ liệu Open Reaction Database [@kearnes2021], và toàn bộ số liệu nằm trong thư mục dữ liệu của sách này.

## Câu hỏi

Một bằng sáng chế về một chất mới kể người ta đã làm ra chất ấy thế nào, và thường ghi cả hiệu suất. Một hiệu suất là chuyện của một ngày. Hai nghìn hiệu suất gộp lại thì nói lên điều gì?

::: lab lab:lim-yields (Hai nghìn hiệu suất) {kind=data data=ord-yields}

Một chương trình đã đọc các bằng sáng chế mà Hoa Kỳ cấp năm 1976 [@ord1976]. Nó ghi lại từng hiệu suất *in* trong bằng sáng chế. Chỗ nào có ghi khối lượng, nó còn tự *tính* lấy một hiệu suất. Bảng dưới đếm số sản phẩm theo từng bậc mười phần trăm. Hiệu suất đúng bằng 20 thì xếp vào cột "đến 20".

| Hiệu suất, phần trăm | đến 10 | đến 20 | đến 30 | đến 40 | đến 50 | đến 60 | đến 70 | đến 80 | đến 90 | đến 100 | trên 100 |
| --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số in | 63 | 57 | 90 | 127 | 226 | 276 | 348 | 365 | 390 | 378 | 13 |
| Số tính | 31 | 48 | 78 | 112 | 137 | 192 | 252 | 241 | 288 | 273 | 202 |

**Việc của bạn.**

1. **Hình dạng.** Vẽ cả hai hàng thành cột. Một nửa số sản phẩm nằm dưới trung vị, tức hiệu suất đứng chính giữa. Với mỗi hàng, trung vị rơi vào bậc nào?
2. **Ai vắng mặt?** Bao nhiêu phần của các hiệu suất in là 20 phần trăm hoặc thấp hơn? Nhà hoá học ít thất bại đến thế sao?
3. **Số tròn.** Trong các hiệu suất in, có 1888 số nguyên dưới 100, và 592 số trong đó tận cùng bằng 0 hoặc 5. Nếu mười chữ số cuối đều hay gặp như nhau thì theo bạn có bao nhiêu số như thế?
4. **Trên 100.** Các bằng sáng chế có 13 hiệu suất như vậy, chương trình có 202. Tinh thể ướt có giải thích được cả hai con số không?
5. **Hai trường hợp.** Hãy tìm ra chương trình đã làm gì. Ở trường hợp 1, một phân tử A biến thành một phân tử sản phẩm, còn B chỉ giúp sức. B không bị dùng hết. Ở trường hợp 2, hai phân tử A và một phân tử B tạo thành hai phân tử sản phẩm. Hãy tự tính cả hai hiệu suất.

| | A | B | sản phẩm | số in | số tính |
| ------ | ---------- | ---------- | ---------- | ------ | -------- |
| Trường hợp 1 | 49,9 mmol | 0,581 mmol | 42,5 mmol | 85 % | 7323 % |
| Trường hợp 2 | 1,519 mol | 0,749 mol | 1,495 mol | 100 % | 199,4 % |

:::

## So sánh

Hãy tự làm trước đã. Chúng tôi đếm bằng một chương trình ngắn, và @fig:lim-yields-of-many vẽ cả hai hàng.

::: figure fig:lim-yields-of-many {fig=p1-03-yields-of-many width=1}
Hai hàng của bảng. Mỗi cột là một bậc mười phần trăm, cột xanh gồm mọi hiệu suất trên 100.
:::

- **Hình dạng.** Cả hai hàng đều cao dần và cao nhất ở gần cuối. Trung vị của hiệu suất in là 70 phần trăm, của hiệu suất tính là 73.
- **Ai vắng mặt.** Có 120 trên 2333, tức 5 phần trăm. Nhưng bằng sáng chế chỉ trưng ra những gì làm được. Phản ứng chỉ cho toàn nhựa đen thì không có trong đó. Vậy đây là bức tranh của các hiệu suất đã in, không phải của mọi phản ứng mà người ta từng làm.
- **Số tròn.** Nếu đều nhau thì đó là hai trong mười chữ số, tức 378 số. Thực tế có 592. Có vẻ như một số tác giả đã làm tròn đến bội số gần nhất của 5, nên số in 75 có thể là 73 hay 77.
- **Trên 100.** Chương trình chẳng có tinh thể ướt nào của riêng nó. Nó đọc cùng những bằng sáng chế ấy, mà lại có số hiệu suất trên 100 nhiều gấp mười lăm lần. Phần lớn các hiệu suất này hẳn sinh ra từ cách nó tính.
- **Hai trường hợp.** Chương trình đã lấy lượng sản phẩm chia cho lượng chất nhỏ nhất trong danh sách. Ở trường hợp 1, đó là lượng của chất giúp sức, và $42{,}5/0{,}581$ là chừng 73. Chất phản ứng hết là A, và hiệu suất là $42{,}5/49{,}9$, tức 85 phần trăm. Ở trường hợp 2, hai thương là $1{,}519/2 = 0{,}760$ và $0{,}749/1 = 0{,}749$. Vậy B là chất phản ứng hết, đúng như chương trình nghĩ. Nhưng mỗi lần phản ứng cho *hai* phân tử sản phẩm. Lượng được hứa là 1,498 mol, và hiệu suất là 99,8 phần trăm.

@fig:lim-printed-and-computed vẽ mọi sản phẩm có đủ hai hiệu suất. Với 466 trong 569 sản phẩm, hai số chênh nhau không quá 5 điểm phần trăm. Những sản phẩm còn lại không rải đều. Có một hàng chấm ở số 2, nơi có trường hợp 2. Vài chấm trong đó có thể cũng do quên con số 2 như vậy, nhưng hình không chứng minh được cho từng chấm. Lại có những chấm ở 10 và ở 0,1. Lỗi nào làm một con số lớn gấp mười lần?

::: figure fig:lim-printed-and-computed {fig=p1-03-printed-and-computed width=0.86}
Hiệu suất tính chia cho hiệu suất in, với 569 sản phẩm có cả hai. Mỗi nấc đi lên là gấp mười lần.
:::

Vậy một cái máy đã đọc hàng nghìn bản hướng dẫn vẫn mắc đúng lỗi của @sec:wrong-ideas-about-the-limit. Nó lấy lượng chất nhỏ hơn mà không hỏi đến hệ số. Đáp số của nó trông cũng chính xác như mọi đáp số khác. Cách đề phòng thì vẫn như với tinh thể ướt. Hiệu suất trên 100 phần trăm là một tin báo.

## Thay đổi một điều

- Bỏ hết các hiệu suất trên 100 ở hàng thứ hai. Bây giờ hình dạng của nó có giống hàng thứ nhất không? Những lỗi nào của chương trình vẫn còn trong đó mà không có gì báo cho bạn?
- Giả sử một chuỗi có ba bước, bước nào cũng có hiệu suất bằng trung vị của hiệu suất in. Hiệu suất của cả chuỗi là bao nhiêu?
- Hãy hỏi một người hay nấu ăn hay làm đồ thủ công xem họ làm hỏng bao nhiêu lần. Rồi hỏi họ kể chuyện hỏng ấy cho người khác bao nhiêu lần.

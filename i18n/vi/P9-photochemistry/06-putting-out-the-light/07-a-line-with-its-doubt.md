---
title: Một đường thẳng với độ không đảm bảo của nó
source: content/P9-photochemistry/06-putting-out-the-light/07-a-line-with-its-doubt.md
source_hash: 3d627c23
translator: agent:vi-2026-12
reviewed_by: ""
---

Một máy tính cần chưa đến một giây cho một đường thẳng tốt nhất. Khi đó bạn biết độ dốc, nhưng bạn chưa *thấy* nó chắc đến đâu. Trong bài thực hành này, bạn đặt đường thẳng bằng một cái thước. Bạn không cần đèn và không cần khí, vì người khác đã đo các điểm [@link2025].

::: lab lab:qch-a-line-with-its-doubt (Ba vạch thẳng qua mười ba điểm) {kind=data data=acetone-helium}

Bạn cần một cây bút chì, một cái thước, một cục tẩy và một bản chép của lưới ô.

Bảng này có các điểm cho acetone ở 302 nm. Cột thứ nhất là helium, tính bằng đơn vị $10^{18}$ nguyên tử trong mỗi xentimét khối. Cột thứ hai là giá trị của kho dữ liệu, một chia cho một hiệu suất trên thang của nó. Cột thứ ba là độ không đảm bảo. Tất cả đã làm tròn đến hai chữ số sau dấu phẩy.

| Helium | Giá trị | Độ không đảm bảo | | Helium | Giá trị | Độ không đảm bảo |
| ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 0,03 | 0,36 | 0,02 | | 2,48 | 0,56 | 0,01 |
| 0,10 | 0,35 | 0,02 | | 3,30 | 0,60 | 0,02 |
| 0,16 | 0,36 | 0,02 | | 4,16 | 0,63 | 0,02 |
| 0,33 | 0,38 | 0,02 | | 4,99 | 0,76 | 0,02 |
| 0,65 | 0,39 | 0,01 | | 6,65 | 0,89 | 0,03 |
| 0,97 | 0,41 | 0,01 | | 8,24 | 1,05 | 0,03 |
| 1,66 | 0,53 | 0,02 | | | | |

1. *Vẽ các điểm* vào @fig:qch-lab-grid. Cho mỗi điểm một thanh, lên và xuống một đoạn bằng độ không đảm bảo của nó.
2. *Vạch tốt nhất.* Đặt thước sao cho các điểm nằm đều hết mức ở cả hai bên, trên suốt chiều dài. Kẻ một vạch mảnh. Đọc độ cao của nó ở số 0 và độ dốc của nó.
3. *Hai vạch ngoài cùng.* Xoay thước đến vạch dốc nhất mà vẫn chạm ít nhất 8 trong 13 thanh. Rồi làm như thế cho vạch thoải nhất. Đọc cả hai độ dốc và cả hai độ cao.
4. *Một con số cho đối tác.* Tính $K_\mathrm{SV}$ cho cả ba vạch: độ dốc chia cho độ cao ở số 0, nhân với 602 L/mol.
5. *Nói gọn trong một dòng:* $K_\mathrm{SV}$ = ______ L/mol, và ít nhất ______, và nhiều nhất ______.
6. *Bây giờ là 320 nm.* Đến @fig:qch-where-it-bends và nhìn dọc theo vạch của 320 nm từ trái sang phải. Viết + cho mỗi điểm nằm trên và − cho mỗi điểm nằm dưới. Bạn thấy gì?

:::

::: figure fig:qch-lab-grid {fig=p9-06-lab-grid width=1}
Lưới ô cho @lab:qch-a-line-with-its-doubt. Hãy chép lại trang này, hoặc vẽ lưới trên giấy kẻ ô.
:::

## So sánh {#sec:qch-lab-compare}

Đừng đọc tiếp trước khi bạn có ba con số của mình.

Đường thẳng tốt nhất theo tổng bình phương có độ cao 0,346 ± 0,007 và độ dốc 0,0814 ± 0,0024. Nó cho 142 L/mol. Nếu độ dốc của bạn nằm giữa 0,078 và 0,085 thì mắt bạn đã làm tốt.

Chúng tôi cho một chương trình thử mọi đường thẳng trên các con số đã làm tròn. Đường thoải nhất chạm 8 thanh có độ dốc 0,069, đường dốc nhất có 0,090. Các hằng số nằm giữa 117 và 164 L/mol. Không đường nào chạm quá 10 trong 13 thanh.

Vậy các đường ngoài cùng của bạn cách nhau xa hơn độ không đảm bảo của máy tính. Ai đúng? Hai bên trả lời hai câu hỏi khác nhau. Máy tính nói đường *tốt nhất* sẽ dời đi bao nhiêu nếu có người làm lại đúng công việc ấy, và nó tin các thanh sai số. Bạn thì hỏi những đường nào chưa phải là *không thể*. Để nhìn dữ liệu lần đầu, câu hỏi của bạn thận trọng hơn. Trong @ex:qch-acetone-line chúng tôi viết ± 10, ở khoảng giữa hai bên.

Còn ở 320 nm? Hàng dấu là sáu lần −, rồi mười một lần +, rồi ba lần −. Trên bản in, các điểm đầu nằm chồng lên nhau, nên có thể bạn đếm được ít hơn. Kiểu xếp thì vẫn thế. Nếu các điểm tản mát ngẫu nhiên quanh một đường thẳng, các dấu sẽ đổi thường xuyên. *Trước khi hỏi độ dốc chắc đến đâu, hãy hỏi xem có đường thẳng nào không.* Bạn có thể đặt một cái thước lên mọi thứ, và lần nào nó cũng cho một độ dốc.

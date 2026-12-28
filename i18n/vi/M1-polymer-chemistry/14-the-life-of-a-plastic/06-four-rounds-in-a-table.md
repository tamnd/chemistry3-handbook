---
title: Bốn vòng trong một bảng
source: content/M1-polymer-chemistry/14-the-life-of-a-plastic/06-four-rounds-in-a-table.md
source_hash: 08e8d8c7
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các câu trả lời dưới đây đến từ một chương trình. Chưa ai làm bài thực hành này cho chúng tôi.

## Câu hỏi {#sec:lif-lab-question}

Người làm chai hỏi độ nhớt, còn bạn muốn biết số nhát cắt. Bạn có thể đổi cái này thành cái kia không? Và hai dụng cụ có kể cùng một câu chuyện không? Các con số là số đo [@strakova2026], và chúng tôi đọc chúng từ những đồ thị của bài báo. Bạn cần một giờ, giấy, một máy tính bỏ túi, và một thư viện hoặc mạng internet cho bước 3.

| Số vòng | $M_\mathrm{n}$, g/mol | $M_\mathrm{w}$, g/mol | Độ nhớt đặc trưng, dL/g | Phần tinh thể, % |
| --- | --- | --- | --- | --- |
| 0 | 28 200 | 73 000 | 0,84 | 22,6 |
| 1 | 24 300 | 71 500 | 0,71 | 25,3 |
| 2 | 23 300 | 68 500 | 0,63 | 25,4 |
| 3 | 18 700 | 49 000 | 0,57 | 26,1 |
| 4 | 14 900 | 43 000 | 0,52 | 29,4 |

::: lab lab:lif-four-rounds (Số nhát cắt từ một độ nhớt) {kind=data data=M1/pet-four-rounds materials=none}

Độ nhớt đặc trưng đi theo một luỹ thừa của khối lượng mol: $[\eta] = K M^a$ (Chương 2, @sec:gnt-eight-samples).

1. *Đoán trước.* Độ nhớt đặc trưng giảm 38 phần trăm. Trung bình số đã giảm ít hơn, bằng, hay nhiều hơn thế?
2. Tính số nhát cắt cho mỗi mạch từ trung bình số, $q = M_\mathrm{n,0}/M_\mathrm{n} - 1$, cho từng vòng.
3. Tìm số mũ $a$ của PET. Bạn có thể tìm thấy nhiều hơn một giá trị. Ghi lại từng giá trị cùng nguồn, dung môi và nhiệt độ của nó. Nếu không tìm thấy giá trị nào, hãy lấy 0,5; 0,7 và 0,8, là khoảng dành cho các cuộn.
4. Đổi độ nhớt thành số nhát cắt: $q = ([\eta]_0/[\eta])^{1/a} - 1$. Bước này ngầm giả định điều gì về Đ?
5. Vẽ cả hai hàng $q$ theo số vòng, trên @fig:lif-datalab-table. Chúng có khớp nhau trong khoảng của $a$ không?
6. Phần tóm tắt của chính bài báo ấy nói 0,80 dL/g lúc đầu và 0,65 sau bốn vòng. Tính $q$ cả từ hai con số này.
7. Thanh sai số của trung bình số là khoảng 2000 g/mol về mỗi phía. $q$ của vòng 4 nằm giữa hai giá trị nào?
8. Viết một câu: "Sau bốn vòng, mỗi mạch đã nhận ... nhát cắt, và tôi chắc chắn về ..., nhưng không chắc về ...".

:::

::: figure fig:lif-datalab-table {fig=m1-14-datalab-table width=1}
Bảng trống và các trục cho bước 5.
:::

## Chúng tôi tìm thấy gì {#sec:lif-lab-found}

Hãy làm phần của bạn trước.

| Số vòng | $q$ từ $M_\mathrm{n}$ | $q$ từ $[\eta]$, $a = 0{,}5$ | $a = 0{,}7$ | $a = 0{,}8$ |
| --- | --- | --- | --- | --- |
| 1 | 0,16 | 0,40 | 0,27 | 0,23 |
| 2 | 0,21 | 0,78 | 0,51 | 0,43 |
| 3 | 0,51 | 1,17 | 0,74 | 0,62 |
| 4 | 0,89 | 1,61 | 0,98 | 0,82 |

*Khối lượng giảm nhiều hơn độ nhớt.* Trung bình số mất 47 phần trăm còn độ nhớt đặc trưng mất 38. Số mũ $a$ nhỏ hơn một, nên một độ nhớt che đi một phần của chỗ hỏng.

*Sau bốn vòng, hai bên khớp nhau.* Với 0,7 hoặc 0,8 thì độ nhớt nói 0,98 hoặc 0,82, và trung bình số nói 0,89. Thế là khớp tốt.

*Ở giữa thì không khớp.* Sau hai vòng, độ nhớt nói số nhát cắt gấp đôi, với mọi số mũ đến 0,8. Một trong hai hàng bị lệch, hoặc giả định của bước 4 không đứng vững. Ở bước ấy chúng ta coi như đám đông giữ nguyên hình dạng, để mọi trung bình giảm cùng một hệ số. Hãy nhìn bảng: từ vòng 0 đến vòng 2, trung bình khối chỉ giảm 6 phần trăm còn trung bình số giảm 17. Hình dạng đã thay đổi.

*Và bài báo không khớp với chính nó.* Với 0,80 và 0,65 của phần tóm tắt, ta được 0,51; 0,35 và 0,30 nhát cắt. Đó là một phần ba của điều mà đồ thị cho. Chúng tôi không biết cặp nào đúng. Còn một điều nữa cần biết: nhóm ấy đã không đo độ nhớt đặc trưng trong một dung dịch loãng. Họ tính nó từ tốc độ chảy của *khối nóng chảy*, bằng một công thức. Vậy nó là một phép đoán khéo về mạch chứ không phải một chiếc cân thứ hai.

*Chắc chắn đến đâu?* Với thanh sai số 2000 g/mol cho mỗi trung bình số, $q$ của vòng 4 nằm giữa 0,55 và 1,3. Vậy một câu trung thực sẽ là: "Sau bốn vòng, mỗi mạch đã nhận khoảng một nhát cắt. Tôi chắc chắn rằng con số ấy lớn hơn một phần ba và nhỏ hơn hai. Tôi không chắc các nhát cắt đã chia ra cho từng vòng như thế nào."

Đây có phải là một kết quả tồi không? Chúng tôi nghĩ đó là một kết quả tốt. Bài báo để mở, mọi đồ thị của nó đều có đó, nên bạn tìm được những chỗ chúng không khớp. Phần lớn các con số bạn gặp trên báo không cho bạn cơ hội này.

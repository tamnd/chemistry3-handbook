---
title: Một dung dịch đệm cho máu
source: content/P2-general-chemistry-reactions-and-energy/09-the-mixture-that-refuses-to-change/06-a-buffer-for-blood.md
source_hash: 88fe7a05
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần các bảng dưới đây và một máy tính bỏ túi có phím $\log_{10}$, sau đó là giấy kẻ ô hoặc một bảng tính. Hai chương trình, chạy lần lượt, đã gõ các bảng này từ ảnh chụp trang in, và hai lần gõ khớp nhau. Chưa có người nào so các bảng với bài báo.

## Câu hỏi

Bệnh viện đo pH của máu bằng một cái máy. Trước hết, cái máy ấy phải đọc một chất lỏng mà người ta đã biết pH. Chất lỏng này nên có pH gần 7,4, và nên ấm như cơ thể người. Ngồi ở bàn, với duy nhất phương trình của @sec:ratio-sets-ph, bạn có viết được công thức pha cho nó không?

Phương trình cần một acid có $\mathrm{p}K_\mathrm{a}$ gần 7,4, và trong @fig:buf-pick-a-partner có một acid như thế: $\ce{H2PO4-}$ với base của nó là $\ce{HPO4^2-}$. Roger Bates và S. F. Acree đã đo cặp này vào năm 1943 [@bates1943]. Năm 1961, Bates cùng hai người khác dùng nó làm ra một dung dịch chuẩn cho máu [@bower1961]. Vậy bạn có thể lập công thức bằng bài báo cũ, rồi mở bài báo mới ra xem mình làm tốt đến đâu.

::: lab lab:buf-phosphate (Lập công thức với năm 1943, kiểm tra với năm 1961) {kind=data data=phosphate-buffers-nbs}

Mọi việc ở đây chỉ làm với các con số. Bạn không cần đến phosphate.

**Có bỏ qua nhiệt độ được không?** @fig:buf-phosphate-pk2 cho thấy $\mathrm{p}K_\mathrm{a}$ của $\ce{H2PO4-}$ từ 0 đến 60 °C. Nó giảm, dừng lại ở gần 45 °C, rồi lại tăng. Ở 25 °C nó là 7,198, ở 35 °C là 7,185, và ở 40 °C là 7,182. Con số đứng sau dấu ± của mỗi giá trị là 0,001 hoặc 0,002.

::: figure fig:buf-phosphate-pk2 {fig=p2-09-phosphate-pk2 width=1}
(a) $\mathrm{p}K_\mathrm{a}$ của $\ce{H2PO4-}$ [@bates1943, Table 5]. Độ không đảm bảo nhỏ hơn cả dấu chấm. (b) Nó lệch khỏi giá trị ở 25 °C bao xa, bên cạnh ion ammonium của Chương 8 [@bates1949, Table 3].
:::

**Các hỗn hợp.** Cứ mỗi kilôgam nước có $m_1$ $\ce{NaH2PO4}$, một lượng $\ce{NaCl}$ cũng bằng thế, và $m_2$ $\ce{Na2HPO4}$ [@bates1943, Table 8]. Chúng tôi chọn tám trong mười sáu hỗn hợp.

| Hỗn hợp | $m_1$, mol/kg | $m_2$, mol/kg | pH ở 25 °C | pH ở 40 °C |
| --- | --- | --- | --- | --- |
| A1 | 0,09079 | 0,08961 | 6,634 | 6,603 |
| A3 | 0,05507 | 0,05435 | 6,711 | 6,680 |
| A4 | 0,03726 | 0,03678 | 6,766 | 6,735 |
| A5 | 0,03017 | 0,02977 | 6,793 | 6,766 |
| A11 | 0,018456 | 0,018122 | 6,854 | 6,832 |
| A6 | 0,010491 | 0,010354 | 6,921 | 6,808 |
| A14 | 0,008598 | 0,008442 | 6,940 | 6,918 |
| A16 | 0,004213 | 0,004137 | 7,003 | 6,982 |

**Việc của bạn.**

1. **Phương trình đơn giản.** Nó cho pH bao nhiêu với mỗi hỗn hợp ở 25 °C? Nó lệch với giá trị đo được bao xa, ở đầu bảng và ở cuối bảng?
2. **Một hằng số không đứng yên.** Biến đổi ngược phương trình, và tính $\mathrm{p}K' = \mathrm{pH} - \log_{10}(m_2/m_1)$ cho mỗi hàng. Đó là $\mathrm{p}K_\mathrm{a}$ mà hỗn hợp có vẻ như có.
3. **Đếm đám đông.** Lực ion $I$ cho biết dung dịch đông điện tích đến mức nào. Với mỗi loại ion, nhân nồng độ molan với bình phương điện tích của nó. Cộng tất cả lại, rồi lấy một nửa. Hãy chứng tỏ rằng ở đây $I = 2m_1 + 3m_2$. Vẽ $\mathrm{p}K'$ theo $\sqrt I$, rồi đặt một đường thẳng qua các điểm. Chúng có nằm trên đường thẳng ấy không?
4. **Một trục tốt hơn.** Tính $x = \sqrt I/(1 + 1{,}25\sqrt I)$ với bốn chữ số thập phân, rồi vẽ $\mathrm{p}K'$ theo $x$. Đường thẳng cắt trục ở đâu?
5. **Cột ấm.** Làm bước 4 cho 40 °C. Có một điểm không hợp với các điểm khác. Đó là điểm nào, và bạn xử lí nó ra sao?
6. **Công thức pha.** Trong một kilôgam nước, dung dịch chuẩn năm 1961 có \qty{0.008695}{mol} $\ce{KH2PO4}$ và \qty{0.03043}{mol} $\ce{Na2HPO4}$, ngoài ra không có muối nào khác. Hãy viết ra pH mà bạn dự đoán ở 25 °C và ở 38 °C. Trong khoảng từ 25 đến 40 °C, hãy tính theo tỉ lệ. Viết xong mới được đọc tiếp.

:::

## Hai cái trục ấy từ đâu ra

Một ion trong dung dịch muối không bơi giữa những láng giềng đồng đều. Quanh một ion âm, số ion dương nhiều hơn số ion âm một chút. Đám mây này làm năng lượng của ion thấp hơn một ít, và nó giữ một ion có hai điện tích chặt hơn hẳn một ion có một điện tích. Khi $\ce{H2PO4-}$ cho đi proton của mình, một điện tích của nó trở thành hai. Vậy đám đông các ion giúp nó nhường proton, và acid mạnh lên. Acid mạnh hơn thì có $\mathrm{p}K'$ thấp hơn. @fig:buf-ion-cloud vẽ hai đám mây.

::: figure fig:buf-ion-cloud {fig=p2-09-ion-cloud width=1}
Một ion có một điện tích và một ion có hai điện tích, mỗi ion ở trong đám mây của nó. Đây là sơ đồ, không đúng tỉ lệ: đám mây thật không có bờ, lúc nào cũng chuyển động, và tổng điện tích của nó đúng bằng điện tích của ion nhưng trái dấu. Nước không được vẽ.
:::

Peter Debye và Erich Hückel đã tính xem tác dụng ấy lớn bao nhiêu. Trong một dung dịch loãng, độ lệch tăng theo $\sqrt I$. Trong một dung dịch đông hơn, các ion không thể đến gần nhau như công thức cho dung dịch loãng tưởng, nên độ lệch tăng chậm hơn, và đó là việc của mẫu số $1 + 1{,}25\sqrt I$. Bates và Acree lấy số 1,25 từ một kích thước mà họ gán cho các ion [@bates1943, Table 4]. Chúng tôi không rút công thức ấy ra ở đây, vì muốn thế phải có năng lượng điện của một đám mây và chuyển động của các ion trong đó. Bạn có thể kiểm tra nó bằng cây thước.

## So sánh

Hãy làm phần của bạn trước. Chúng tôi tính các con số này từ các bảng đã in, bằng một chương trình nhỏ. Tệp `fetch.py` trong thư mục số liệu kiểm tra các bảng bằng công thức của hai bài báo.

- **Phương trình đơn giản** cho 7,19 với cả tám hỗn hợp, vì tỉ số của hỗn hợp nào cũng gần bằng một. pH đo được thấp hơn 0,19 ở cuối bảng và 0,56 ở đầu bảng. Sai 0,56 nghĩa là có $\ce{H3O+}$ gấp 3,6 lần mức bạn dự tính.
- **Một hằng số không đứng yên.** $\mathrm{p}K'$ là 6,640 với A1 và 7,011 với A16.
- **Đếm đám đông.** Sodium góp $2m_1 + 2m_2$, chloride góp $m_1$, $\ce{H2PO4-}$ góp $m_1$, và $\ce{HPO4^2-}$ góp bốn lần $m_2$. Một nửa của tổng ấy là $2m_1 + 3m_2$. Theo $\sqrt I$, các điểm làm thành một đường cong. Hai đầu nằm trên đường thẳng, còn khoảng giữa nằm dưới, xa nhất là 0,024. Đường thẳng cắt trục ở 7,088, và đó không phải là hằng số.
- **Một trục tốt hơn.** Các điểm nằm trên một đường thẳng, lệch không quá 0,002. Nó cắt trục ở $7{,}198 \pm 0{,}001$, với độ dốc $-1{,}526$ (@fig:buf-phosphate-crowd). Vậy tám hỗn hợp, không hỗn hợp nào có pH gần 7,19, lại cho bạn biết hằng số của một dung dịch gần như không có ion. Đây không phải là một phép kiểm tra độc lập, vì các tác giả tìm ra con số 7,198 của họ bằng những bình đo cùng loại.
- **Cột ấm.** A6 nằm thấp hơn các điểm khác 0,09. Hai hàng cạnh nó có 6,832 và 6,918, và 6,808 không thể xen vào giữa. Ở 25 °C, chính hỗn hợp ấy lại nằm trên đường thẳng. Nếu là 6,898 thì vừa, nên chúng tôi nghĩ ai đó đã viết số 0 thay cho số 9. Nhưng chúng ta không thể biết chắc. Hãy bỏ điểm ấy ra, và nói rõ là đã bỏ. Không có nó, đường thẳng cắt trục ở 7,184, còn bảng các hằng số ghi 7,182. Có nó, bạn sẽ được 7,145.

::: figure fig:buf-phosphate-crowd {fig=p2-09-phosphate-crowd width=1}
$\mathrm{p}K_\mathrm{a}$ mà tám hỗn hợp có vẻ như có ở 25 °C, tính từ [@bates1943, Table 8]. Các con số cho biết mỗi đường thẳng cắt trục ở đâu. Vòng tròn rỗng là dung dịch đệm cho máu [@bower1961, Table 3].
:::

**Công thức pha.** Đây là lúc kiểm tra toàn bộ công việc của bạn. Tỉ số là $0{,}03043/0{,}008695 = 3{,}500$, và logarit của nó là 0,544. Lực ion là $0{,}008695 + 3\times0{,}03043 = 0{,}1000$, nên $x = 0{,}2266$. @fig:buf-count-the-crowd cho thấy ai làm nên đám đông.

::: figure fig:buf-count-the-crowd {fig=p2-09-count-the-crowd width=1}
Các ion của dung dịch chuẩn năm 1961. Hai điện tích của $\ce{HPO4^2-}$ được tính gấp bốn, nên 28 phần trăm số ion góp đến 61 phần trăm lực ion.
:::

| | 25 °C | 38 °C |
| --- | --- | --- |
| phương trình đơn giản | 7,742 | 7,728 |
| có tính đến đám đông các ion | 7,396 | 7,374 |
| đo năm 1961 | 7,413 | 7,382 |

Phương trình đơn giản sai một phần ba bậc (@fig:buf-recipe-test). Với bác sĩ, như thế là vô dụng, vì máu của người khoẻ mạnh chỉ dao động trong một phần mười bậc. Đường thẳng của năm 1943 sai 0,02 và 0,01.

::: figure fig:buf-recipe-test {fig=p2-09-recipe-test width=1}
Bảng trên vẽ thành hình. Dải màu là khoảng của máu khoẻ mạnh, rộng một phần mười bậc.
:::

**Sai 0,02 là tốt hay xấu?** Các tác giả hứa rằng công thức chỉ sai 0,003, nhưng đó là khi tỉ số ở giữa 0,5 và 2 [@bates1943]. Bạn đã dùng nó ở 3,5, ra ngoài lời hứa của họ. Hơn nữa, hai bài báo không đổi điện áp thành pH theo cùng một cách: muốn đổi, người ta cần một con số cho ion chloride mà không ai đo riêng được, và năm 1961 họ lấy một công thức khác cho con số ấy. Họ viết rằng mọi công thức hợp lí đều cho pH của một dung dịch đệm phosphate có lực ion này trong phạm vi 0,01 quanh cùng một giá trị [@bower1961, page 268]. Vậy một phần của sai lệch có thể đến từ đó, và chúng tôi không nói được phần ấy lớn bao nhiêu.

**Số liệu của bạn loại bỏ được điều gì.** Giá trị 7,20 trong sách không phải là pH của một hỗn hợp có hai phần bằng nhau. Không hỗn hợp nào trong mười sáu hỗn hợp có pH ấy. Một $\mathrm{p}K_\mathrm{a}$ lấy trong bảng là hằng số của một dung dịch không có đám đông, và mọi dung dịch đệm thật đều đứng lệch về một phía của nó.

## Thay đổi một điều

- Bạn muốn có đúng 7,40 ở 38 °C với cùng lực ion. Bạn cần tỉ số nào? (Chúng tôi được 3,7. Phương trình đơn giản cho 1,6.)
- Cũng công thức ấy nhưng với ammonia và ion ammonium: từ 25 đến 38 °C, pH của nó sẽ dịch đi bao xa? Hãy đọc trên @fig:buf-phosphate-pk2 (b). Vì sao phosphate là lựa chọn tốt hơn cho một dung dịch chuẩn phải dùng được cả trong phòng lạnh lẫn phòng ấm?
- Có người cho thêm muối ăn vào dung dịch đệm bạn đã pha xong. Không proton nào vào, cũng không proton nào ra. pH có thay đổi không, và về phía nào?

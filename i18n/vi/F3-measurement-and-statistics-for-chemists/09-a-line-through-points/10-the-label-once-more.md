---
title: Cái nhãn, từ các số của NIST
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/10-the-label-once-more.md
source_hash: d576a7fc
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một máy tính có bảng tính và 71 tỉ số lấy từ mạng. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" là do chúng tôi tính bằng một chương trình.

## Câu hỏi

Ở @sec:reading-back, chúng tôi đã cho bạn đường thẳng của các khí chuẩn và nhãn của C05. Ở đây bạn tự làm ra chúng, từ từng tỉ số một. Rồi bạn hỏi hai điều mà chúng tôi còn để ngỏ. Phần mol của các mẫu chuẩn cũng không hoàn hảo, vậy phần nghi ngờ của các $x$ thay đổi điều gì? Và làm sao bạn nhận ra một trong năm nhãn bị sai?

Hãy viết một phỏng đoán cho câu thứ hai. Bạn bỏ một mẫu chuẩn ra, vẽ đường thẳng qua bốn mẫu còn lại, rồi đọc ngược mẫu thứ năm. Nhãn của nó và kết quả của bạn sẽ lệch nhau khoảng ______ µmol/mol.

::: lab lab:fit-sulfur-dioxide (Nhãn của C05) {kind=data data=tn1900-so2}

**Lấy số liệu.** Chúng nằm trong Example E18 của NIST Technical Note 1900, Exhibit 28 và 29 [@possolo2015], và trong ba bảng nhỏ của cuốn sách này, ở thư mục `data/F3/tn1900-so2/extract`:

- `standards.csv`: phần mol của từng mẫu trong năm mẫu chuẩn, với độ không đảm bảo đo chuẩn của nó;
- `ratios.csv`: mười tỉ số của mỗi mẫu chuẩn;
- `cylinder-c05.csv`: 21 tỉ số của C05, mỗi tỉ số có ngày đo.

Nếu máy tính của bạn viết số thập phân bằng dấu phẩy, hãy đổi các dấu chấm thành dấu phẩy trước.

**Việc của bạn.**

1. **Đường thẳng.** Tính tỉ số trung bình của mỗi mẫu chuẩn, và đường thẳng tốt nhất của năm trung bình này theo phần mol. Tìm $u$, $u_A$ và $u_B$.
2. **Cái còn lại.** Tính năm phần dư. Cho mỗi điểm một thanh sai số: độ lệch chuẩn của mười tỉ số của nó, chia cho $\sqrt{10}$. Đường thẳng cắt bao nhiêu thanh?
3. **Đường ngược lại.** Đọc C05 từ trung bình của 21 tỉ số, cùng với độ không đảm bảo.
4. **Phần nghi ngờ của các $x$.** Nếu một điểm lệch sang ngang $u(x)$ thì nó lệch khỏi đường thẳng $B\,u(x)$ theo chiều dọc (@fig:fit-lab-doubt-of-x). Hãy tính số này cho mỗi mẫu chuẩn, và cộng nó vào thanh sai số ở bước 2, theo bình phương. Rồi tìm đường thẳng lần nữa, với các thanh mới là $u_i$ của @eq:fit-weights. C05 dời đi bao xa?
5. **Bỏ ra một mẫu.** Làm điều bạn đã đoán ở trên, lần lượt cho từng mẫu trong năm. Độ không đảm bảo là của @eq:fit-read-back, với $N = 4$ và $M = 1$.
6. **Hai tỉ số ở xa.** NIST đã để riêng tỉ số thấp nhất và cao nhất của C05. Hãy làm lại bước 3 không có chúng. Điều gì thay đổi, và điều gì không?
7. **Các ngày.** C05 đã được đọc trong bốn ngày. Hãy tính phần mol từ mỗi ngày. Bốn con số có khác nhau nhiều hơn mức may rủi không?

::: figure fig:fit-lab-doubt-of-x {fig=f3-09-lab-doubt-of-x width=1}
Trái: một nghi ngờ theo chiều ngang trở thành một nghi ngờ theo chiều dọc. Hệ số là độ dốc. Phải: thanh sai số của năm mẫu chuẩn, tính theo phần vạn của tỉ số. Chúng đến từ mười lần đo, từ nhãn, và từ cả hai gộp lại. Dữ liệu: [@possolo2015, example E18].
:::

:::

## So sánh

Hãy tự làm trước.

- **Đường thẳng.** $A = -0{,}0068 \pm 0{,}0022$ và $B = 0{,}020165 \pm 0{,}000044$, với $u = 0{,}00072$. Các phần dư là $-4{,}8$; $+10{,}1$; $-5{,}1$; $-1{,}6$ và $+1{,}4$ theo đơn vị $10^{-4}$, và đường thẳng cắt bốn trong năm thanh.
- **Đường ngược lại.** C05 có $49{,}521 \pm 0{,}023$ µmol/mol.
- **Phần nghi ngờ của các $x$.** Nó lớn bằng khoảng một nửa phần nghi ngờ của các tỉ số. Vì các bình phương cộng lại, nó chỉ làm mỗi thanh dài thêm 10 đến 21 phần trăm. Bảng có ba loại thanh, theo đơn vị $10^{-4}$.

| | S117 | S097 | S113 | S119 | S101 |
| --- | --- | --- | --- | --- | --- |
| Từ các lần đo | 6,6 | 4,7 | 6,4 | 6,4 | 7,5 |
| Từ nhãn | 3,0 | 3,2 | 3,2 | 3,6 | 4,0 |
| Gộp lại | 7,3 | 5,7 | 7,1 | 7,3 | 8,5 |

Với các thanh này, đường thẳng có $A = -0{,}0061 \pm 0{,}0023$ và $B = 0{,}020153 \pm 0{,}000047$, và C05 có 49,516. Nó đã dời 0,005, một phần năm độ không đảm bảo của nó. Vậy ở đây đường thẳng đơn giản là đủ tốt. Nếu các nhãn kém hơn mười lần thì không còn đủ nữa.

- **Bỏ ra một mẫu.** @fig:fit-lab-one-left-out có năm kết quả. Bốn nhãn phù hợp với các mẫu chuẩn còn lại. S097 trông không ổn: nó đọc ngược cao hơn nhãn 0,072, mà độ không đảm bảo là 0,012.

::: figure fig:fit-lab-one-left-out {fig=f3-09-lab-one-left-out width=0.85}
Mỗi mẫu chuẩn đọc ngược từ đường thẳng của bốn mẫu kia, trừ đi nhãn của nó. Thanh dày: một độ không đảm bảo về mỗi phía. Thanh mảnh: 95 trường hợp trong 100, với $t_{95} = 4{,}30$ cho hai bậc tự do. Tính từ [@possolo2015, example E18].
:::

Nhãn của S097 có sai không? Ba điều khuyên ta kiên nhẫn. Con số 0,012 chỉ dựa trên hai bậc tự do, vì bốn điểm phân tán quanh một đường thẳng do chính chúng làm ra. Ở đây chúng tình cờ nằm trên đường ấy sát hơn nhiều so với mức các thanh sai số của chúng cho phép. Theo bảng của Student, một độ lệch lớn như thế xảy ra 3 trường hợp trong 100, mà bạn đã thử năm lần. Vậy bạn có khoảng một phần tám khả năng thấy một chuyện như thế ở đâu đó. Và với thanh đầy đủ 5,7 của mình, S097 chỉ cách đường thẳng của cả năm mẫu 1,8 thanh. NIST đã giữ nó, và chúng tôi cũng giữ. Không có nó, C05 sẽ là 49,536, và con số này nằm gọn trong độ không đảm bảo của nó.

- **Hai tỉ số ở xa.** Đó là 0,98855 và 0,99519, cả hai cách trung bình hơn hai độ lệch chuẩn một chút. Một số thấp và một số cao, nên kết quả vẫn là 49,521. Độ lệch chuẩn giảm từ 0,0015 xuống 0,0011.
- **Các ngày.** Bốn ngày cho 49,530; 49,531; 49,490 và 49,540. Chúng phân tán 0,022. Từ độ phân tán trong một ngày, ta chờ đợi $0{,}0015/(0{,}0202\sqrt{5}) = 0{,}033$. Vậy các ngày không cho thấy gì (@fig:fit-lab-days).

::: figure fig:fit-lab-days {fig=f3-09-lab-days width=0.85}
21 tỉ số của C05, mỗi tỉ số được đọc ngược thành phần mol. Đường dài là trung bình của tất cả, và các đường ngắn là trung bình của từng ngày. Vòng tròn rỗng: hai tỉ số ở xa. Tính từ [@possolo2015, example E18].
:::

**NIST đã làm thêm điều gì.** Phương pháp của họ gộp phần nghi ngờ của cả hai trục vào một tổng, và còn tính đến việc mỗi thanh sai số chỉ dựa trên mười lần đo. Sau đó một máy tính lặp lại toàn bộ công việc 5000 lần với những sai số mới. Chúng tôi cũng đã lập trình các bước này, và C05 ra 49,517.

Có một chỗ chúng tôi không khớp với họ. Cho một tỉ số đơn lẻ của C05, với phần nghi ngờ của đường thẳng, ví dụ ấy in độ không đảm bảo 0,12 µmol/mol. Chương trình của chúng tôi cho 0,058, và chương trình do người đọc thứ hai của chúng tôi viết cho 0,057. Bước cuối cộng thêm 0,19 cho những năm để trên kệ. Với con số của chúng tôi, các bình phương cho 0,20, và đó là điều NIST in trên nhãn. Với 0,12 thì chúng sẽ cho 0,22. Chúng tôi không biết 0,12 đến từ đâu. Nếu bạn tìm ra, hãy cho chúng tôi biết.

## Thay đổi một điều

- Làm cho độ không đảm bảo của năm nhãn lớn gấp mười lần và làm lại bước 4. Bây giờ mẫu chuẩn nào có lá phiếu lớn nhất?
- Dùng cả 50 tỉ số như 50 điểm thay cho năm trung bình. Đường thẳng vẫn thế, vì nhóm nào cũng có mười. Điều gì xảy ra với $u_B$? Con số ấy có công bằng không?
- Lấy bài mà NIST đã làm cho những người viết chương trình: 36 cặp số của Norris, trên trang dữ liệu tham chiếu [@nistnorris]. Chúng tôi không in chúng, vì chúng có bản quyền. Bảng tính của bạn có tìm được độ dốc đã chứng nhận là 1,00211681802045 đến chữ số cuối cùng không?

---
title: Mô hình và các tế bào
source: content/B3-molecular-biology-for-chemists/10-switches/07-the-model-and-the-cells.md
source_hash: e4d2614d
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì và một máy tính bỏ túi có phím luỹ thừa và phím logarit.

## Câu hỏi {#sec:swi-cells-question}

Cái túi mẩu giấy buộc phải theo quy tắc của chúng ta, vì chúng ta đã làm nó như thế. Các tế bào sống thì không có nghĩa vụ ấy. Người ta đã đếm số protein ức chế trong các tế bào và đo xem một gen giảm bao nhiêu, cho ba chỗ giữ protein ức chế chặt, kém chặt hơn và lỏng. *Một con số đo được có đoán trước được năm con số tiếp theo không?* Tôi đoán rằng các tỉ lệ đoán trước sẽ đúng trong phạm vi một thừa số ______.

::: lab lab:swi-model-and-cells (Mô hình và các tế bào) {kind=data data=B3/repressors-and-genes}

Các con số này là số liệu đo [@razomejia2018]. Tỉ lệ là lượng sản phẩm khi có protein ức chế chia cho lượng sản phẩm khi không có, và không có đường nào cả. "Đôi tay" là một cặp chuỗi protein. Mỗi đôi có thể giữ một chỗ, và một protein ức chế nguyên vẹn có hai đôi. Độ phân tán là của từng lần đo riêng lẻ.

| Số đôi tay trong tế bào | Chỗ B: tỉ lệ | Độ phân tán | Chỗ C: tỉ lệ | Độ phân tán |
| ---: | ---: | ---: | ---: | ---: |
| 22 | 0,166 | 0,017 | 0,933 | 0,081 |
| 60 | 0,043 | 0,008 | 0,854 | 0,066 |
| 124 | 0,027 | 0,004 | 0,785 | 0,072 |
| 260 | 0,015 | 0,003 | 0,624 | 0,079 |
| 1220 | 0,0065 | 0,0025 | 0,232 | 0,028 |
| 1740 | 0,0064 | 0,0028 | 0,181 | 0,023 |

Hãy lấy $N = 4{,}6$ triệu chỗ sai, và dạng ngắn của @eq:swi-fold-change.

**Việc của bạn.**

1. **Một con số.** Với chỗ B, chỉ lấy dòng đầu tiên và không gì khác. Tính trọng số từ tỉ lệ, rồi từ đó tính trọng số của *một* đôi tay.
2. **Năng lượng.** Chỗ B tốt hơn một chỗ sai bao nhiêu $RT$? Dùng @eq:swi-weight.
3. **Đoán trước.** Tính tỉ lệ ở chỗ B cho năm dòng còn lại. Hãy che bảng khi bạn tính.
4. **So sánh.** Ở đâu mô hình nằm trong phạm vi hai lần độ phân tán của giá trị đo? Ở những chỗ khác nó quá cao hay quá thấp?
5. **Chỗ kia.** Với chỗ C, chỉ lấy dòng *cuối cùng* và không gì khác. Đoán trước năm dòng ở phía trên.
6. **Khoảng cách.** Chỗ C kém chỗ B bao nhiêu $RT$, và bao nhiêu kJ/mol ở 37 °C?
:::

## Hãy so sánh {#sec:swi-cells-compare}

::: figure fig:swi-data-fold-change {fig=b3-10-data-fold-change width=1}
Các tỉ lệ đo được, và các đường của mô hình. Mỗi đường được cố định bởi một điểm, điểm có vòng tròn bao quanh. Các vạch là độ phân tán của các lần đo. Số liệu đo [@razomejia2018]; các đường là của chúng tôi.
:::

*Bước 1.* $1/0{,}166 - 1 = 5{,}02$, và với một đôi tay thì $5{,}02/22 = 0{,}228$.

*Bước 2.* $\ln(0{,}228 \times 4{,}6 \times 10^6) = 13{,}9$. Chỗ B tốt hơn $13{,}9\,RT$, hay 36 kJ/mol.

*Bước 3 và 4.*

| Số đôi tay | Đoán trước | Đo được | |
| ---: | ---: | ---: | --- |
| 60 | 0,068 | 0,043 | quá cao, ba lần độ phân tán |
| 124 | 0,034 | 0,027 | trong hai lần |
| 260 | 0,017 | 0,015 | trong một lần |
| 1220 | 0,0036 | 0,0065 | quá thấp, trong hai lần |
| 1740 | 0,0025 | 0,0064 | quá thấp, trong hai lần |

Con số đoán trước đầu tiên là bảy phần trăm, con số cuối là vài phần nghìn, và mô hình vẫn nằm trong phạm vi một thừa số 2,6. *Một con số đã đoán trước được các số khác giảm ra sao.*

*Bước 5.* $1/0{,}181 - 1 = 4{,}52$, hay 0,0026 cho một đôi. Các tỉ lệ đoán trước là 0,95; 0,87; 0,76; 0,60 và 0,24. Mỗi số đều khớp với bảng trong phạm vi một lần độ phân tán.

*Bước 6.* Năng lượng là $9{,}4\,RT$, vậy chỗ C kém hơn $4{,}5\,RT$. Đó là 12 kJ/mol. Vài chữ khác nhau trên 20 chữ làm nên sự khác biệt giữa một gen gần như đóng và một gen hầu như không bị đụng đến.

## Mô hình có sai ở chỗ B không? {#sec:swi-cells-doubt}

Hãy nhìn hai đầu, vì chúng có những lí do khác nhau.

*Ở 60 đôi tay, mô hình quá cao.* Nhưng con số 60 ấy chắc đến đâu? Các tác giả ghi 60 ± 20. Với 80 đôi tay, mô hình cho 0,052, và số này nằm trong hai lần độ phân tán. Dòng đầu tiên cũng có rắc rối ấy, với 22 ± 4. Khi một đường dựa trên một điểm, nó mang sai số của điểm ấy đi khắp cả hình.

*Ở đầu bên phải, mô hình quá thấp.* Ở đó gen gần như không làm ra gì, và phải trừ đi ánh sáng của chính các tế bào. Một sai lệch ba phần nghìn ở bước này lớn bằng con số mà người ta đang tìm. Một nhóm thứ hai đã đo chính chỗ ấy bảy năm trước đó bằng một phương pháp khác [@garcia2011]. Họ thấy 0,0057 và 0,0046 ở số đôi tay gần như vậy. *Như thế là ít hơn, mà vẫn nhiều hơn mô hình nói.* Vậy có lẽ vẫn còn lại một chút gì đó ngay cả khi chỗ ấy bị chiếm. Số liệu của chúng ta không quyết định được.

Còn bạn, bạn sẽ làm gì tốt hơn? Đừng tin vào một điểm. Hãy khớp cả sáu điểm cùng một lúc, và cho các điểm chắc chắn nhiều trọng lượng hơn. Các tác giả đã làm như thế với số liệu cũ hơn và tìm được $13{,}9\,RT$ cho chỗ B và $9{,}7\,RT$ cho chỗ C. Sau đó họ cố định hai hằng số của đường bằng một loại tế bào, rồi đoán trước các đường cong theo lượng đường cho tất cả các loại còn lại.

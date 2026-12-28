---
title: Năm tốc độ trong một cái cốc
source: content/P7-electrochemistry/10-the-curve-with-two-peaks/06-five-speeds-in-a-glass.md
source_hash: 2995d068
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành với số liệu.** Bạn cần bảng dưới đây và một máy tính bỏ túi, hoặc tệp số liệu và một bảng tính. Chất lỏng của phép đo này là một dung dịch của phòng thí nghiệm. Hãy đọc về nó và tính với nó; đừng pha nó.

## Câu hỏi

Có người đã ghi năm con vịt của một cặp cho một khoá học. Tệp không ghi diện tích, cũng không ghi hệ số khuếch tán, và một cột của nó có tiêu đề không rõ. Một cái thước tìm ra được gì?

::: lab lab:duk-five-speeds (Năm tốc độ của một cặp) {kind=data data=P7/ferrocyanide-voltammograms materials=none}

Chất phản ứng là ion ferrocyanide, $\ce{[Fe(CN)6]^{4-}}$, 4 mmol/L trong nước ở 21 °C. Ở kim loại, nó cho một electron. Điện thế đi từ 0 đến 0,80 V rồi trở về, so với một điện cực bạc chloride [@vanegas2024].

| tốc độ quét, mV/s | đỉnh thứ nhất, V | dòng điện, µA | dòng điện ở 0,10 V, µA | đỉnh thứ hai, V | dòng điện, µA |
| ------ | ------ | ------ | ------ | ------ | ------ |
| 20 | 0,292 | 41,6 | 1,7 | 0,213 | −34,2 |
| 50 | 0,292 | 74,3 | 12,6 | 0,212 | −63,1 |
| 100 | 0,292 | 114 | 28,1 | 0,207 | −97,6 |
| 125 | 0,301 | 134 | 36,6 | 0,209 | −114 |
| xem bước 5 | 0,304 | 152 | 44,5 | 0,207 | −129 |

**Việc của bạn.**

1. **Dự đoán.** Từ 20 đến 125 mV/s, tốc độ tăng 6,25 lần. Nếu các ion tự đi thì đỉnh thứ nhất tăng mấy lần?
2. Chia mỗi đỉnh trong bốn đỉnh thứ nhất đầu tiên cho căn bậc hai của tốc độ của nó, tính bằng V/s. Kết quả có như nhau không?
3. Ở 0,10 V, cặp chưa phản ứng, nhưng đã có dòng điện chạy. Trừ dòng điện ấy khỏi đỉnh, rồi chia lại.
4. Vẽ dòng điện ở 0,10 V theo tốc độ. Nó tăng theo căn bậc hai hay theo tốc độ? Nó có thể là gì?
5. Trong tệp, các con số của hàng cuối đứng dưới hai tiêu đề, 150 và 200 mV/s. Tiêu đề nào khớp với bốn hàng kia? Hãy dùng bước 3.
6. Tính điểm giữa và khoảng cách hai đỉnh cho mỗi hàng. Ở 21 °C, cái mốc cho một electron là 57 mV. Theo cái thước này thì cặp có nhanh không?
7. Tệp cho $D = \qty{7.26e-6}{cm^2/s}$ với ion này. Từ hàng 100 mV/s, hãy tìm diện tích của điện cực bằng @eq:duk-peak.

:::

Bạn hãy tự làm trước đã. Phần còn lại của trang có kết quả của chúng tôi.

## So sánh

**Các đỉnh.** Mọi dòng điện tính bằng µA, và căn bậc hai lấy từ tốc độ tính bằng V/s.

| tốc độ, mV/s | đỉnh chia cho căn | đỉnh đã trừ dòng điện ở 0,10 V | số này chia cho căn | điểm giữa, V | khoảng cách, mV |
| ------ | ------ | ------ | ------ | ------ | ------ |
| 20 | 294 | 39,9 | 282 | 0,2525 | 79 |
| 50 | 332 | 61,7 | 276 | 0,2520 | 80 |
| 100 | 360 | 85,9 | 272 | 0,2495 | 85 |
| 125 | 379 | 97,4 | 275 | 0,2550 | 92 |
| 150 | 392 | 107,5 | 278 | 0,2555 | 97 |

::: figure fig:duk-lab-five-speeds {fig=p7-10-lab-five-speeds width=1}
Năm đường cong đo được, và hai cách đọc đỉnh thứ nhất của chúng. Tính từ số 0 (các chấm trên), các con số leo lên. Tính từ dòng điện trước đỉnh (các chấm dưới), chúng đứng yên. Số liệu: Vanegas, 2024, CC BY 4.0 [@vanegas2024]; phép chia là của chúng tôi.
:::

**Căn bậc hai.** Dự đoán là $\sqrt{6{,}25} = 2{,}5$. Để nguyên thì đỉnh tăng 3,2 lần, và như thế là quá nhiều. Trừ dòng điện ở 0,10 V đi thì nó tăng 2,44 lần. Cột số thứ ba như nhau, sai khác không quá 4 phần trăm. Vậy các ion tự đi.

**Dòng điện trước đỉnh.** Từ 50 đến 125 mV/s, tốc độ tăng 2,5 lần và dòng điện này tăng 2,9 lần. Căn bậc hai thì cho 1,6. Vậy nó đi theo tốc độ, còn nhanh hơn một chút. Một dòng nạp đi theo tốc độ. Nhưng đường thẳng qua các chấm này không đi qua 0: ở 20 mV/s chỉ còn 1,7 µA. Vậy trong đó còn có gì khác ngoài một dòng nạp.

**Tiêu đề.** Với 150 mV/s, hàng cuối cho 278, như các hàng kia. Với 200 mV/s, nó sẽ cho 240. Vậy 150 khớp. Đây là một cách dùng định luật rất hay: nó kiểm tra được một cái nhãn.

**Khoảng cách.** Nó là 79 đến 97 mV, còn cái mốc là 57. Theo cái thước của chương này, cặp ở đây không nhanh. Có thể do tốc độ bước qua, cũng có thể do điện trở, như ở @sec:duk-tell-apart. Trang của bộ số liệu chỉ ghi 1 mmol/L muối thêm vào, ít hơn cả chất phản ứng. Nếu đó không phải là viết nhầm thì có lẽ là điện trở, và khi ấy trường trong chất lỏng cũng kéo các ion.

**Diện tích.** $D = \qty{7.26e-10}{m^2/s}$, $c^* = 4$ mol/m³ và $T = 294$ K cho
$$ j_\mathrm{p} = \qty{0.4463}{}\times\qty{96485}{}\times4\times\sqrt{\frac{\qty{96485}{}\times\qty{0.10}{}\times\qty{7.26}{}\times10^{-10}}{\qty{8.314}{}\times294}} = \qty{9.22}{A/m^2}, $$
tức là 0,92 mA/cm². Với 85,9 µA, diện tích là 0,093 cm². Các hàng kia cho 0,093 đến 0,097 cm².

## Ta chắc đến đâu?

- Chúng tôi không kiểm tra được diện tích, vì tệp không ghi nó. Một kim loại nhám có diện tích lớn hơn đường viền của nó, mà với một lớp dày 20 µm thì chỉ có đường viền là đáng kể.
- Dòng điện ở 0,10 V không phải là vạch đúng nằm dưới đỉnh. Trên đường đến 0,29 V, vạch ấy có thể leo lên. Với một vạch khác, các con số xê dịch vài phần trăm.
- Mỗi tốc độ chỉ có một đường cong. Chúng tôi không biết đường thứ hai sẽ lệch khỏi nó bao xa.
- Trên 0,45 V, dòng điện lại leo lên. Ở đó một phản ứng khác bắt đầu, và sản phẩm của nó có thể làm nhiễu lượt về.
- Giá trị của $D$ đứng trong bảng tính mà không kèm nguồn.
- Chúng tôi đọc tệp bằng một chương trình. Chưa có người nào so bảng của chúng tôi với tệp ấy.

## Thay đổi một điều

- Đọc đỉnh thứ hai từ cái đuôi của đỉnh thứ nhất. Kéo dài cái đuôi bằng tay từ đoạn 0,35 đến 0,45 V. Bạn được tỉ số hai đỉnh là bao nhiêu?
- Giả sử một điện trở làm ra toàn bộ khoảng cách. Tính nó ở 20 và ở 150 mV/s bằng (khoảng cách − 57 mV) chia cho tổng dòng điện của hai đỉnh. Có phải vẫn là một điện trở ấy không?
- Lấy diện tích là 0,095 cm², và tìm $D$ từ hàng 20 mV/s.

**Câu trả lời của chúng tôi cho ý thứ hai.** Ở 20 mV/s: $(79 - 57)/(41{,}6 + 34{,}2) = 0{,}29$ mV/µA, tức là 290 ôm. Ở 150 mV/s: $(97 - 57)/(152 + 129) = 0{,}14$ mV/µA, tức là 140 ôm. Một điện trở không giải thích được mọi hàng. Chỉ một electron chậm cũng không: hằng số tốc độ cho 79 mV ở lần quét chậm nhất sẽ cho khoảng 113 mV ở lần nhanh nhất. Một cặp thật có thể có cả hai lí do cùng một lúc.

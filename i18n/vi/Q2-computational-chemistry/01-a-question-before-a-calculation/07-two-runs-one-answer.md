---
title: Phép tính đã xong chưa?
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/07-two-runs-one-answer.md
source_hash: "837b1275"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần máy tính bỏ túi, giấy kẻ ô và bảng số trên trang này. Bài mất khoảng một giờ.

## Câu hỏi

Bạn làm bộ hàm lớn dần, lớn dần. Khi nào thì được dừng? Một con số không đổi nữa có vẻ là dấu hiệu tốt. Nhưng bạn nhìn vào con số *nào*?

::: lab lab:pln-two-runs-one-answer (Mười sáu lần chạy cho một phân tử) {kind=data data=water-ladder}

Chúng tôi tính một phân tử nước mười sáu lần bằng phương pháp Hartree-Fock, luôn ở cùng một hình dạng, mỗi lần một bộ hàm khác. Dưới đây là mười một lần trong số đó. Moment lưỡng cực đo được của phân tử là 1,855 D [@cccbdb2022].

| Bộ hàm | Số hàm | $E$ theo $E_\mathrm{h}$ | Moment lưỡng cực theo D |
| --- | ---: | --- | --- |
| STO-3G | 7 | −74,96303 | 1,725 |
| 3-21G | 13 | −75,58541 | 2,436 |
| 6-31G* | 18 | −76,00911 | 2,220 |
| def2-SVP | 24 | −75,96098 | 2,134 |
| cc-pVDZ | 24 | −76,02677 | 2,057 |
| aug-cc-pVDZ | 41 | −76,04139 | 2,000 |
| def2-TZVP | 43 | −76,05900 | 2,159 |
| cc-pVTZ | 58 | −76,05713 | 2,026 |
| aug-cc-pVTZ | 92 | −76,06057 | 1,984 |
| cc-pVQZ | 115 | −76,06479 | 2,008 |
| cc-pV5Z | 201 | −76,06705 | 2,003 |

**Việc của bạn.**

1. **Đoán.** Con số nào đứng yên trước, năng lượng hay moment lưỡng cực? Hãy viết ra.
2. **Một họ.** Lấy bốn bộ hàm của họ cc-pVDZ, cc-pVTZ, cc-pVQZ, cc-pV5Z. Tính từng bước của năng lượng theo kJ/mol, và từng bước của moment lưỡng cực theo D và theo phần trăm.
3. **Hai hình vẽ.** Vẽ cả hai theo số hàm cho đủ mười một lần chạy. Với năng lượng, hãy dùng một thang cho phép nhìn thấy ba bước cuối.
4. **Hai bộ giống nhau.** Tìm hai bộ hàm có năng lượng chênh nhau khoảng 5 kJ/mol và moment lưỡng cực chênh nhau hơn 0,1 D. Rồi tìm hai bộ hàm có moment lưỡng cực gần bằng nhau và năng lượng chênh nhau hơn 60 kJ/mol.
5. **Phép đo.** Bộ hàm nào đến gần 1,855 D nhất? Bạn có khuyên dùng nó không?
6. **Quyết định.** Một người bạn cần moment lưỡng cực đến 0,05 D. Bạn đưa cho anh bộ hàm nào, và dấu hiệu nào cho anh biết là đã xong?

:::

## So sánh

Hãy tự làm trước. Đây là các con số của chúng tôi.

- **Một họ.** Năng lượng đi xuống 79,7, rồi 20,1, rồi 5,9 kJ/mol. Moment lưỡng cực đổi −0,031; −0,018 và −0,005 D, tức là 1,5; 0,9 và 0,2 phần trăm.
- **Hai bộ giống nhau.** cc-pVTZ và def2-TZVP chênh nhau 4,9 kJ/mol và 0,133 D. Còn aug-cc-pVDZ, với 41 hàm, có moment lưỡng cực của cc-pV5Z với 201 hàm, sai khác 0,003 D. Năng lượng của chúng cách nhau 67 kJ/mol.
- **Phép đo.** Bộ hàm nhỏ nhất, STO-3G, đến gần nhất. Nó lệch 0,13 D, còn bộ hàm lớn nhất lệch 0,15 D.

**Vậy khi nào thì xong?** Không con số nào canh chừng hộ con số kia. Một năng lượng toàn phần còn đang rơi 20 kJ/mol có thể đi cùng một moment lưỡng cực đã đứng yên từ lâu. Và một năng lượng tốt ngang với bộ hàm bên cạnh không nói gì về moment lưỡng cực. Lí do là chỗ nằm của các hàm. Năng lượng được lợi nhiều nhất từ những hàm ở gần hạt nhân, nơi electron chạy nhanh. Moment lưỡng cực cần những hàm ở tít bên ngoài, nơi đám mây mỏng, và các bộ hàm có chữ "aug" thì có những hàm ấy.

Quy tắc rất ngắn. **Hãy nhìn vào con số mà bạn cần.** Làm bộ hàm lớn lên, và xem *chính con số ấy* có nhích ít hơn mức bạn cho phép không. Với người bạn cần 0,05 D, aug-cc-pVDZ là đủ tốt *xét như một bộ hàm*, và anh thấy điều đó vì bộ hàm lớn hơn kế tiếp trong cùng họ chỉ làm con số của anh đổi 0,016 D. Nhưng anh chưa xong. Ở cuối thang, phương pháp này vẫn lệch khỏi giá trị đo được 0,15 D, gấp ba giới hạn của anh. Anh cần một phương pháp tốt hơn, và không bộ hàm lớn nào cho anh được điều đó.

**Còn bộ hàm nhỏ nhất?** Nó có giá trị tốt nhất và lí do tệ nhất. Bộ hàm lớn hơn kế tiếp nhảy lên 2,44 D, nên ở đó chẳng có gì đứng yên cả. Hai sai số tình cờ triệt tiêu nhau: bộ hàm quá nhỏ, và phương pháp làm đám mây của nước lệch quá nhiều. Với 201 hàm, sai số thứ nhất đã hết và sai số thứ hai ở lại, 0,15 D hay 8 phần trăm. Nếu bạn khuyên dùng STO-3G vì nó "khớp", phân tử tiếp theo sẽ phạt bạn.

**Điều mà bảng không nói được.** Cả mười sáu lần chạy đều đặt các hạt nhân ở một hình dạng và giữ chúng đứng yên. Phân tử được đo thì chuyển động. Điều đó làm moment lưỡng cực trung bình của nó đổi một chút, và bảng không nói là bao nhiêu.

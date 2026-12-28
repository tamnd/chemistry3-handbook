---
title: Khi nào thì cái hộp rẻ thắng?
source: content/Q2-computational-chemistry/02-the-map-of-methods/08-which-box.md
source_hash: "1bc3a2ae"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thí nghiệm với dữ liệu có sẵn.** Bạn cần một chương trình bảng tính hoặc một máy tính bỏ túi. Nó mất khoảng một giờ.

## Câu hỏi

Một trung bình nói rằng phương pháp này tốt hơn phương pháp kia. Nó có tốt hơn với *mọi* phản ứng không?

::: lab lab:lev-which-box (Hai phương pháp, mười lăm phản ứng) {kind=data data=many-levels}

Bảng dưới đây có sai số của ba trong chín phương pháp của chúng ta, giá trị tính ra trừ giá trị quy chiếu, tính bằng kJ/mol. Tệp `errors.csv` trong thư mục `data/Q2/many-levels` có đủ cả chín. Các năng lượng lấy từ CCCBDB [@cccbdbenergy2022]. Các giá trị quy chiếu lấy từ bộ W4-11 [@karton2011], qua bộ sưu tập GMTKN55 [@goerigk2017].

| Phản ứng | Quy chiếu | HF | B3LYP | MP2 |
| --- | ---: | ---: | ---: | ---: |
| $\ce{N2 + 3 H2 -> 2 NH3}$ | −163,5 | +29,4 | +3,3 | +21,0 |
| $\ce{CO + H2O -> CO2 + H2}$ | −29,0 | +20,3 | −32,6 | −20,1 |
| $\ce{CO + 3 H2 -> CH4 + H2O}$ | −272,7 | +35,3 | +8,0 | +8,3 |
| $\ce{CO + 2 H2 -> CH3OH}$ | −145,6 | +34,2 | +1,2 | +7,7 |
| $\ce{C2H4 + H2 -> C2H6}$ | −165,2 | +0,8 | +4,7 | −7,9 |
| $\ce{C2H2 + H2 -> C2H4}$ | −205,3 | −6,8 | −3,7 | +7,2 |
| $\ce{C2H4 + H2O -> C2H5OH}$ | −59,3 | +2,9 | −1,0 | −9,8 |
| $\ce{C2H4O -> CH3CHO}$ | −110,2 | −17,7 | −7,1 | +2,5 |
| $\ce{CH4 + 2 O2 -> CO2 + 2 H2O}$ | −811,8 | +148,3 | +76,3 | −12,0 |
| $\ce{CH2O + H2 -> CH3OH}$ | −122,8 | +7,3 | +10,3 | +3,0 |
| $\ce{C2H6 + H2 -> 2 CH4}$ | −76,4 | −12,6 | −7,9 | +0,9 |
| $\ce{C2H4O + H2 -> C2H5OH}$ | −210,1 | −8,7 | +7,6 | +4,0 |
| $\ce{CH3CHO + H2 -> C2H5OH}$ | −99,9 | +9,0 | +14,7 | +1,5 |
| $\ce{CH2CCH2 -> CH3CCH}$ | −6,3 | −1,9 | +14,1 | −13,4 |
| $\ce{2 H2 + O2 -> 2 H2O}$ | −527,8 | +81,7 | +58,5 | +8,2 |

Cả ba phương pháp đều đứng trong bộ cc-pVTZ. Trong hai phản ứng, $\ce{C2H4O}$ là cái vòng có một nguyên tử oxygen, tức oxirane.

**Việc của bạn.**

1. **Đoán.** Phương pháp có trung bình tốt nhất sẽ có sai số nhỏ nhất trong ba phương pháp ở bao nhiêu phản ứng trong mười lăm? Hãy viết ra.
2. **Ba con số cho mỗi phương pháp.** Tính trung bình, độ lớn trung bình và trường hợp tệ nhất.
3. **Vẽ.** Vẽ sai số của hai phương pháp theo nhau: một theo chiều ngang, một theo chiều dọc, mỗi phản ứng một điểm. Vẽ hai đường thẳng mà trên đó hai sai số có cùng độ lớn.
4. **Tìm các ngoại lệ.** Những điểm nào nằm ở phía mà phương pháp rẻ hơn thắng?
5. **Tìm một quy luật.** Danh sách có ba nhóm phản ứng: những phản ứng nhận thêm hydrogen, những phản ứng có khí oxygen, và những phản ứng mà chỉ có chỗ của các liên kết thay đổi. Có phương pháp nào kém với riêng một nhóm không?
6. **Quyết định.** Một người bạn có phản ứng thứ mười sáu. Cậu ấy hỏi nên lấy phương pháp nào, và nó có thể sai bao nhiêu. Hãy trả lời bằng hai câu.

:::

## So sánh

Hãy tự làm trước đã. Đây là các con số của chúng tôi.

| Phương pháp | Trung bình | Độ lớn trung bình | Trường hợp tệ nhất |
| --- | ---: | ---: | --- |
| HF | +21,4 | 27,8 | +148,3, phản ứng cháy của methane |
| B3LYP | +9,8 | 16,7 | +76,3, phản ứng cháy của methane |
| MP2 | +0,1 | 8,5 | +21,0, ammonia |

**Không phải với mọi phản ứng.** MP2 có trung bình tốt nhất, mà nó chỉ có sai số nhỏ nhất ở tám trong mười lăm phản ứng. B3LYP thắng năm lần. HF, phương pháp rẻ nhất, thắng hai lần: khi ethene nhận thêm hydrogen, và khi allene chuyển thành propyne. Trong năm phản ứng, HF tốt hơn B3LYP.

**Một nhóm rất khó.** Ở hai phản ứng có khí oxygen, HF sai +148 và +82 kJ/mol, B3LYP sai +76 và +59, MP2 sai −12 và +8. Bỏ hai phản ứng này ra thì độ lớn trung bình là 14,4 với HF, 8,9 với B3LYP và 8,3 với MP2. Khi ấy khoảng cách giữa B3LYP và MP2 gần như không còn.

**Câu trả lời cho người bạn.** Chẳng hạn: "Hãy lấy MP2/cc-pVTZ và chờ đợi một sai số khoảng 8 kJ/mol, gặp trường hợp xấu thì 20. Nếu không có khí oxygen tham gia, B3LYP/cc-pVTZ tốt gần bằng, và với một phân tử lớn thì nó rẻ hơn."

**Những gì bảng không nói được.** Mỗi phương pháp đứng ở cấu trúc của riêng nó, nên một phần nhỏ của mỗi sai số thuộc về cấu trúc chứ không thuộc về năng lượng. Các hạt nhân đứng yên, trong giá trị quy chiếu cũng vậy. Và mười lăm là một con số nhỏ.

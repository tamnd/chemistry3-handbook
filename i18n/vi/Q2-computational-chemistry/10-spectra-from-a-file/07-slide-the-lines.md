---
title: Trượt các vạch
source: content/Q2-computational-chemistry/10-spectra-from-a-file/07-slide-the-lines.md
source_hash: "9c005e51"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi tính mọi con số bằng một chương trình. Chưa ai cắt các dải giấy này cho cuốn sách.

## Câu hỏi

Sáu vạch tính được và sáu dải đo được. Bạn có tìm được hệ số hiệu chỉnh bằng giấy và kéo không, và mắt bạn đến gần công thức đến mức nào? Trước hết hãy viết ra một phỏng đoán: đầu nào của dải giấy cho bạn biết nhiều hơn, phía các sóng cao hay phía các sóng thấp?

::: lab lab:irn-slide-the-lines (Trượt các vạch) {kind=activity materials=none}

Bạn cần một tờ giấy kẻ ô, một cây bút chì, một cái thước và kéo. Công việc mất khoảng 40 phút.

**Tờ giấy.** Kẻ một vạch thẳng dài 16 cm. Đầu trái của nó là 0 và đầu phải là 3200 cm⁻¹, vậy *1 mm là 20 cm⁻¹*. Đánh dấu sáu dải đo được của formaldehyde ở phía trên vạch thẳng: 1167, 1249, 1500, 1746, 2782,5 và 2843 cm⁻¹. Ở đây formaldehyde chỉ là một hàng các con số.

**Các dải giấy.** Cắt ba dải giấy, mỗi dải dài 18 cm và rộng 1 cm. Trên mỗi dải, ghi đầu trái là 0. Bây giờ vẽ sáu vạch tính được của B3LYP/6-31G* lên các dải giấy:

| sóng tính được | dải 100 %, mm | dải 95 %, mm | dải 90 %, mm |
| ---: | ---: | ---: | ---: |
| 1197,7 | 59,9 | 56,9 | 53,9 |
| 1277,7 | 63,9 | 60,7 | 57,5 |
| 1561,7 | 78,1 | 74,2 | 70,3 |
| 1851,6 | 92,6 | 88,0 | 83,3 |
| 2917,0 | 145,8 | 138,6 | 131,3 |
| 2968,2 | 148,4 | 141,0 | 133,6 |

**Trượt và nhìn.** @fig:irn-lab-strip cho thấy dải giấy thứ nhất nằm thế nào.

1. Đặt dải giấy thứ nhất dưới vạch thẳng, số không trùng số không. Với mỗi vạch, hãy ghi xem nó ở quá xa về bên phải bao nhiêu milimet.
2. Bây giờ trượt dải giấy sang trái cho đến khi các vạch khớp tốt nhất có thể. Vạch nào khớp, vạch nào không? Vì sao trượt không thể thành công?
3. Đặt lại hai số không trùng nhau, rồi lấy dải giấy thứ hai, sau đó dải thứ ba. Dải nào khớp tốt nhất?
4. Một dải giấy nằm giữa hai dải của bạn có khớp tốt hơn nữa không? Hãy đoán hệ số đến hai chữ số.

**Công thức.**

5. Tính $\sum\tilde\nu_i\omega_i$ và $\sum\omega_i^2$ từ bảng, rồi từ @eq:irn-best-factor tìm $f$.
6. Nhân sáu sóng với $f$. Dải nào có độ lệch lớn nhất?

:::

::: figure fig:irn-lab-strip {fig=q2-10-lab-slide-the-lines width=1}
Tờ giấy với dải giấy thứ nhất. Số không nằm trên số không.
:::

## Bạn sẽ thấy gì {#sec:irn-lab-strip-found}

Hãy làm các dải giấy của mình trước.

*Điểm 1.* Các vạch của dải giấy thứ nhất ở quá xa về bên phải 1,5, 1,4, 3,1, 5,3, 6,7 và 6,3 mm, từ vạch thấp nhất đến vạch cao nhất. Độ lệch lớn dần dọc theo dải giấy.

*Điểm 2.* Khi trượt, mỗi vạch lùi đi cùng một số milimet. Nếu bạn làm hai vạch cao khớp thì các vạch thấp đứng quá xa về bên trái. Vậy độ lệch không phải là do số không bị dời.

*Điểm 3 và 4.* Dải giấy 95 % khớp tốt nhất. Không vạch nào lệch quá 2 mm. Các vạch thấp bây giờ hơi quá về bên trái, còn vạch ở 1746 hơi quá về bên phải. Với 90 % thì mọi vạch đều ở quá xa về bên trái, từ 4 đến 9 mm. Vậy hệ số tốt nhất nằm gần 0,95 hoặc cao hơn một chút. Mắt không phân biệt được 0,95 với 0,96: trên dải giấy này, một phần trăm chỉ là nửa milimet ở đầu thấp.

*Điểm 5 và 6.* Hai tổng là 25,124 và 26,253 triệu, nên $f = 0{,}957$. Sau đó, hai độ lệch lớn nhất là 26 cm⁻¹, tức là 1,3 mm. Một là của dải ở 1249, một là của dải ở 1746, và chúng ngược dấu nhau.

**Kết quả này loại bỏ điều gì.** "Chương trình sai một số cm⁻¹ nào đó." Một sai số không đổi thì trượt là khớp.

**Kết quả này không nói điều gì.** Nó không nói vì sao các vạch quá cao. Một dải giấy không phân biệt được sai số của phương pháp với hình dạng của thung lũng (@sec:irn-two-gaps).

*Thay đổi một điều.* Hãy khớp hệ số chỉ với hai dải cao nhất, rồi chỉ với hai dải thấp nhất. Bạn được 0,956 và 0,976. Với một dải C=O, bạn sẽ dùng hệ số nào?

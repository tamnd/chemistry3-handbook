---
title: Mười con số từ một hồng cầu
source: content/B2-metabolism-and-bioenergetics/05-glycolysis/08-ten-numbers.md
source_hash: 5911889e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mười lăm lượng chất và mười bước {#sec:gly-numbers-question}

Ở @sec:the-stairs, chúng tôi đã cho bạn xem một cột số. Ở đây bạn tự làm ra cột ấy. Rồi bạn làm việc mà ai đọc bảng cũng nên làm: hỏi xem con số nào trong đó tin được.

Hãy đoán trước. Bốn giá trị ra lớn hơn không. Chỉ một lượng chất sai có đủ để giải thích cả bốn không?

::: lab lab:gly-ten-steps (Mười bước trong một hồng cầu) {kind=data data=red-cell-steps}

**Số liệu.** Các lượng chất là của hồng cầu người, theo mmol/L [@wikipediaglycolysis2026]. Các giá trị chuẩn nằm trong bảng ở @sec:gly-add-the-steps, cho pH 7. Trong nguồn còn có một chất nữa, 2,3-bisphosphoglycerate với 4,0 mmol/L. Không bước nào trong mười bước dùng hết nó hay để nó lại.

| Chất | mmol/L | Chất | mmol/L |
| ------------------------ | ---- | ------------------------ | ---- |
| glucose | 5,0 | 3-phosphoglycerate | 0,12 |
| glucose 6-phosphate | 0,083 | 2-phosphoglycerate | 0,030 |
| fructose 6-phosphate | 0,014 | phosphoenolpyruvate | 0,023 |
| fructose 1,6-bisphosphate | 0,031 | pyruvate | 0,051 |
| dihydroxyacetone phosphate | 0,14 | ATP | 1,85 |
| glyceraldehyde 3-phosphate | 0,019 | ADP | 0,14 |
| 1,3-bisphosphoglycerate | 0,001 | phosphate | 1,0 |

Bạn cần một bảng tính, hoặc một máy tính bỏ túi có phím ln.

1. *Thương số.* Với mỗi bước, hãy viết cái gì ra đứng trên và cái gì vào đứng dưới. Thay mọi lượng chất theo mol/L. Tạm bỏ qua nước, H⁺, NAD⁺ và NADH.
2. *Giá trị.* Tính $\Delta G = \Delta G'^\circ + RT\ln Q$ ở 310,15 K, khi ấy $RT$ là 2,579 kJ/mol.
3. *Các khay.* Bước 6 ra lớn hơn không rất nhiều. Tỉ số NAD⁺ trên NADH phải lớn bao nhiêu để nó vừa bằng không? Rồi tính nó với tỉ số 1000.
4. *Tổng.* Các bước 6 đến 10 tính hai lần. Hãy cộng cột ấy lại.
5. *Các dấu cộng.* Với mỗi giá trị lớn hơn không, thương số lớn quá mấy lần? Hãy dùng $\mathrm{e}^{\Delta G/RT}$.
6. *Các nghi can.* Hãy lấy bốn bước có dấu cộng. Viết ra những lượng chất nào có mặt trong hơn một bước. Thử sửa cả bốn dấu bằng ít thay đổi nhất có thể, và nói mỗi thay đổi lớn bao nhiêu.

**Câu của bạn.** Hãy viết nốt câu này cho một người bạn: "Con đường vẫn chạy dù bốn con số nói rằng nó không chạy được, vì \_\_\_\_."

:::

## So sánh {#sec:gly-numbers-compare}

Hãy làm phần của bạn trước.

| Bước | $Q$ | $\Delta G$, kJ/mol | Thương số lớn quá mấy lần |
| ---- | ------------ | ---- | ---- |
| 1 | 0,00126 | −33,9 | |
| 2 | 0,169 | −2,9 | |
| 3 | 0,168 | −18,8 | |
| 4 | 0,0000858 mol/L | −0,2 | |
| 5 | 0,136 | +2,4 | 2,5 |
| 6, chưa kể các khay | 52,6 L/mol | +16,5 | |
| 6, với 1000 trên 1 | | −1,3 | |
| 7 | 1586 | +0,1 | 1,04 |
| 8 | 0,25 | +0,8 | 1,4 |
| 9 | 0,767 | +1,1 | 1,5 |
| 10 | 29,3 | −23,0 | |

Table: Mười bước ở 37 °C, cho một lần chạy của mỗi bước.

- *Các khay.* Tỉ số phải lớn hơn khoảng 600. Nếu có ít khay rỗng hơn, bước 6 chạy ngược.
- *Tổng* cho một glucose là −98,0 kJ/mol.
- *Một lượng chất sai thì không đủ.* Bước 5 chỉ có ketone và aldehyde, còn bước 8 và bước 9 không có chất nào trong hai chất ấy. Vậy bạn phải thay đổi ít nhất hai lượng chất. Một cách làm: bớt aldehyde, 0,007 thay cho 0,019 mmol/L, thì sửa được bước 5. Và 0,010 thay cho 0,023 với phosphoenolpyruvate, cùng 0,021 thay cho 0,030 với 2-phosphoglycerate, thì sửa được bước 8 và bước 9. Bước 7 chỉ cần thêm một chút chất có một chữ số.
- *Đừng dừng ở đó.* Bớt aldehyde thì không tốt cho bước 6, vì aldehyde đứng ở *dưới* trong thương số của nó. Với 0,007 mmol/L, bước 6 đi từ −1,3 đến +1,3 kJ/mol. Khi ấy các khay phải rỗng hơn mức 1000 trên 1, hoặc sản phẩm ít hơn 0,001. Sửa chỗ này thì kéo theo chỗ kế bên.

Vậy bốn dấu cộng không nói lượng chất nào sai. Chúng nói các nghi ngờ rộng đến đâu. Một bảng trung thực sẽ cho mỗi con số một độ không đảm bảo, còn bảng này thì không cho.

## Một cái thước khác {#sec:gly-another-ruler}

Các lượng chất là một nửa của cột số, và các giá trị chuẩn là nửa kia. Hãy lấy bộ giá trị năm 2011 [@li2011] thay cho các giá trị của bảng, và giữ nguyên các lượng chất. Bộ này đúng cho 37 °C và cho các muối của một tế bào cơ.

| Bước | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Chuẩn, bộ năm 2011 | −19,2 | 2,8 | −15,6 | 24,6 | 7,6 | 2,6 | −21,6 | 6,4 | −4,5 | −27,2 |
| Trong hồng cầu | −36,4 | −1,8 | −20,2 | +0,5 | +2,4 | −5,0 | −2,6 | +2,8 | −5,2 | −18,5 |

Table: Mười bước với một bộ giá trị chuẩn thứ hai, theo kJ/mol.

Bài báo viết các bước 5, 8 và 10 theo chiều ngược lại, nên chúng tôi đã đổi dấu của chúng. Bài ấy cho bước 6 và bước 7 thành một phản ứng, −19,0 kJ/mol, và bước 7 là phần còn lại khi bạn bớt bước 6 đi.

Bây giờ bước 7 và bước 9 đã mất dấu cộng, còn bước 4 thì có một dấu cộng. Nhưng +0,5 kJ/mol chỉ là một hệ số 1,2 trong thương số. Tổng cho một glucose là −112 kJ/mol. *Cái gì không thay đổi?* Vẫn ba cái cổng ấy: các bước 1, 3 và 10.

## Điểm của bạn {#sec:gly-numbers-points}

Hãy tự cho điểm, tất cả là hai mươi.

| Phần | Điểm | Đọc lại |
| ---------------------------------------- | ------ | ------------ |
| mười thương số, có đơn vị cho bước 4 và bước 6 | 5 | @ex:gly-the-cut |
| mười giá trị với dấu của chúng | 5 | @ex:gly-step-one |
| tỉ số cho bước 6 | 3 | @ex:gly-step-six |
| cái tổng, với "hai lần" ở đúng chỗ | 3 | @ex:gly-whole |
| các nghi can, và câu của bạn | 4 | @sec:gly-cannot-be-right |

## Kết quả không nói điều gì

- Nó không nói con đường nhanh bao nhiêu. Một bước có −33,9 kJ/mol vẫn có thể chậm.
- Đây không phải là xét nghiệm cho một người. Bảng này là trung bình của những phép đo cũ trong ống nghiệm, và không ai nên so mình với nó.

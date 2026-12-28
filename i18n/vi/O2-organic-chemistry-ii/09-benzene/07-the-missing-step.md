---
title: Bậc thang còn thiếu
source: content/O2-organic-chemistry-ii/09-benzene/07-the-missing-step.md
source_hash: 34cc0dd9
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần bút chì, thước kẻ, máy tính bỏ túi và một tờ giấy kẻ ô. Một chương trình đã đọc các con số từ các trang của NIST Chemistry WebBook, không có số nào gõ bằng tay. Chưa có người nào làm thử bài này.

## Câu hỏi

Bạn đã đọc rằng ở benzene thiếu mất 150 kJ/mol. Đừng tin vội. Đây là các lượng nhiệt đo được cùng sai số của chúng, và một bộ số thứ hai, đến từ lửa chứ không từ hydrogen. Hai bộ số có kể cùng một câu chuyện không? Và một lỗi cũ trong bộ thứ nhất có làm câu chuyện thay đổi không?

::: lab lab:bnz-missing-step (Vẽ cầu thang và tìm khoảng hụt) {kind=data data=heats-of-hydrogenation-steps}

Mọi việc ở đây chỉ làm với những con số. Đừng pha chế hỗn hợp nào trong số này.

*Bảng 1. Nhiệt toả ra khi phản ứng với hydrogen, ở thể khí tại 82 °C, tất cả lấy từ bài báo năm 1936* [@linstrom2026]. Cột số thứ nhất là số các tác giả đã in, cột thứ hai là số mà người ta tính lại năm 1970, sau khi hiệu chỉnh.

| Vòng | In năm 1936 (kJ/mol) | Đã hiệu chỉnh (kJ/mol) | Sai số (kJ/mol) |
|:--|--:|--:|--:|
| cyclohexene | 119,6 | 118,6 | 0,4 |
| cyclohexa-1,3-diene | 231,7 | 229,6 | 0,4 |
| benzene | 208,4 | 205,3 | 0,6 |

*Bảng 2. Enthalpy tạo thành của các chất khí ở 25 °C, phần lớn tìm được bằng cách đốt chất ấy* [@linstrom2026].

| Chất | $\Delta_\mathrm{f}H°$ (kJ/mol) | Sai số (kJ/mol) |
|:--|--:|--:|
| benzene | 82,9 | 0,9 |
| cyclohexa-1,3-diene | 104,58 | 0,63 |
| cyclohexene | −4,32 | 0,98 |
| cyclohexane | −123,1 | 0,8 |
| naphthalene | 150 | 10 |
| *trans*-decalin | −182,2 | 2,3 |

**Việc của bạn.**

1. **Trước khi tính.** Trong Bảng 1, diene cho nhiệt gần gấp đôi cyclohexene. Nhiều hơn gấp đôi một chút, hay ít hơn một chút? Điều đó cho bạn biết gì về hai liên kết đôi đứng cạnh nhau?
2. **Cầu thang.** Vẽ mặt sàn (cyclohexane) thành một vạch ở dưới cùng. Cho 1 cm là 25 kJ/mol. Vẽ ba vòng của Bảng 1, theo các giá trị đã hiệu chỉnh, thành những bậc ở trên sàn. Thêm một bậc bằng nét đứt ở chỗ mà ba liên kết đôi riêng rẽ sẽ đứng. Bạn có thể dùng @fig:bnz-lab-stairs làm khung.
3. **Khoảng hụt.** Tính khoảng hụt của benzene, với cyclohexene làm thước. Rồi tìm sai số của nó: nhân sai số của thước với ba, bình phương lên, cộng với bình phương của sai số kia, rồi lấy căn.
4. **Bộ số kia.** Tính nhiệt của ba bậc từ Bảng 2, và tính lại khoảng hụt. Hai khoảng hụt có khớp nhau trong phạm vi sai số không?
5. **Một cây thước khác.** Lấy diene của Bảng 1 làm thước, tức 1,5 lần nhiệt của nó. Bây giờ khoảng hụt là bao nhiêu? Bên cạnh mỗi khoảng hụt, hãy ghi tên cây thước của nó.
6. **Từng giai đoạn một.** Từ Bảng 2, hãy tìm $\Delta H$ cho từng giai đoạn riêng: từ benzene đến diene, từ diene đến cyclohexene, từ cyclohexene đến cyclohexane. Trong ba giai đoạn, giai đoạn nào không giống hai giai đoạn kia?
7. **Một lỗi cũ.** Tính khoảng hụt từ các giá trị *in* năm 1936. Nó gần như bằng khoảng hụt ở bước 3, dù số nào cũng đã thay đổi. Vì sao? Hãy nhìn ba chỗ chênh giữa hai cột, và nhìn xem mỗi vòng nhận bao nhiêu phân tử hydrogen.
8. **Hai vòng.** Từ Bảng 2, hãy tìm nhiệt cho naphthalene với năm phân tử hydrogen, và khoảng hụt của nó. Nó có gấp đôi khoảng hụt của benzene không?

**Bạn sẽ thấy gì.** Ở bước 6, một trong ba dấu khác hai dấu còn lại.
:::

::: figure fig:bnz-lab-stairs {fig=o2-09-lab-stairs-to-draw width=1}
Cầu thang còn trống cho bước 2. Mặt sàn là cyclohexane, và mỗi vạch ở bên cạnh là 25 kJ/mol.
:::

## Nếu các con số của bạn không khớp

Khoảng hụt gần 32 nghĩa là bạn đã trừ 205,3 khỏi *hai* lần 118,6. Nếu khoảng hụt ở bước 4 nhỏ hơn 0, bạn đã đánh rơi một dấu: enthalpy tạo thành của cyclohexane là số âm, và trừ đi một số âm thì thành cộng. Nếu hình của bạn không vừa tờ giấy, hãy xem lại tỉ lệ. Bậc nét đứt ở 14,2 cm.

## Đáp án cho từng bước

Hãy dừng ở đây nếu các đáp án của bạn chưa nằm trên giấy.

*Bước 1.* Hai lần 118,6 là 237,2, vậy diene cho ít hơn gấp đôi một chút. Nó bắt đầu từ chỗ thấp hơn hai liên kết đôi riêng rẽ. Láng giềng giúp nhau một chút, chừng 7,6 kJ/mol.

*Bước 2.* Các bậc ở 4,7 cm, 9,2 cm và 8,2 cm, còn bậc nét đứt ở 14,2 cm.

*Bước 3.* Khoảng hụt là $355{,}8 - 205{,}3 = 150{,}5$. Sai số là $\sqrt{(3 \times 0{,}42)^2 + 0{,}63^2} = 1{,}4$. Vậy nó là $150{,}5 \pm 1{,}4$ kJ/mol. (Với các sai số đã làm tròn trong bảng, bạn được 1,3.)

*Bước 4.* Các lượng nhiệt là 118,8 cho cyclohexene, 227,7 cho diene và 206,0 cho benzene. Khoảng hụt là 150,3 kJ/mol. Sai số của nó chừng 3,5, lớn hơn sai số của năm 1936, vì cây thước đến từ hai con số và được lấy ba lần. Hai khoảng hụt chênh nhau 0,2 và khớp nhau tốt trong phạm vi sai số. Các lượng nhiệt của năm 1936 được đo ở 82 °C, còn bộ kia ứng với 25 °C. Điều đó chỉ làm mỗi lượng nhiệt thay đổi chút ít.

*Bước 5.* Khoảng hụt là $344{,}4 - 205{,}3 = 139{,}1$ kJ/mol, với diene làm thước. Nó nhỏ hơn, vì trong diene đã có sẵn sự giúp đỡ giữa hai láng giềng.

*Bước 6.* Các giai đoạn là +21,7; −108,9 và −118,8 kJ/mol. Giai đoạn đầu đi lên. Đó là giai đoạn mở vòng electron ra.

*Bước 7.* Khoảng hụt từ các giá trị đã in là $3 \times 119{,}6 - 208{,}4 = 150{,}4$ kJ/mol. Các chỗ chênh giữa hai cột là 1,0; 2,1 và 3,1. Tức là chừng 1,0 cho mỗi phân tử hydrogen. Các số cũ đều quá lớn, và lớn thêm cùng một lượng cho mỗi phân tử hydrogen, mà trong khoảng hụt thì cây thước nhận ba phân tử và benzene cũng nhận ba. Lỗi ấy tự triệt tiêu. Một phép so sánh có thể tốt hơn những con số làm nên nó.

*Bước 8.* Nhiệt là $150 + 182{,}2 = 332{,}2$ kJ/mol, còn năm lần 118,78 là 593,9. Khoảng hụt là 262 kJ/mol, với sai số 11 hoặc 12. Gấp đôi khoảng hụt của benzene là 301. Vậy nó ít hơn gấp đôi, và chỗ chênh lớn hơn ba lần sai số.

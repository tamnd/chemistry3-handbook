---
title: Phân tử linh động
source: content/F7-symmetry-and-group-theory-in-chemistry/14-fluxional-molecules/index.md
source_hash: 36617831
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:flx-opening {fig=f7-14-opening-two-kinds-one-line width=1}
Khi đứng yên, phosphorus pentafluoride có hai loại chỗ cho fluorine. Tín hiệu của các nguyên tử fluorine, ở đây do chúng tôi vẽ chứ không đo, chỉ cho thấy một loại. Nguyên tử phosphorus tách nó thành hai vạch.
:::

Phosphorus pentafluoride, $\ce{PF5}$, có năm nguyên tử fluorine ở hai loại chỗ. Ba nguyên tử nằm quanh nguyên tử phosphorus thành một tam giác phẳng, cách nó 1,53 Å. Hai nguyên tử nằm trên và dưới tam giác, cách 1,58 Å [@cccbdbfundamentals2022]. Không phép nào của $\mathrm{D_{3h}}$ đưa một nguyên tử từ tam giác lên trục. Vậy có hai loại fluorine, và bạn biết điều này từ Chương 2.

Cộng hưởng từ là một phương pháp đếm số loại. Trong một nam châm mạnh, mỗi nguyên tử fluorine trả lời bằng tín hiệu vô tuyến của riêng nó, và các nguyên tử ở những chỗ khác nhau trả lời ở những tần số khác nhau. Vậy các nguyên tử fluorine của $\ce{PF5}$ phải cho hai tín hiệu, với độ mạnh là 3 và 2. Chúng chỉ cho một [@mitpseudorotation2026]. Một bách khoa toàn thư kể rằng người ta đã làm lạnh chất này xuống −100 °C rồi nhìn lại. Vẫn chỉ có một [@wikipediafluxional2026].

Vậy cấu trúc sai? Không. Trong phổ hồng ngoại, phân tử có năm dải. Hình dạng có hai loại chỗ thì phải như thế, còn hình chóp đáy vuông thì sẽ có sáu. Vậy lỗi ở nam châm? Cũng không. Nó đếm đúng số loại nguyên tử trong nước, trong ethanol và trong nhiều chất khác, và ngày nào các nhà hoá học cũng tin vào nó. Hai phép đo tốt, một phân tử, và hai câu trả lời không khớp nhau.

::: figure fig:flx-three-views {fig=f7-14-three-views-ammonia-maser width=1}
Ammonia: một cái chai đậy kín trong phòng thí nghiệm, phân tử tự lật ngược như một chiếc ô, và các phép của nó. Chai luôn đậy kín, và biển trên hình vẽ này chỉ nói "cẩn thận". Khí này ăn mòn: nó có thể làm bỏng da và mắt, và hít phải nó thì hại phổi [@njammonia2016].
:::

Ở Chương 1, chúng ta tự đặt cho mình một quy tắc: "Ta coi các nguyên tử đứng yên, ở điểm giữa của dao động. Khi chúng chuyển động thì sao, đó là câu hỏi cho những chương sau" (@sec:kal-move). Suốt mười ba chương, quy tắc ấy đã giúp ta rất nhiều. Đây là chương cuối, và đã đến lúc trả lời câu hỏi. Một phân tử có các nguyên tử đổi chỗ cho nhau thì có những phép nào?

## Mục tiêu

Sau chương này, bạn có thể:

- nói cho một phương pháp và một phân tử rằng phương pháp ấy thấy hình dạng đứng yên hay thấy trung bình của nhiều hình dạng;
- tính xem các nguyên tử phải đổi chỗ nhanh đến đâu để hai vạch thành một;
- giải thích vì sao mỗi mức của ammonia là một cặp, và viết ra mười hai phép của nó;
- đếm hai mươi dạng của $\ce{PF5}$, đi từ dạng này sang dạng kia, và nói vì sao ảnh trong gương ở cách xa năm bước;
- nói "đối xứng của một phân tử" nghĩa là gì khi phân tử không đứng yên.

## Bạn đã sẵn sàng chưa?

1. Nhóm $\mathrm{D_{3h}}$ có bao nhiêu phép, và chúng chia thành bao nhiêu lớp?
2. Một nhóm có 12 phép, và một nhóm con của nó có 6. Nếu xếp nhóm thành các hàng theo nhóm con ấy thì được mấy hàng?
3. Với một phân tử đứng yên, những phép nào biến bàn tay trái thành bàn tay phải?
4. Bạn nghĩ sẽ có bao nhiêu dải hồng ngoại cho một phân tử có các dao động $2\mathrm{A_1'} + 3\mathrm{E'} + 2\mathrm{A_2''} + \mathrm{E''}$ trong $\mathrm{D_{3h}}$?
5. Hai dải cách nhau 6 cm⁻¹, mà dụng cụ chỉ cho thấy một ngọn đồi. Lí do có thể là gì?

Trả lời: Ở câu 1, nó có mười hai phép trong sáu lớp (@prop:knd-count). Ở câu 2 có hai hàng (@der:mtb-lagrange). Ở câu 3, đó là những phép có soi gương: phép gương, phép nghịch đảo và các phép quay phản xạ (@def:kal-improper). Ở câu 4 có năm dải, vì chỉ $\mathrm{E'}$ và $\mathrm{A_2''}$ chứa $x$, $y$ hoặc $z$ (@prop:see-infrared). Ở câu 5, các ngọn đồi có thể rộng hơn khoảng cách giữa chúng (@sec:see-one-broad). Trong chương này bạn sẽ gặp một lí do thứ hai.

## Dự đoán

Hãy viết các số từ 1 đến 5 lên năm nguyên tử fluorine của $\ce{PF5}$. Chúng có thể ngồi theo bao nhiêu cách khác nhau? Hai cách là một nếu bạn quay được cả phân tử để cách này thành cách kia. Đó là 2, 10, 20, 60 hay 120? Hãy viết con số của bạn ra, và ghi bên cạnh bạn chắc đến đâu. Lời đáp nằm ở @ex:flx-twenty-forms.

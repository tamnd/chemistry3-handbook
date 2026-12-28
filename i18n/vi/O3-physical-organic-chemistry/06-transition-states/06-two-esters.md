---
title: Hai ester và một câu hỏi
source: content/O3-physical-organic-chemistry/06-transition-states/06-two-esters.md
source_hash: b59afc0c
translator: agent:vi-2026-12
reviewed_by: ""
---

@ex:tsx-nitro kết thúc bằng một chữ "có lẽ". Hai đường thẳng, mỗi đường bốn điểm, và một hiệu entropy lớn bằng ba lần sai số. Bây giờ bạn lấy đúng tám con số ấy và làm cho chữ "có lẽ" nhỏ lại. Bạn không cần phép đo mới nào. Bạn cần một câu hỏi hay hơn.

**Chưa có người nào thử bài này.** Chương trình của chúng tôi đã làm các phép tính, nhưng chưa có người đọc nào làm bài thực hành này cho chúng tôi.

## Hãy hỏi cả cặp {#sec:tsx-ask-the-pair}

**Câu hỏi.** Nhóm nitro có làm thay đổi *entropy* của ngọn đèo không, hay chỉ thay đổi enthalpy của nó? Bạn đoán: ______

::: lab lab:tsx-two-esters (Hai ester và một câu hỏi) {kind=data data=circular-510-lines}
Bạn cần một cái bút chì, giấy kẻ ô và một cái máy tính bỏ túi. Mọi việc đều làm với các con số. Không ai phải mở một cái chai nào.

Đây là các hằng số tốc độ của hydroxide với ethyl benzoate và với chất họ hàng của nó có một nhóm nitro ở vị trí *para*. Môi trường là acetone có nước [@nbs1951]. Cả hai hàng đến từ cùng một bài báo thời ấy, ở cùng bốn nhiệt độ.

| $t$, °C | $1/T$, 1/K | ester thường, L/(mol s) | có nhóm nitro, L/(mol s) | tỉ số $q$ | $\ln q$ |
| --- | --- | --- | --- | --- | --- |
| 0 | 0,0036610 | $3{,}02 \times 10^{-4}$ | $3{,}58 \times 10^{-2}$ | 118,5 | 4,775 |
| 15 | 0,0034704 | $1{,}27 \times 10^{-3}$ | $1{,}21 \times 10^{-1}$ | ______ | ______ |
| 25 | 0,0033540 | $2{,}87 \times 10^{-3}$ | $2{,}44 \times 10^{-1}$ | ______ | ______ |
| 40 | 0,0031934 | $9{,}56 \times 10^{-3}$ | $6{,}87 \times 10^{-1}$ | ______ | ______ |

**Việc của bạn.**

1. *Nhìn trước đã.* Không tính gì cả: nếu nhóm nitro *chỉ* thay đổi entropy thì tỉ số $q$ thay đổi theo nhiệt độ thế nào?
2. *Điền* hai cột còn trống.
3. *Tìm định luật.* Viết @eq:pas-line cho cả hai ester rồi trừ đi. Hãy chứng tỏ rằng
$$ \ln q = -\frac{\Delta\Delta H^\ddagger}{R}\cdot\frac{1}{T} + \frac{\Delta\Delta S^\ddagger}{R}. $$ {#eq:tsx-ratio-line}
   Ở đây $\Delta\Delta H^\ddagger$ là enthalpy khi có nhóm nitro trừ đi enthalpy khi không có, và với entropy cũng làm như vậy.
4. *Vẽ* $\ln q$ theo $1/T$, rồi kẻ bằng mắt đường thẳng tốt nhất qua bốn điểm. Đọc độ dốc của nó, và tính độ cao của nó tại $1/T = 0$.
5. *Thử nó.* Che một điểm đi và kẻ lại đường thẳng. Hãy làm thế với từng điểm trong bốn điểm. $\Delta\Delta S^\ddagger$ thay đổi bao nhiêu? Có lần nào nó về 0 không?
6. *Viết một câu* để trả lời câu hỏi.
:::

## Kết quả là gì {#sec:tsx-what-came-out}

Đừng đọc tiếp khi bạn chưa có một câu trả lời.

::: figure fig:tsx-data-lab-fit {fig=o3-06-data-lab-fit width=1}
Bên trái: hai đường thẳng Eyring. Chúng trông song song, và không nhìn ra được rằng chúng không song song. Bên phải: logarit của tỉ số, phóng to lên nhiều. Số liệu của Cục Tiêu chuẩn Hoa Kỳ [@nbs1951], phép khớp của chúng tôi.
:::

**Điều bạn thấy:** nếu chỉ có entropy thay đổi thì $q$ phải như nhau ở cả bốn nhiệt độ. Nhưng tỉ số giảm từ 119 xuống 72 khi nóng lên. Vậy enthalpy khác nhau, và đó là độ dốc. Và bốn điểm nằm sát đường thẳng của chúng hơn hẳn trước. Trong hai đường riêng, chúng tản mát khoảng 2 phần trăm. Trong tỉ số thì là 0,8 phần trăm.

**Các con số:** độ dốc là 1066 K, vậy $\Delta\Delta H^\ddagger = -8{,}9 \pm 0{,}2$ kJ/mol. Độ cao tại $1/T = 0$ là 0,866, vậy $\Delta\Delta S^\ddagger = +7{,}2 \pm 0{,}7$ J/(mol K). Nếu bỏ đi một điểm, entropy nằm trong khoảng từ 6,5 đến 8,5. Nó không bao giờ đến gần 0.

**Câu trả lời:** nhóm nitro thay đổi cả hai. Ở 25 °C ngọn đèo thấp hơn 11,0 kJ/mol, trong đó 8,9 là enthalpy và 2,1 là entropy.

::: figure fig:tsx-data-lab-ellipse {fig=o3-06-data-lab-ellipse width=1}
Sự khác nhau giữa hai ester, vẽ hai lần. Elip lớn coi hai đường thẳng như hai người lạ. Elip nhỏ dùng tỉ số. Đường entropy bằng 0 nằm ngoài elip nhỏ, cách một khoảng rộng.
:::

## Vì sao tỉ số lại tốt hơn nhiều đến thế? {#sec:tsx-why-the-ratio}

Vì hai ester có chung các sai số. Nếu bể nước ấm hơn con số trên nhiệt kế một chút thì *cả hai* hằng số đo ra đều quá cao, gần như cùng một thừa số. Trong tỉ số, thừa số ấy biến mất. Đó là lí do các nhà hoá học thích đo một phản ứng mới và một phản ứng cũ cạnh nhau, trong cùng một ngày và cùng một bể nước.

*Bài này bỏ qua điều gì?* Hai điều. Một sai số không chung thì ở lại trong tỉ số, và với bốn điểm thì không ai chắc được nó lớn bao nhiêu. Và chúng tôi đã gõ các con số từ ảnh chụp những trang sách cũ, một lần, rồi thêm một lần nữa. Chưa có người nào đối chiếu chúng với trang sách. Một chữ số sai sẽ trông như hoá học.

Còn con số +7 *có nghĩa* gì? Chúng ta chỉ đoán được thôi. Có lẽ nhóm nitro nhận một phần điện tích ở trên đèo, và khi ấy nước có ít thứ phải giữ hơn. Cũng có lẽ không. Con số nói bao nhiêu. Nó không nói vì sao.

---
title: Lấy công thức đi
source: content/Q1-quantum-chemistry/08-helium/06-take-the-formula-away.md
source_hash: 9c64ca06
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần chín con số, một máy tính và giấy kẻ ô vuông. Một chương trình đã lấy các con số từ những câu trả lời của một cơ sở dữ liệu, không phải gõ tay. Chưa có người nào so chúng với các trang của cơ sở ấy.

## Câu hỏi

@eq:hli-row là một công thức có một phân số ở trong, $\tfrac5{16}$. Nếu ta không nói cho bảng, bảng có biết phân số ấy không? Và còn lại gì khi bạn lấy công thức đi?

::: lab lab:hli-one-family (Một công thức cho chín cái giá) {kind=data data=helium-like-ions}

Mọi việc ở đây chỉ làm với các con số. Cái giá của electron thứ nhất, tính bằng eV [@kramida2024]:

| Ion | He | Li⁺ | Be²⁺ | B³⁺ | C⁴⁺ | N⁵⁺ | O⁶⁺ | Ne⁸⁺ | Ca¹⁸⁺ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $Z$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 20 |
| $I$ | 24,587 | 75,640 | 153,896 | 259,374 | 392,091 | 552,067 | 739,327 | 1195,808 | 5128,858 |

Chỉ có cái giá của helium là đo được. Tám số kia đến từ một lí thuyết đầy đủ.

**Việc của bạn.**

1. **Biến nó thành một đường thẳng.** Với một electron, cái giá là $13{,}6057\ \mathrm{eV} \times Z^2$. Vậy hãy lấy căn, $\sqrt{I/13{,}6057\ \mathrm{eV}}$, rồi vẽ nó theo $Z$.
2. **Đọc đường thẳng.** Hãy tìm độ dốc của nó giữa Li⁺ và O⁶⁺. Nó cắt trục $Z$ ở đâu?
3. **Lấy công thức đi.** Hãy tính $\left[\left(Z - \tfrac5{16}\right)^2 - \tfrac12Z^2\right] \times 27{,}21138$ eV cho mỗi ion, rồi lấy bảng trừ đi số ấy.
4. **Vẽ phần còn lại.** Hãy vẽ nó theo $Z$. Ở đâu nó phẳng, và ở đâu nó rời khỏi phần phẳng?
5. **Lấy một electron làm nhân chứng.** Cái giá của electron *thứ hai* là 54,418 (He⁺); 122,454 (Li²⁺); 489,993 (C⁵⁺); 871,410 (O⁷⁺); 1362,199 (Ne⁹⁺) và 5469,864 eV (Ca¹⁹⁺). Hãy lấy chúng trừ đi $13{,}6057\ \mathrm{eV} \times Z^2$. Ở đây không có bạn cặp nào. Phần còn lại này là gì?
6. **Nhìn lần thứ hai.** Công thức nói gì với $Z = 1$?

:::

::: figure fig:hli-data-lab-roots {fig=q1-08-data-lab-roots width=0.9}
Bước thứ nhất của bài thực hành. Căn của cái giá theo điện tích của hạt nhân, cho chín ion. Đường nét đứt cũng là như thế, cho một electron không có bạn cặp.
:::

## So sánh

Hãy tự làm phần của bạn trước. Đây là các con số của chúng tôi.

- **Các căn.** 1,344; 2,358; 3,363; 4,366; 5,368; 6,370; 7,372; 9,375 và 19,416.
- **Đường thẳng.** Độ dốc giữa Li⁺ và O⁶⁺ là 1,003. Đường thẳng cắt trục ở gần $Z = 0{,}65$. Vậy electron thứ nhất tốn chừng bằng trong một nguyên tử có một electron và bớt đi từ 0,63 đến 0,65 proton.
- **Đó có phải $\tfrac5{16}$ không?** Nó lớn gấp đôi, $\tfrac58 = 0{,}625$. Với $Z$ lớn, @eq:hli-row gần bằng $\tfrac12\left(Z - \tfrac58\right)^2$: hãy nhân cả hai ra, và hai số hạng đầu giống nhau. Vậy bảng có biết phân số ấy. Nó cho thấy phân số ấy gấp đôi, vì lực đẩy thuộc về cặp electron. Trong kích thước, mỗi electron có một nửa lực đẩy, còn electron rời đi thì mang theo toàn bộ lực đẩy (@sec:hli-not-the-nucleus).
- **Phần còn lại.** 1,52; 1,55; 1,58; 1,61; 1,67; 1,78; 1,96; 2,65 và 24,07 eV.
- **Nhân chứng.** −0,005; 0,003; 0,19; 0,65; 1,63 và 27,6 eV. Số thứ nhất ở dưới số không, vì hạt nhân của helium có chuyển động một chút.
- **Nhìn lần thứ hai.** −0,74 eV. Theo công thức, H⁻ không giữ được electron thứ hai. Với phần còn lại 1,52 eV thì nó giữ được.

**Số liệu nói gì.** Phần còn lại có hai phần. Một phần có ngay từ đầu và hầu như không thay đổi, khoảng 1,5 eV. Nhân chứng không có phần ấy, vậy nó cần *hai* electron: đó là phần chúng được lợi nhờ dạng tốt hơn của đám mây và nhờ tránh nhau. Phần kia lúc đầu không có gì, rồi tăng nhanh hơn $Z^2$ rất nhiều. Nhân chứng cũng có phần này, vậy nó chỉ cần *một* electron, một electron nhanh. Đó là thuyết tương đối.

**Còn lại điều gì.** Ở calcium, nhân chứng thiếu 27,6 eV còn cặp electron thiếu 24,1 eV. Nếu lấy số sau trừ số trước, bạn được −3,5 eV chứ không phải +1,5. Vậy hai phần không cộng lại đơn giản như thế. Khi có bạn cặp, electron thứ nhất chậm hơn một chút, và bạn cặp nhanh lên khi ở lại một mình. Chín con số không nói được nhiều hơn.

**Câu hỏi cuối.** Tám trong chín con số không phải là số đo. Chúng đến từ một lí thuyết tốt hơn của ta rất nhiều. Những kết luận nào của bài này vẫn đứng vững nếu bạn chỉ có một con số đo được? Và bạn sẽ xin phép đo nào trước tiên?

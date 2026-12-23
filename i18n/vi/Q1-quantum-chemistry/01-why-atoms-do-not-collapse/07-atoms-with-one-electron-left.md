---
title: Những nguyên tử còn lại một electron
source: content/Q1-quantum-chemistry/01-why-atoms-do-not-collapse/07-atoms-with-one-electron-left.md
source_hash: 5af11365
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần bảng dưới đây và một máy tính cầm tay, hoặc một bảng tính. Mọi bước sóng đều lấy từ cùng một cơ sở dữ liệu, và một chương trình đã chép chúng. Chưa có người nào so bảng này với cơ sở dữ liệu.

## Câu hỏi {#sec:col-data-question}

Lấy hết electron của một nguyên tử argon, chỉ chừa lại một. Thứ còn lại là một nguyên tử hydrogen có hạt nhân mang điện tích 18. Định luật của ta nói rằng các năng lượng của nó bằng $18^2 = 324$ lần của hydrogen. Có đúng không? Và nếu nó hơi sai, bạn có tìm ra được nó sai *như thế nào* từ chính các con số không?

::: lab lab:col-one-electron-left (Chia cho bình phương) {kind=data data=one-electron-ions}

**Các con số.** Bảng ghi ánh sáng mà electron phát ra khi rơi từ mức thứ hai xuống mức thứ nhất. Các bước sóng là số đo [@kramida2024]. Số trong ngoặc là độ không đảm bảo đo của chữ số cuối. Chỗ nào không có ngoặc là cơ sở dữ liệu không cho, và bạn không nên tin hẳn vào chữ số cuối.

| Ion | $Z$ | $\lambda$, nm | $E$ của bạn, eV | $E/Z^2$ của bạn, eV |
| --- | ---: | ---: | --- | --- |
| $\ce{H}$ | 1 | 121,5670(2) | | |
| $\ce{Li^2+}$ | 3 | 13,50 | | |
| $\ce{Be^3+}$ | 4 | 7,593 | | |
| $\ce{B^4+}$ | 5 | 4,859(6) | | |
| $\ce{Na^10+}$ | 11 | 1,0027(3) | | |
| $\ce{Mg^11+}$ | 12 | 0,84201 | | |
| $\ce{Al^12+}$ | 13 | 0,71709 | | |
| $\ce{Ar^17+}$ | 18 | 0,373111(2) | | |

Từ natri (sodium) trở đi có hai vạch nằm sát nhau. Bảng ghi vạch mạnh hơn.

**Việc của bạn.**

1. **Năng lượng.** Đổi mỗi bước sóng ra năng lượng bằng $E = \qty{1239.842}{eV.nm}/\lambda$.
2. **Chia.** Tính $E/Z^2$. Nếu @law:col-scaling đúng mãi mãi thì phải ra số nào?
3. **Nhìn các chữ số.** Chữ số cuối của $\lambda$ có thể làm $E/Z^2$ xê dịch bao nhiêu, với $\ce{Li^2+}$ và với argon? Những số nào của bạn khác nhau nhiều hơn mức ấy?
4. **Vẽ.** Vẽ $E/Z^2$ theo $Z^2$, với trục đứng từ 10,19 đến 10,27 eV. Các chấm có nằm ngang không? Chúng có thẳng hàng không?
5. **Phần tăng.** Argon cao hơn hydrogen bao nhiêu phần trăm? Hãy so với $(v/c)^2$ tính từ @eq:col-speed.
6. **Dự đoán.** Lưu huỳnh (sulfur) có $Z$ = 16 và không có trong bảng. Hãy kẻ một đường thẳng bằng mắt hoặc bằng phép khớp. $\ce{S^15+}$ có bước sóng bao nhiêu? Hãy viết số ấy ra trước khi đọc tiếp.

:::

## So sánh {#sec:col-data-compare}

Hãy tự làm trước. Đây là các số của chúng tôi.

| Ion | $E$, eV | $E/Z^2$, eV |
| --- | ---: | ---: |
| $\ce{H}$ | 10,199 | 10,199 |
| $\ce{Li^2+}$ | 91,84 | 10,204 |
| $\ce{Be^3+}$ | 163,29 | 10,205 |
| $\ce{B^4+}$ | 255,16 | 10,207 |
| $\ce{Na^10+}$ | 1236,5 | 10,219 |
| $\ce{Mg^11+}$ | 1472,5 | 10,226 |
| $\ce{Al^12+}$ | 1729,0 | 10,231 |
| $\ce{Ar^17+}$ | 3323,0 | 10,256 |

- **Có nằm ngang không.** Từ $Z^2 = 1$ đến $Z^2 = 324$, năng lượng tăng từ 10 lên 3323 eV, mà tỉ số chỉ dời chừng nửa phần trăm. Làm câu trả lời đầu tiên thì định luật này xuất sắc. Nhưng phần tăng là có thật. Với argon, độ không đảm bảo đo của bước sóng làm tỉ số xê dịch chưa đến 0,0001 eV, còn phần tăng là 0,057 eV.
- **Đường thẳng.** Phép khớp cho $E/Z^2 = 10{,}2013 + 1{,}68 \times 10^{-4}\,Z^2$ (@fig:col-lab-line). Một phần nhỏ của các bước đầu, đến chừng 0,005 eV, là do khối lượng rút gọn: hạt nhân lithium (liti) nặng hơn proton nên ít nhúc nhích hơn.
- **Phần tăng.** Argon cao hơn hydrogen 0,56 phần trăm, còn $(v/c)^2 = (18/137)^2$ là 1,73 phần trăm. Vậy phần tăng bằng chừng một phần ba của $(v/c)^2$. Với bước nhảy này, lí thuyết đầy đủ cho $\tfrac{5}{16}$ của nó, tức 0,54 phần trăm, và khối lượng rút gọn thêm vài phần trăm của một phần trăm.
- **Lưu huỳnh.** Đường thẳng cho $E = 10{,}2444 \times 256 = 2622{,}6$ eV và 0,47276 nm. Cơ sở dữ liệu có một vạch đo được ở 0,47276(4) nm. Nếu bỏ qua phần tăng, bạn đã nói 0,4749 nm, và sai gấp năm mươi lần độ không đảm bảo đo.

::: figure fig:col-lab-line {fig=q1-01-lab-line-of-ions width=0.85}
Các năng lượng chia cho $Z^2$, vẽ theo $Z^2$, cùng với đường thẳng của phép khớp. Chấm rỗng là lưu huỳnh. Nó không được dùng để tìm đường thẳng.
:::

::: pitfall pit:col-computed-values (Đo được hay tính ra?)
Cơ sở dữ liệu ấy còn có năng lượng cần để lấy electron cuối cùng của từng ion này: với argon là 4426,224 eV, đủ bảy chữ số. Dùng số ấy để thử thì có tốt hơn không? Không. Ở đó các giá trị này nằm trong ngoặc, nghĩa là có người đã tính ra chúng. Chúng đến từ chính lí thuyết mà bạn muốn thử. Vậy lúc nào cũng hãy hỏi trước: con số trong bảng có phải đọc từ một dụng cụ không?
:::

**Số liệu loại bỏ điều gì.** Loại bỏ ý rằng năng lượng đi đúng theo $Z^2$. Công thức $p^2/(2m)$ đã đến giới hạn của nó, và bạn đã nhìn thấy giới hạn ấy.

**Số liệu không nói được điều gì.** Không nói được *vì sao* tỉ số tăng. Các con số chỉ nói rằng nó tăng theo $Z^2$, giống như bình phương của tốc độ. Đó là một gợi ý tốt, chưa phải là chứng minh.

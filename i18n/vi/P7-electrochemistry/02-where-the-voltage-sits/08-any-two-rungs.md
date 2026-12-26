---
title: Hai nấc bất kì
source: content/P7-electrochemistry/02-where-the-voltage-sits/08-any-two-rungs.md
source_hash: 9329fb74
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây và một máy tính bỏ túi hoặc một bảng tính. Các con số lấy từ bộ dữ liệu của Tập P2. Chưa có người nào so chúng với các trang của bản báo cáo.

## Câu hỏi

Mười con số dự đoán được 45 pin. Nghe như được cho không. Việc ấy chỉ thành nếu mỗi điện cực mang phần của riêng nó vào mọi pin và không bao giờ để ý điện cực bên kia là ai. Bạn tính 45 điện áp, rồi đặt bảng thứ hai bên cạnh. Ở đâu hai bảng không khớp, bạn sẽ tìm ra *điện cực nào* là thủ phạm mà không cần lại gần một cái pin nào.

::: lab lab:sit-any-two-rungs (Mười con số và bốn mươi lăm pin) {kind=data data=P2/nbs-270 materials=none}

Các năng lượng Gibbs tạo thành là ở 25 °C, từ các bảng của Cục Tiêu chuẩn Quốc gia Hoa Kỳ [@wagman1968]. Với một kim loại, với $\ce{Br2}$ lỏng và với $\ce{Cl2}$, giá trị bằng 0.

| Cặp | Khi nhận electron | $\Delta_\mathrm{f}G^\circ$, kJ/mol |
| ------------ | ------------------------ | ------------------------ |
| magnesium | $\ce{Mg^2+ + 2e- -> Mg}$ | $\ce{Mg^2+}$ −454,8 |
| kẽm | $\ce{Zn^2+ + 2e- -> Zn}$ | $\ce{Zn^2+}$ −147,06 |
| sắt | $\ce{Fe^2+ + 2e- -> Fe}$ | $\ce{Fe^2+}$ −78,90 |
| chì | $\ce{Pb^2+ + 2e- -> Pb}$ | $\ce{Pb^2+}$ −24,43 |
| silver chloride | $\ce{AgCl + e- -> Ag + Cl-}$ | $\ce{AgCl}$ −109,79; $\ce{Cl-}$ −131,23 |
| đồng | $\ce{Cu^2+ + 2e- -> Cu}$ | $\ce{Cu^2+}$ 65,49 |
| hai ion sắt | $\ce{Fe^3+ + e- -> Fe^2+}$ | $\ce{Fe^3+}$ −4,7; $\ce{Fe^2+}$ −78,90 |
| bạc | $\ce{Ag+ + e- -> Ag}$ | $\ce{Ag+}$ 77,11 |
| bromine | $\ce{Br2 + 2e- -> 2Br-}$ | $\ce{Br-}$ −103,96 |
| chlorine | $\ce{Cl2 + 2e- -> 2Cl-}$ | $\ce{Cl-}$ −131,23 |

**Việc của bạn.**

1. Tính $E^\circ = -\Delta G/(zF)$ cho mỗi cặp, với $F = \qty{96.485}{kJ/(V mol)}$. Làm tròn đến milivôn. Cẩn thận với dấu của hai cặp cuối.
2. Chuyển cả mười con số sang thước của silver chloride.
3. Lập một bảng tam giác: các cặp theo thứ tự ở bên trái và ở hàng trên cùng, trong mỗi ô là điện áp của pin. Làm một lần với thước thứ nhất và một lần với thước thứ hai.
4. Trong bao nhiêu pin của 45 pin thì kẽm cho electron? Pin nào có điện áp lớn nhất, và pin nào nhỏ nhất?
5. Bảng thứ hai ở bên dưới [@wikipediastandardpotentials2026]. Từ nó hãy tính các pin kẽm với đồng, kẽm với bạc, sắt với silver chloride và magnesium với đồng. So sánh.
6. Quyết định xem hai bảng không khớp nhau ở những cặp nào. Hãy nói vì sao bạn biết đó là cặp này chứ không phải cặp ở bên kia.

| Cặp | Mg | Zn | Fe | Pb | AgCl | Cu | hai ion sắt | Ag | $\ce{Br2}$ | $\ce{Cl2}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bảng thứ hai, V | −2,372 | −0,7618 | −0,44 | −0,126 | 0,2223 | 0,337 | 0,771 | 0,7996 | 1,066 | 1,36 |

:::

Hãy tự làm trước. Phần còn lại của trang này có kết quả của chúng tôi.

## So sánh

| Cặp | so với hydrogen, V | so với silver chloride, V |
| --- | --- | --- |
| magnesium | −2,357 | −2,579 |
| kẽm | −0,762 | −0,984 |
| sắt | −0,409 | −0,631 |
| chì | −0,127 | −0,349 |
| silver chloride | 0,222 | 0 |
| đồng | 0,339 | 0,117 |
| hai ion sắt | 0,769 | 0,547 |
| bạc | 0,799 | 0,577 |
| bromine | 1,077 | 0,855 |
| chlorine | 1,360 | 1,138 |

::: figure fig:sit-any-two-rungs {fig=p7-02-any-two-rungs width=1}
45 điện áp mà mười cặp cho được khi ghép với nhau, tính bằng vôn, từ [@wagman1968]. Cặp ở bên trái cho electron. Các ô có khung khác bảng thứ hai hơn 10 mV.
:::

**Bảng tam giác.** Hai cái thước cho cùng 45 con số. Nếu số của bạn lệch một milivôn thì bạn đã làm tròn trước khi trừ. Kẽm cho electron trong tám trên chín pin của nó, tất cả trừ pin với magnesium. Điện áp lớn nhất là của magnesium và chlorine, 3,717 V. Nhỏ nhất là của hai ion sắt với bạc, 0,030 V.

**Bảng thứ hai.**

| Pin | từ mười năng lượng Gibbs, V | từ bảng thứ hai, V | chỗ khác nhau, mV |
| --- | --- | --- | --- |
| kẽm với đồng | 1,101 | 1,099 | 2 |
| kẽm với bạc | 1,561 | 1,561 | 0 |
| sắt với silver chloride | 0,631 | 0,662 | −31 |
| magnesium với đồng | 2,696 | 2,709 | −13 |

**Ai là thủ phạm?** (Bảng lấy các con số đã in trừ cho nhau.) Hãy nhìn các khung trong @fig:sit-any-two-rungs. Chúng không nằm lung tung. Chúng đứng thành hàng và thành cột: sắt, magnesium và bromine. Kẽm khớp với bạc, bạc khớp với chlorine và chlorine khớp với chì. Hễ sắt vào cuộc là lệch khoảng 30 mV. Vậy thủ phạm là sắt chứ không phải chín cặp ghép với nó. Nếu bạn bỏ ba cặp này ra thì còn 21 pin, và tất cả đều khớp trong vòng 5 mV.

**Bảng nào đúng về sắt?** Chúng tôi không biết, và bảng tam giác không nói được. Nó chỉ nói rằng hai bảng khác nhau. Chúng tôi cũng không biết hai bảng độc lập với nhau đến đâu, vì bảng thứ hai gom các giá trị từ nhiều sổ tay. Một phép đo mới có nguồn và ngày tháng thì giúp được. Một bảng thứ ba thì không, nếu nó chép từ một trong hai bảng này.

**31 mV đáng giá bao nhiêu?** Với hai electron, đó là $2 \times 96{\,}485 \times 0{,}031 = \qty{6.0}{kJ/mol}$. Trong một hằng số cân bằng, đó là hệ số 11. Một chỗ lệch trông nhỏ trên cái thước vôn lại là lớn trong hoá học.

## Thay đổi một điều

- Thay đổi giá trị của $\ce{Zn^2+}$ đi 1 kJ/mol. Bao nhiêu pin trong 45 pin thay đổi, và thay đổi bao nhiêu? Nếu bạn thay đổi $\ce{Cl-}$ đi 1 kJ/mol thì sao?
- Lấy đồng làm mốc 0. Bây giờ những cặp nào âm?
- Trong bảng tam giác, hãy tìm hai pin mà điện áp cộng lại bằng điện áp của một pin thứ ba. Có bao nhiêu bộ ba như thế? Bạn không cần liệt kê. Hãy đếm số cách chọn ba cặp từ mười cặp.

---
title: Tóm tắt
source: content/P4-chemical-kinetics/12-in-a-crowd/summary.md
source_hash: 5677d579
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đám đông làm hai việc với một cặp bạn phản ứng. Nó giữ hai bên xa nhau rất lâu, rồi nó giữ hai bên ở lại với nhau. @fig:cro-summary đặt cả chương lên một trang.

::: figure fig:cro-summary {fig=p4-12-summary-crowd width=1}
Một chất lỏng làm gì với một phản ứng: cái lồng, giới hạn, các điện tích, muối và bàn tay giữ ngọn đồi.
:::

- *Cái lồng.* Trong chất lỏng, hai bạn phản ứng hiếm khi gặp nhau, rồi chạm nhau khoảng một trăm lần. Ánh sáng mở một phân tử ra đã cho thấy điều đó: nhiều cặp nối lại trước khi rời nhau (@sec:the-cage).
- *Giới hạn.* Nếu mỗi lần chạm đầu tiên đều đáng kể thì hằng số là $4\pi Dd\,N_\mathrm{A}$. Với hai bạn cùng kích thước, nó là $8RT/(3\eta)$, và kích thước biến mất. Trong nước ở 25 °C, đó là 7,4 tỉ L/(mol s) (@law:cro-smoluchowski).
- *Đường đi và hành động.* Hai sức cản nối tiếp nhau. Sức cản lớn hơn định ra tốc độ. Hãy làm chất lỏng sánh hơn, và bạn thấy đó là cái nào (@law:cro-way-and-act).
- *Các điện tích.* Trong nước, năng lượng hút của hai điện tích đơn lớn bằng $RT$ ở 0,72 nm. Vậy một điện tích làm giới hạn thay đổi khoảng hai lần, chứ không phải theo luỹ thừa của mười (@law:cro-charge-factor).
- *Hai ion nhanh hơn.* $\ce{H3O+}$ và $\ce{OH-}$ đạt $1{,}4 \times 10^{11}$. Một nửa lí do là lực hút. Nửa lớn hơn là một proton được chuyền tay dọc một chuỗi.
- *Muối.* Cùng dấu thì nhanh lên, trái dấu thì chậm đi, còn một bạn trung hoà thì không nhận ra gì (@law:cro-salt). Định luật này dành cho các dung dịch loãng.
- *Dung môi và ngọn đồi.* Một dung môi giữ chỗ xuất phát và giữ con đèo, và chỉ có hiệu là đáng kể. Nhanh gấp 150 000 lần là 29,5 kJ/mol, hơn một liên kết hydrogen một chút.
- *Bài thực hành.* Một đường thẳng có độ dốc 1,2 ở chỗ định luật có 2,0. Chỉ thẳng thôi thì chưa đủ (@lab:cro-salt-of-1979).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $p_\text{thoát} = 1 - d/r_0$ | @eq:cro-escape | không có điện tích, chất lỏng trơn đều, mỗi lần chạm là nối lại |
| $k_\mathrm{D} = 4\pi Dd\,N_\mathrm{A}$ | @eq:cro-smoluchowski | không có điện tích, dòng chảy ổn định |
| $k_\mathrm{D} = 8RT/(3\eta)$ | @eq:cro-limit | hai quả cầu cùng kích thước, đi như Stokes nói |
| $1/k = 1/k_\mathrm{D} + 1/k_\mathrm{act}$ | @eq:cro-way-and-act | dòng chảy ổn định |
| $f = x/(\mathrm{e}^x - 1)$ | @eq:cro-charge-factor | điện tích điểm, không có muối |
| $\lg(k/k_0) = 1{,}02\,z_\mathrm{A}z_\mathrm{B}\sqrt I/(1 + \sqrt I)$ | @eq:cro-salt | nước ở 25 °C, $I$ đến khoảng 0,1 mol/L |
| $\Delta G^\ddagger = \Delta G^\ddagger_0 + h_\text{đầu} - h_\text{đèo}$ | @eq:cro-two-holds | luôn luôn, nhưng hiếm khi biết được hai lần giữ |

Không công thức nào trong số này đúng đến một phần trăm. Sáu công thức đầu coi chất lỏng như thể nó không có hạt, mà các phân tử thì lớn ngang các hạt ấy.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $D$ | hệ số khuếch tán, m²/s; với một cặp là tổng của cả hai | @rem:cro-diffusion |
| $d$, $r_0$ | khoảng cách giữa hai tâm lúc chạm nhau và lúc xuất phát, nm | @sec:the-cage |
| $\eta$ | độ nhớt, Pa s; 1 mPa s xấp xỉ độ nhớt của nước | @sec:the-speed-limit |
| $k_\mathrm{D}$ | hằng số của đường đi, tức giới hạn, L/(mol s) | @sec:the-speed-limit |
| $k_\mathrm{act}$ | hằng số của hành động, L/(mol s) | @sec:fast-and-slow-partners |
| $\varepsilon$ | hằng số điện môi tương đối, không có đơn vị | @sec:partners-with-charges |
| $r_\mathrm{c}$ | khoảng cách ở đó năng lượng hút của hai điện tích đơn bằng $RT$, nm | @sec:partners-with-charges |
| $f$, $x$ | hệ số của các điện tích, và năng lượng lúc chạm nhau chia cho $RT$ | @sec:partners-with-charges |
| $I$ | lực ion, mol/L | @sec:a-pinch-of-salt |
| $k_0$ | hằng số khi không có muối | @sec:a-pinch-of-salt |
| $h_\text{đầu}$, $h_\text{đèo}$ | dung môi hạ chỗ xuất phát và con đèo xuống bao nhiêu, kJ/mol | @sec:the-solvent-moves-the-hill |

## Sáu câu hỏi cho ngày mai

Ngày mai, hãy gấp sách lại rồi trả lời. Nếu câu nào không ra, hãy đến mục ghi trong ngoặc.

1. Theo nghĩa nào thì các bạn phản ứng trong nước gặp nhau *ít hơn* trong chất khí, và theo nghĩa nào thì *nhiều hơn*? (@sec:the-cage)
2. Vì sao kích thước của hai bạn bằng nhau không quan trọng với giới hạn? (@sec:the-speed-limit)
3. Bạn có một hằng số $10^9$ L/(mol s). Bằng phép thử nào bạn biết được cái gì định ra nó? (@sec:fast-and-slow-partners)
4. Vì sao proton trong nước nhanh đến thế, dù nó không bơi nhanh? (@sec:partners-with-charges)
5. Hai ion âm phản ứng, và bạn thêm một muối. Điều gì xảy ra, và vì sao? (@sec:a-pinch-of-salt)
6. Điện tích hình thành, trải rộng, biến mất: giai đoạn nào được lợi từ một dung môi phân cực? (@sec:the-solvent-moves-the-hill)

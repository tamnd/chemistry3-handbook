---
title: Chín ester và một đường thẳng
source: content/O3-physical-organic-chemistry/07-the-hammett-equation/06-nine-esters-and-one-line.md
source_hash: 67893e63
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bút chì, thước, máy tính bỏ túi và giấy kẻ ô, hoặc một bảng tính. Các con số được gõ hai lần từ một cuốn sách năm 1977, và hai bản đã được so với nhau. Chưa có người nào làm thử trang này.

## Câu hỏi

Có người đã đo chín hằng số tốc độ và không viết chữ nào về cơ chế. Bạn nói được gì về ngọn đèo của phản ứng này, và bạn chắc đến đâu? Bạn đã đọc câu trả lời ở Mục 7.2. Ở đây bạn tự làm ra nó, và bạn tìm xem điểm nào trong chín điểm gánh nó.

:::: lab lab:ham-nine-esters (Từ chín chiếc đồng hồ đến một câu về ngọn đèo) {kind=data data=ethyl-benzoates}

Mọi việc ở đây chỉ làm với các con số. Đừng pha hỗn hợp nào trong số này.

*Các con số* [@roberts1977]. Các acid: trong nước ở 25 °C. Các ester: các ethyl benzoate với hydroxide trong ethanol 85% ở 30 °C, $k$ tính bằng L/(mol s).

| Khách | $10^5 K_\mathrm{a}$ của acid | $10^5 k$ của ester | σ | $\lg(k/k_0)$ |
| ------ | ------ | ------ | ------ | ------ |
| không có | 6,27 | 81,7 | 0 | 0 |
| *m*-$\ce{CH3}$ | 5,35 | 57,7 | | |
| *p*-$\ce{CH3}$ | 4,24 | 38,2 | | |
| *p*-$\ce{OCH3}$ | 3,38 | 17,5 | | |
| *p*-$\ce{F}$ | 7,22 | 251 | | |
| *m*-$\ce{Cl}$ | 14,8 | 605 | | |
| *p*-$\ce{Cl}$ | 10,5 | 353 | | |
| *m*-$\ce{NO2}$ | 32,1 | 5180 | | |
| *p*-$\ce{NO2}$ | 37,0 | 8480 | | |

**Việc của bạn.**

1. **Nói trước đã.** Hãy viết ra giai đoạn chậm khi hydroxide tấn công một ester. Trên đường lên đèo, điện tích nào đến gần vòng? Độ dốc phải có dấu gì? Hãy viết cả dấu nào sẽ chứng tỏ bạn sai.
2. **Cái thước.** Hãy tính σ của từng vị khách từ các acid (@eq:ham-sigma). Ghi hai chữ số sau dấu phẩy.
3. **Các tốc độ.** Hãy tính $\lg(k/k_0)$ cho từng ester.
4. **Các điểm trước, đường thẳng sau.** Hãy vẽ chín điểm, với σ hướng sang phải. Đừng kẻ đường thẳng vội. Hai điểm nào sẽ nằm lệch nhất? Hãy khoanh chúng lại.
5. **Đường thẳng.** Hãy khớp đường thẳng. Bảng tính có hàm `LINEST` cho độ dốc và sai số chuẩn của nó (@sec:fit-linest). Nếu làm trên giấy, hãy đặt một cái thước trong suốt qua các điểm, rồi cho hai đường thẳng, dốc nhất và thoải nhất, mà bạn vẫn còn bênh được. Hãy viết độ dốc cùng sai số và số điểm.
6. **Một vị khách.** Ester nitro ở *para* nhanh gấp mấy lần ester thường? Đường thẳng của bạn dự đoán bao nhiêu cho nó? Hãy tách hai con số ấy ra: một con số là đo được, con số kia thì không.
7. **Bỏ đi một điểm.** Hãy khớp lại khi không có nitro ở *para*, rồi khi không có methoxy ở *para*. Độ dốc dời đi bao nhiêu? Sai số của nó lớn lên bao nhiêu? Bây giờ hãy trả nitro ở *para* về chỗ, bỏ fluoro ở *para* ra, và nhìn $R^2$.
8. **Một vị khách từ bên ngoài.** Một bảng khác có ester amino ở *para*, $\sigma = -0{,}66$. Trong acetone có nước ở 25 °C, nó có $k = 8{,}40 \times 10^{-5}$, còn ester thường có $2{,}87 \times 10^{-3}$ L/(mol s) [@nbs1951]. Hãy đặt điểm này vào hình của bạn bằng một kí hiệu khác, và giải thích trong một dòng vì sao không được đưa nó vào phép khớp.
9. **Ba câu.** Hãy viết đường thẳng cho thấy điều gì, loại bỏ điều gì, và điều gì còn để ngỏ.

**Bạn nên thấy gì.** Các điểm của bước 3 đi từ −0,67 đến 2,02. Nếu đường thẳng của bạn có độ dốc âm, bạn đã chia $k_0$ cho $k$.
::::

::: figure fig:ham-milestone-sheet {fig=o3-07-milestone-sheet width=1}
Một tờ giấy cho bài làm của bạn. Hai cột bên phải là của bạn.
:::

## Nếu các điểm của bạn không khớp

Nếu độ dốc nào cũng lớn gấp 2,3 lần, thì một trong hai logarit là logarit tự nhiên. Nếu chỉ một điểm nằm lệch xa, hãy nhìn lại chỗ ngồi: chloro ở *meta* và chloro ở *para* rất dễ bị đổi cho nhau. Nếu đường thẳng đi chệch ester thường một chút thì không sao cả. Đó là một trong chín điểm, và nó không có quyền riêng nào để được nằm trên đường thẳng.

## So sánh

Hãy dừng ở đây nếu ba câu của bạn chưa nằm trên giấy.

::: figure fig:ham-milestone-line {fig=o3-07-milestone-line width=1}
Chín điểm với đường thẳng tốt nhất, hai điểm lệch nhất được khoanh lại, và ester amino từ dung môi khác là một điểm rỗng.
:::

| Bước | Kết quả |
| ------ | ------------------------------------ |
| 1 | một dấu trừ đến gần vòng, nên độ dốc dương. Một độ dốc âm sẽ loại bỏ giai đoạn này |
| 2 | −0,27 cho methoxy ở *para*; −0,17; −0,07; 0; 0,06; 0,22; 0,37; 0,71; và 0,77 cho nitro ở *para* |
| 3 | −0,67; −0,33; −0,15; 0; 0,49; 0,64; 0,87; 1,80; 2,02, theo cùng thứ tự |
| 4 | lệch nhất là fluoro ở *para*, cao hơn đường thẳng 0,27, và chloro ở *meta*, thấp hơn 0,12 |
| 5 | $2{,}48 \pm 0{,}11$, chín điểm, $R^2 = 0{,}985$. Cuốn sách ghi 2,43 |
| 6 | 104 lần, đo được. Đường thẳng của cuốn sách với σ bằng 0,78 của nó dự đoán 79 lần |
| 7 | không có nitro ở *para*: $2{,}45 \pm 0{,}15$; không có methoxy ở *para*: $2{,}44 \pm 0{,}13$; không có fluoro ở *para*: $2{,}52 \pm 0{,}06$ và $R^2 = 0{,}997$ |
| 8 | chậm hơn ester thường 34 lần, còn dự đoán là 43 lần. Dung môi và nhiệt độ đều khác, nên $k_0$ cũng là một số khác |

*Bước 7* là bước đáng nghĩ nhất. Điểm ở đầu mút có một cánh tay đòn dài, nhưng nó tình cờ nằm đúng chỗ mà các điểm kia muốn đường thẳng đi qua. Vậy bỏ nó đi cũng được, và chỉ sai số lớn lên. Fluoro ở *para* nằm lệch nhất, và không có nó thì hình đẹp hơn hẳn. Bạn có bỏ nó ra không? Bạn không có lí do nào đã viết ra trước khi nhìn thấy nó. Vậy nó ở lại, và bạn viết rằng nó nằm cao hơn đường thẳng 0,27.

*Bước 9.* Ba câu của bạn có thể như sau. **Cho thấy:** với chín vị khách, khách kéo làm cuộc tấn công nhanh hơn, và tác dụng này lớn gấp khoảng hai lần rưỡi tác dụng lên các acid. **Loại bỏ:** mọi cơ chế trong đó chỗ cạnh vòng mất electron trên đường lên đèo, chẳng hạn cơ chế mà ethoxide đi trước và một dấu cộng ở lại. **Để ngỏ:** có bao nhiêu giai đoạn, dấu trừ có trọn vẹn không, và thứ làm ra liên kết là hydroxide hay phân tử nước bên cạnh nó. Về các giai đoạn, ta có bằng chứng khác, đó là oxygen nặng (@sec:acy-heavy-oxygen).

## Đổi một thứ

Hãy lấy vẫn chín ester ấy và cho mỗi hằng số tốc độ một sai số 5%, lên hay xuống thì tung một đồng xu cho từng điểm. Khớp lại. Làm như thế ba lần. Độ dốc dời đi bao xa? Hãy so với ±0,11 của bước 5. Ở đây sai số nào lớn hơn, sai số của những chiếc đồng hồ, hay sai số của ý nghĩ rằng mỗi vị khách chỉ cần một con số?

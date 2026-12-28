---
title: Con đường hàm sóng
source: content/Q2-computational-chemistry/02-the-map-of-methods/03-the-wave-function-road.md
source_hash: "65078ad2"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một con đường đi lên giữ định thức lại và thêm vào đó những định thức khác. Tập Q1 đã làm điều này cho hai electron và hai hàm: thêm một định thức được lợi nửa electronvolt (@ex:mis-h2-with-two). Các phân tử thật có hàng triệu định thức nữa. Bạn lấy những định thức nào?

## Nâng một cặp lên {#sec:lev-lift}

Định thức của HF có các mức thấp nhất đều đầy và mọi mức khác đều trống. Bạn có một định thức mới khi nâng các electron từ những mức đầy lên những mức trống (@fig:lev-lifted).

::: figure fig:lev-lifted {fig=q2-02-pairs-lifted-into-empty-levels width=1}
Định thức của HF, và bốn định thức khác làm từ nó: nâng một electron, một cặp, hai cặp, ba electron. Ba electron được nâng cùng một lúc là phần khó của phương pháp đắt nhất trong chương này.
:::

Một cú nâng như thế có ý nghĩa gì với một electron? Các mức trống có nhiều nút hơn, nên chúng cho phép hai electron ngồi ở hai phía khác nhau của một nút. Trộn thêm một ít của cặp được nâng thì được một đám mây trong đó hai electron tránh nhau. Không cú nâng riêng lẻ nào làm được nhiều. Nước trong bộ 6-31G có 1 656 369 định thức, và một trong số đó, định thức của HF, chiếm phần lớn trọng số.

Nếu lấy tất cả, bạn có câu trả lời tốt nhất mà bộ hàm ấy cho được. Với 13 hàm và mười electron thì điều này làm được (@sec:mis-all-of-them). Với bất cứ thứ gì lớn hơn, bạn phải chọn.

## Một hiệu chỉnh nhỏ cho mỗi cặp {#sec:lev-mp2}

Cách thứ nhất hỏi: mỗi cặp được nâng sẽ mang lại bao nhiêu, nếu không có cặp nào khác? Tập Q1 có câu trả lời cho một cú nâng (@prop:mis-two-by-two). Gọi $K_{12}$ là mối ghép và $E_2 - E_1$ là khoảng chênh, thì

$$ E = \frac{E_1 + E_2}{2} - \sqrt{\Bigl(\frac{E_2 - E_1}{2}\Bigr)^2 + K_{12}^2} . $$

::: derivation der:lev-small-tie (Một mối ghép yếu qua một khoảng chênh rộng) {lean="none: hai số hạng đầu của một căn bậc hai, có chỗ ở là Tập F1"}
*Một cặp được nâng mang lại bao nhiêu nếu mối ghép của nó yếu?*

*Bước 1.* Viết $a = (E_2 - E_1)/2$ cho một nửa khoảng chênh. Căn bậc hai là $a\sqrt{1 + K_{12}^2/a^2}$.

*Bước 2.* Khi $x$ nhỏ, căn $\sqrt{1 + x}$ gần bằng $1 + x/2$. Vậy căn bậc hai của ta gần bằng $a + K_{12}^2/(2a)$.

*Bước 3.* Trung bình của $E_1$ và $E_2$ trừ đi $a$ là $E_1$. Phần còn lại là
$$ E \approx E_1 - \frac{K_{12}^2}{E_2 - E_1} . $$ {#eq:lev-small-tie}

*Đọc nó.* Năng lượng giảm đi một lượng bằng bình phương của mối ghép chia cho khoảng chênh.

*Giới hạn.* Mối ghép phải nhỏ so với khoảng chênh. Khi khoảng chênh tiến về không, công thức cho âm vô cùng, còn căn bậc hai chính xác thì không.
:::

::: example ex:lev-small-tie (Hydrogen với công thức ngắn)
*@eq:lev-small-tie tốt đến đâu với $\ce{H2}$ ở 1,4 bohr?*

*Các con số.* Tập Q1 đã tìm ra $E_1 = -1{,}1167$, $E_2 = 0{,}4606$ và $K_{12} = 0{,}1813$ $E_\mathrm{h}$ (@ex:mis-h2-with-two).

*Phép tính.* $0{,}1813^2 / (0{,}4606 + 1{,}1167) = 0{,}03287/1{,}5773 = 0{,}0208$ $E_\mathrm{h}$.

*So sánh.* Căn bậc hai chính xác cho 0,0206 $E_\mathrm{h}$. Công thức ngắn sai một phần trăm.

*Những gì đã bỏ ra ngoài.* Ở đây chỉ có một cú nâng, vì chỉ có một mức trống. Một bộ hàm thật có hàng trăm.
:::

Bây giờ hãy làm thế cho mọi cặp và mọi cặp mức trống, rồi cộng hết lại. Đó là phương pháp của Møller và Plesset ở bậc hai, gọi tắt là *MP2*.

::: figure fig:lev-mp2 {fig=q2-02-mp2-in-one-picture width=1}
MP2 trong một hình. Mỗi cú nâng có một mối ghép và một khoảng chênh, và mang lại bình phương của mối ghép chia cho khoảng chênh. MP2 cộng tất cả lại như thể cú nâng nào cũng chỉ có một mình. Các con số là một ví dụ, mối ghép và khoảng chênh tính bằng hartree.
:::

Có một điều khác với ví dụ. Khoảng chênh trong MP2 lấy từ các mức của HF: các mức của hai chỗ trống trừ đi các mức của hai chỗ đầy. Nhờ vậy nó rẻ: một lần chạy HF, rồi một tổng dài, không có thêm vòng nào. Tập Q3 cho thấy công thức ấy từ đâu mà ra.

## Để các cú nâng biết đến nhau {#sec:lev-coupled}

Trong MP2, mỗi cú nâng cư xử như thể nó chỉ có một mình. Nhưng một cặp đã được nâng thì không nâng thêm lần nữa được, và nâng một cặp thì làm thay đổi khoảng chênh của cặp tiếp theo. *CCSD* tính đến điều này. Nó tìm độ lớn của mọi cú nâng đơn và nâng đôi cùng một lúc, hết vòng này đến vòng khác, cho đến khi chúng khớp với nhau. Từ các cú nâng đôi, nó còn làm ra các tích: hai cặp được nâng cùng lúc, mỗi cặp với độ lớn của mình. Cái tên ấy viết tắt từ tiếng Anh, nghĩa là chùm tương tác với các cú nâng đơn và nâng đôi.

Cái còn thiếu là những cú nâng ba electron không phải là tích của các cú nâng nhỏ hơn. Cũng có thể đưa chúng vào các vòng, nhưng với phần lớn các phân tử thì làm thế quá tốn. Vì vậy người ta chỉ tính chúng một lần ở cuối, bằng một công thức giống như của MP2. Dấu ngoặc tròn trong *CCSD(T)* nói đúng điều đó: cái gì đứng trong ngoặc thì đến từ một công thức như thế chứ không đến từ các vòng [@wikipediacoupledcluster2026].

::: figure fig:lev-towards-all {fig=q2-02-towards-all-configurations width=1}
Mỗi phương pháp tìm ra bao nhiêu phần năng lượng còn thiếu của nước, trong bộ STO-3G có 7 hàm. Ở đây ta biết đáp án chính xác của bộ này, vì có thể trộn cả 441 định thức. Chúng tôi tự tính, một hình dạng của phân tử, tất cả các electron.
:::

@fig:lev-towards-all là một phép thử đã biết đáp án. HF hụt 186,1 kJ/mol so với năng lượng tốt nhất trong bộ này. MP2 tìm ra 129,0 trong số đó, khoảng hai phần ba, và để lại 57,1. CCSD để lại 0,58 kJ/mol và CCSD(T) chỉ 0,32. Với MP2, CCSD và các cú nâng ba, các con số của chúng tôi khớp mọi chữ số với kết quả in ra của Crawford Programming Projects [@crawfordh2o2026].

Nhưng hãy xem ở đây "tất cả" nghĩa là gì. Nó nghĩa là đáp án chính xác *cho 7 hàm*. Năm hàm trong số đó đã đầy, nên chỉ có hai mức trống để nâng lên. Với 13 hàm của 6-31G, HF hụt 359,4 kJ/mol, gần gấp đôi, và một bộ lớn hơn thì cho các electron tránh nhau còn tốt hơn nữa. Phần năng lượng mà một bộ nhỏ không thấy được thì không nằm trong phép thử này.

## Khi khoảng chênh khép lại {#sec:lev-gap-closes}

@eq:lev-small-tie chia cho một khoảng chênh. Điều gì xảy ra với một phân tử có khoảng chênh tiến về không? Hãy kéo hai nguyên tử của $\ce{H2}$ ra xa nhau.

::: figure fig:lev-gap {fig=q2-02-when-the-gap-closes width=1}
Năng lượng của $\ce{H2}$ theo khoảng cách giữa hai hạt nhân, theo HF, theo MP2 và với tất cả các định thức, trong bộ STO-3G. Ở đây bộ này có hai hàm, nên "tất cả" là hai định thức. Số không là hai nguyên tử hydrogen ở xa nhau. Chúng tôi tự tính.
:::

Gần thung lũng, ở 74 pm, ba đường cong đi sát bên nhau. HF nằm cao hơn đường thấp nhất 54 kJ/mol, còn MP2 cao hơn 19. Rồi chúng chia tay. HF cứ leo mãi, và ở 529 pm nó cao quá 885 kJ/mol. MP2 lúc đầu leo theo, rồi quay đầu ở đâu đó giữa 212 và 318 pm và rơi xuống. Ở 529 pm nó nằm *thấp hơn* hai nguyên tử tự do 607 kJ/mol. Trên đường từ 74 đến 529 pm, khoảng chênh trong tổng của MP2 đã co lại từ 2,5 còn 0,2 $E_\mathrm{h}$, mà MP2 thì chia cho nó. Đường cong với cả hai định thức làm đúng như phân tử làm. Nó phẳng dần ra, và kết thúc ở số không.

Đây không phải là lỗi của một chương trình. Đây là khởi đầu sai, đúng trường hợp của @law:lev-one-determinant. Với liên kết bị kéo dài, hai định thức tốt ngang nhau, mà MP2 lại coi một cái là sự thật và cái kia là một hiệu chỉnh nhỏ.

## Vàng, có nhãn dán {#sec:lev-gold}

Người ta gọi CCSD(T) là *tiêu chuẩn vàng*. Mấy chữ ấy hứa nhiều hơn những gì các tác giả cẩn thận viết trong bài báo. Bursch và các đồng tác giả viết rằng nó tốt hơn 1 kcal/mol, tức là 4,2 kJ/mol, và nói thêm là cho cái gì: cho những phân tử ngoan ngoãn, có một định thức dẫn đầu [@bursch2022]. Và sai số nhỏ của phương pháp chẳng giúp gì khi bộ hàm nhỏ.

::: figure fig:lev-gold {fig=q2-02-gold-with-a-label width=0.95}
Những gì nên ghi trên nhãn. CCSD(T) tốt khi có một định thức dẫn đầu, với một bộ hàm lớn, cho một phân tử đủ nhỏ để trả nổi tiền.
:::

Vậy chữ "vàng" không phải là tính chất của con số. Nó là tính chất của phương pháp *và* phân tử *và* bộ hàm.

::: check chk:lev-safe
1. Hãy nhìn @fig:lev-safe. Với phân tử nào trong bốn phân tử, bạn được phép xuất phát từ một định thức?
2. Một cú nâng có mối ghép 0,05 $E_\mathrm{h}$ và khoảng chênh 1,0 $E_\mathrm{h}$. Theo công thức ngắn, nó mang lại bao nhiêu kJ/mol?
3. Vì sao sau HF, MP2 không cần vòng nào nữa, còn CCSD thì cần?
:::

::: figure fig:lev-safe {fig=q2-02-check-which-is-safe width=0.95}
Dành cho câu 1 của @chk:lev-safe. Bốn phân tử, mỗi phân tử ở một hình dạng.
:::

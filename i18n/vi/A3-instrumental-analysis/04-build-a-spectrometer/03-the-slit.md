---
title: Cái khe
source: content/A3-instrumental-analysis/04-build-a-spectrometer/03-the-slit.md
source_hash: 3a90a8e3
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một vạch là ảnh của cái khe {#sec:grt-slit-makes-line}

Bạn nhìn một ngọn đèn có chất khí chỉ phát ra một vạch lục sắc nét. Trong cái hộp của bạn, nó không phải là một nét mảnh. Nó là một dải đứng có bề rộng của riêng nó. Vì sao?

Có phải ánh sáng của đèn rộng đến thế không? Không. Ánh sáng lục của một chất khí loãng rộng chưa đến một phần mười nanômét, còn dải của bạn rộng ba nanômét. Có phải tại tấm phim không? Không, tấm phim có thể cho thấy 0,4 nm hoặc tốt hơn (@ex:grt-ten-thousand). Hãy nhìn sang đầu kia của hộp. Ở đó có khe hở giữa hai miếng bìa, tức cái **khe**, rộng nửa milimét, và chỗ nào của nó cũng có ánh sáng đi vào. Mép trái của khe gửi ánh sáng lục của mình, mép phải cũng thế. Máy ảnh thấy cả cái khe, màu lục, dời sang bên.

Vậy *một vạch trong phổ là một tấm ảnh của cái khe.* Mỗi màu có trong ánh sáng tạo ra một tấm ảnh. Màu đỏ cho một khe đỏ, màu lục cho một khe lục, còn trong ánh sáng trắng thì nhiều đến mức chúng chồng lên nhau không dứt.

Điều này trả lời câu hỏi của trang đầu. Hãy làm khe hẹp còn một nửa, và tấm ảnh hẹp còn một nửa (@fig:grt-slit-line).

::: figure fig:grt-slit-line {fig=a3-04-slit-makes-the-line width=1}
Vạch lục ở 546 nm trong một cái hộp 300 mm, qua ba cái khe. Vạch là ảnh của khe, nên bề rộng của nó tính bằng nanômét thay đổi theo bề rộng khe. Chiều cao là ánh sáng trong mỗi bước 1 nm. Một mô hình với tấm phim không có lỗi nào.
:::

Tính bằng nanômét thì rộng bao nhiêu? Bạn đã có con số rồi. Ở gần màu lục, một milimét của thang đo ứng với 5,9 nm, vậy một khe 0,5 mm cho $0{,}5 \times 5{,}9 = 3{,}0$ nm.

::: definition def:grt-bandwidth (Bề rộng dải phổ) {lean="none: định nghĩa một bề rộng, không có gì để chứng minh"}
**Bề rộng dải phổ** của một máy là bề rộng, tính bằng nanômét, của dải mà máy cho thấy khi ánh sáng đi vào chỉ có đúng một bước sóng. Nó được đo ở nửa chiều cao.
:::

Đừng nhầm nó với *bề rộng dải hấp thụ của một chất*. Một chất màu có dải của riêng nó, rộng 50 hay 100 nm, và không cái khe nào làm dải ấy hẹp lại. Bề rộng dải phổ là của máy.

| Khe, mm | 0,1 | 0,2 | 0,3 | 0,5 | 1 | 2 |
| --- | --: | --: | --: | --: | --: | --: |
| Bề rộng dải phổ ở 546 nm, nm | 0,6 | 1,2 | 1,8 | 3,0 | 5,9 | 12 |

::: example ex:grt-half-a-slit (Chưa đến một nửa ánh sáng)
Khe của bạn rộng 0,5 mm. Bạn thay nó bằng một khe 0,2 mm. Bạn được gì và phải trả gì, với một ngọn đèn có vạch sắc nét và với một ngọn đèn trắng?

*Bề rộng.* Dải đi từ 3,0 xuống $0{,}2 \times 5{,}9 = 1{,}2$ nm.

*Ánh sáng của một vạch sắc nét.* Toàn bộ nó đi qua khe. Khe giờ chỉ rộng bằng hai phần năm, nên còn lại hai phần năm ánh sáng.

*Ánh sáng của đèn trắng.* Cũng hai phần năm đi qua khe. Nếu giờ bạn hỏi một chỗ trên thang đo sáng bao nhiêu, câu trả lời cũng là hai phần năm.

*Nhiễu.* Nếu nhiễu hạt quyết định, tỉ số tín hiệu trên nhiễu giảm theo căn bậc hai của ánh sáng (@sec:noi-root), còn $\sqrt{0{,}4} = 0{,}63$ so với trước.

*Có hợp lí không?* Bạn trả bằng ánh sáng và nhận được chi tiết. Với một vạch sắc nét, đó là một cuộc đổi chác có lợi. Với một chất màu có dải rộng 80 nm thì 3,0 nm đã đủ tốt rồi, và bạn chỉ làm hình tối đi.
:::

## Hai vạch hay một vạch? {#sec:grt-two-lines-or-one}

Thuỷ ngân phát ra hai vạch vàng, cách nhau 2,1 nm. **Đèn chứa thuỷ ngân khi vỡ làm thoát ra một thứ hơi kim loại độc, nên không ai mở một ngọn đèn như thế, và chương này không dùng ngọn nào.** Ta lấy hai vạch ấy từ một bảng số và từ tệp số liệu của một phòng thí nghiệm.

Cái hộp của bạn có cho thấy chúng thành hai vạch không? Với khe 0,5 mm, mỗi vạch ở vùng vàng là một tấm ảnh rộng 2,9 nm, mà chỗ giữa của chúng chỉ cách nhau 2,1 nm. Hai tấm ảnh chồng lên nhau, và bạn thấy một dải vàng rộng. Với khe 0,3 mm, mỗi tấm ảnh rộng 1,8 nm, và giữa chúng có một khoảng tối (@fig:grt-how-wide).

::: figure fig:grt-how-wide {fig=a3-04-how-wide-a-slit interactive=how-wide-a-slit width=1}
Hai vạch vàng, cách nhau 2,1 nm, trong một cái hộp 300 mm. Trên bản in, bạn thấy các khe 0,2; 0,4 và 0,8 mm. Trên bản web, bạn tự mở khe và xem khi nào hai vạch nhập thành một, và được thêm bao nhiêu ánh sáng.
:::

Quy tắc rất đơn giản. Hai vạch sắc nét tách rời nhau nếu bề rộng dải phổ nhỏ hơn khoảng cách giữa chúng. Muốn thấy chúng tách ra, bạn có thể khép bớt khe hoặc dựng một cái hộp dài hơn. Hộp dài hơn không cần khe nhỏ hơn, vì mỗi milimét ứng với ít nanômét hơn.

::: check chk:grt-which-slit
@fig:grt-check-lines vẽ cùng hai vạch ấy, qua ba cái khe: 0,15; 0,5 và 1 mm. Cái hộp dài 300 mm. Hình nào thuộc về khe nào, và ở hình nào bạn sẽ nói rằng ngọn đèn có *một* vạch?
:::

::: figure fig:grt-check-lines {fig=a3-04-check-one-line-or-two width=1}
Dùng cho @chk:grt-which-slit. Ba đường cong được vẽ cao bằng nhau. Một mô hình.
:::

## Một dải hấp thụ qua một cái khe {#sec:grt-band-through-slit}

Vạch chỉ là một loại câu hỏi. Loại hay gặp hơn trong phòng thí nghiệm là một cốc đựng thứ gì có màu. Phổ của nó không có vạch. Nó có một dải, một ngọn đồi rộng của độ hấp thụ.

Một cái khe rộng làm gì với một ngọn đồi? Ở mỗi vị trí, đầu dò cộng ánh sáng của cả một đoạn phổ. Ở đỉnh đồi, nó nhận cả ánh sáng từ hai bên sườn, nơi có nhiều ánh sáng đi qua hơn. Vì thế đỉnh đồi bị đọc quá thấp. Ở thung lũng thì ngược lại. Cái khe làm trơn ngọn đồi, như trung bình của nhiều điểm làm trơn một đường cong ở @sec:noi-smooth.

::: figure fig:grt-band {fig=a3-04-band-through-a-slit width=1}
Một dải có độ hấp thụ 1 và rộng 20 nm ở nửa chiều cao, nhìn với bề rộng dải phổ 1, 5 và 20 nm. Khe rộng làm đỉnh thấp xuống và chân rộng ra. Tính cho một cái khe có dải ánh sáng hình tam giác, với ánh sáng như nhau ở mọi bước sóng. Dải hấp thụ là một mô hình.
:::

Bảng sau cho biết ở đỉnh còn lại bao nhiêu của độ hấp thụ 1,000 (@fig:grt-band). Cột đầu là bề rộng dải của chất, ở nửa chiều cao.

| Dải của chất | 1 nm | 2 nm | 5 nm | 10 nm | 20 nm |
| --- | --: | --: | --: | --: | --: |
| 10 nm | 0,995 | 0,981 | 0,883 | 0,614 | 0,306 |
| 20 nm | 0,999 | 0,995 | 0,971 | 0,883 | 0,614 |
| 100 nm | 1,000 | 1,000 | 0,999 | 0,995 | 0,981 |

Hãy nhìn theo các đường chéo. Những con số ấy lặp lại. Một dải 20 nm với khe 5 nm cũng là cùng một câu hỏi với một dải 100 nm với khe 25 nm. Chỉ tỉ số của hai bề rộng là quan trọng. Với tỉ số một phần mười, đỉnh mất nửa phần trăm, và đó là quy tắc ngón tay cái từ A1 (@sec:bee-slit): *bề rộng dải phổ không nên quá một phần mười bề rộng dải của chất.*

Vậy bạn có thể chọn khe theo dải. Màu thực phẩm có dải rộng 50 đến 100 nm. Một phần mười là 5 đến 10 nm, và cái hộp của bạn với 3 nm là đủ tốt. Chất khí trong một ngọn lửa, với các nguyên tử của nó, có những vạch hẹp hơn thế cả nghìn lần. Ở đó không khe nào của chương này dùng được, và Chương 6 cần một ý tưởng khác.

## Cái giá tính bằng ánh sáng {#sec:grt-price}

Vậy sao không khép khe lại hết mức cho chắc ăn?

Vì bạn phải trả bằng ánh sáng, và trong một cái máy thì phải trả hai lần. Máy có một khe trước cách tử và một khe thứ hai sau cách tử (@sec:grt-monochromator). Khe hẹp còn một nửa thì chỉ một nửa ánh sáng vào máy. Rồi từ dải màu đã xoè ra, khe thứ hai cũng chỉ cắt lấy một nửa số nanômét. Vậy một phần tư ánh sáng của đèn trắng đến được đầu dò, và khe hẹp còn một phần mười thì chỉ còn một phần trăm.

::: figure fig:grt-light-or-detail {fig=a3-04-light-or-detail width=1}
Một cái khe cho gì và lấy gì. Độ hấp thụ ở đỉnh của một dải rộng 20 nm giảm khi khe mở ra. Sai số do quá ít ánh sáng cũng giảm. Ở giữa có một bề rộng dải phổ mà tại đó hai sai số lớn bằng nhau. Một máy mô hình có hai khe và nhiễu hạt.
:::

Ít ánh sáng hơn thì con số run nhiều hơn. Vậy có hai sai số, và chúng đi về hai phía ngược nhau (@fig:grt-light-or-detail). Khe hẹp cho một giá trị đúng nhưng nhảy lung tung. Khe rộng cho một giá trị yên nhưng sai. Giá trị yên mà sai nguy hiểm hơn, vì trên màn hình không có gì báo cho bạn biết.

Quy tắc làm việc rất ngắn. Hãy lấy cái khe rộng nhất mà chưa làm thay đổi đỉnh của dải. Hãy thử: đo một lần, khép khe còn một nửa, rồi đo lại. Nếu độ hấp thụ giữ nguyên, khe thứ nhất đã đủ hẹp. Nếu nó tăng lên, hãy khép khe thêm lần nữa và lặp lại.

::: check chk:grt-choose-a-slit
Một chất màu có dải rộng 60 nm. Máy cho bạn chọn các bề rộng dải phổ 0,5; 1; 2; 5 và 10 nm. Bạn lấy giá trị nào trước, và kiểm tra lựa chọn ấy thế nào?
:::

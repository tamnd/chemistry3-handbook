---
title: Khi đường thẳng bị cong
source: content/A1-quantitative-analysis/10-colour-and-concentration/05-when-the-line-bends.md
source_hash: 207974bd
translator: agent:vi-2026-12
reviewed_by: ""
---

Định luật nói rằng độ hấp thụ theo nồng độ là một đường thẳng. Bạn đo nó, và ở đầu trên các điểm của bạn rơi dần về bên phải. Không ai phạm lỗi. Có ba điều khác nhau có thể gây ra việc này, và mỗi điều cần một cách chữa khác. Đây là điều nào?

## Ánh sáng chưa hề gặp chất màu {#sec:bee-stray}

Một ít ánh sáng đến được đầu dò mà không đi đúng đường. Nó đã nảy ra từ một vách của máy, hoặc nó có màu sai, vì không cách tử nào hoàn hảo. Với thứ ánh sáng ấy, chất màu không làm gì cả.

::: definition def:bee-stray-light (Ánh sáng lạc) {lean="none: một cái tên cho một phần ánh sáng trong máy"}
**Ánh sáng lạc** là ánh sáng đến được đầu dò mà không thuộc về dải màu đã chọn, hoặc không đi qua mẫu. Tỉ phần $s$ của nó là phần của số chỉ ở mức 100 phần trăm mà nó gây ra.
:::

::: figure fig:bee-stray {fig=a1-10-stray-light-path width=1}
Phần lớn ánh sáng đi qua mẫu. Một ít đi vòng quanh nó. Khi mẫu trong, không ai nhận ra. Khi mẫu tối, đầu dò không thấy gì khác.
:::

Nếu tỉ phần $s$ luôn luôn đến nơi thì máy đọc được

$$ T_\text{đọc} = (1 - s)\, T + s , $$ {#eq:bee-stray}

và nó làm ra một độ hấp thụ từ đó, như thể chẳng có chuyện gì.

::: example ex:bee-stray (Một phần trăm ánh sáng lạc)
Một cái máy có $s = 0{,}01$. Nó đọc được gì khi độ hấp thụ thật là 1, 2 và 3?

Với $A = 1$ ánh sáng là $0{,}99 \cdot 0{,}100 + 0{,}01 = 0{,}109$, và máy nói 0,963. Với $A = 2$ thì đó là $0{,}99 \cdot 0{,}0100 + 0{,}01 = 0{,}0199$, và nó nói 1,701. Với $A = 3$ nó nói 1,959.

Hãy đi tiếp đến một lượng chất màu vô hạn. Không còn chút ánh sáng thật nào, nên $T_\text{đọc} = 0{,}01$ và $A = 2$. Cái máy *không thể* nói nhiều hơn 2.
:::

Vậy ánh sáng lạc dựng lên một cái trần, ở $-\log_{10} s$ (@fig:bee-ceiling). Đây cũng là cách bạn tìm ra nó. Hãy đặt một thứ đen hoàn toàn vào đường ánh sáng, và xem máy nói gì. Nếu nó nói 2,6 thì $s$ là $10^{-2{,}6}$, một phần tư của một phần trăm.

::: figure fig:bee-ceiling {fig=a1-10-ceiling-of-absorbance width=1}
Số chỉ của một cái máy theo độ hấp thụ thật, với ba tỉ phần ánh sáng lạc. Mỗi đường rời đường thẳng từ sớm và kết thúc ở một cái trần. Tính từ @eq:bee-stray.
:::

Mối nguy không phải là chính cái trần, vì ai cũng thấy nó. Mối nguy là đoạn trước đó. Với một phần trăm ánh sáng lạc, một số 1,0 thật được đọc thấp đi 4 phần trăm, và chẳng có gì trông sai cả.

## Một dải quá rộng {#sec:bee-broad}

Lí do thứ hai bạn đã biết từ @sec:bee-slit. Nếu ánh sáng có nhiều màu và chất màu lấy chúng không đều nhau, thì chất lỏng càng tối, những màu đi qua dễ càng có tiếng nói to hơn. Đường thẳng cong xuống, nhẹ nhàng, và nó không có cái trần nằm ngang ở độ tối mà bạn làm việc. Trên một sườn thì điều này tệ, còn ở một đỉnh thì nhỏ.

## Một chất màu là hai chất màu {#sec:bee-bends}

Lí do thứ ba ngồi trong cái chai chứ không ngồi trong máy. Nhiều chất màu là acid hoặc base, và hai dạng của chúng có hai màu. Mỗi dạng có bao nhiêu thì tuỳ thuộc vào nồng độ, như với mọi acid yếu (@eq:pro-short của Tập P2 đến từ đó). Vậy "chất màu" ấy không phải là một chất, và pha loãng nó thì không chỉ làm nó loãng đi.

::: figure fig:bee-two-forms {fig=a1-10-dye-in-two-forms width=1}
Một chất màu do chúng tôi đặt ra, là một acid yếu. Bên trái: phổ của hai dạng. Bên phải: tỉ phần của dạng HA khi bạn pha loãng. Trong dung dịch đậm, phần lớn chất màu là HA, trong dung dịch loãng thì phần lớn đã cho proton đi. Ở chỗ cắt của hai phổ, tổng không nhận ra điều gì.
:::

::: example ex:bee-thin-a-dye (Pha loãng mười lần)
Một chất màu HA có $K_\mathrm{a} = 1{,}0 \times 10^{-5}$. (Chất màu do chúng tôi đặt ra.) Chúng ta đo ở một màu mà chỉ HA lấy. Điều gì xảy ra khi một dung dịch có $1{,}0 \times 10^{-4}$ mol/L chất màu được pha loãng mười lần bằng nước tinh khiết?

*Trước.* Từ $x^2/(c - x) = K_\mathrm{a}$ với $c = 1{,}0 \times 10^{-4}$ chúng ta được $x = 2{,}70 \times 10^{-5}$. Vậy 73 phần trăm là HA, $7{,}30 \times 10^{-5}$ mol/L.

*Sau.* Với $c = 1{,}0 \times 10^{-5}$ chúng ta được $x = 6{,}18 \times 10^{-6}$. Bây giờ 38 phần trăm là HA, $3{,}82 \times 10^{-6}$ mol/L.

Độ hấp thụ giảm theo thừa số $73{,}0/3{,}82 = 19$ chứ không phải 10. Người nào đo mẫu đã pha loãng rồi nhân với mười thì báo cáo một nửa chất màu.
:::

Ở đây chính định luật không bị phá vỡ. Với từng *dạng* thì nó vẫn đúng như trước. Cái hỏng là câu "nồng độ của chất màu" của chúng ta, vì ánh sáng không biết gì về cái nhãn trên chai. Và có hai cách chữa. Bạn có thể giữ độ acid bằng một dung dịch đệm, để tỉ phần của HA như nhau ở mọi lần pha loãng. Hoặc bạn có thể đo ở một màu mà cả hai dạng lấy cùng một lượng ánh sáng. Ở đó đường cong của hai phổ cắt nhau, và nó được gọi là *điểm đẳng quang*. Ở chỗ này tổng của hai dạng không đổi khi dạng này biến thành dạng kia.

@sec:bee-five-strengths có một cặp thật, hai ion của chromium(VI), và ở đó bạn tìm thấy hoá học trong chữ số thứ ba của một cái bảng cũ.

Còn hai điều nữa có thể làm cong một đường thẳng khi dung dịch đậm, trên khoảng 0,01 mol/L. Khi ấy các phân tử ở gần nhau đến mức chúng làm đổi màu của nhau. Và dung dịch bẻ ánh sáng khác với dung môi. Harvey gọi đây là giới hạn cơ bản của định luật [@harveyac21spec]. Trong các dung dịch loãng bạn có thể quên nó.

## Đây là điều nào trong ba điều? {#sec:bee-which-bend}

@fig:bee-three-bends đặt ba đường cạnh nhau. Trong nửa đầu chúng trông rất giống nhau. Bạn có thể kẻ một đường cong qua các điểm rồi đi tiếp, và nhiều người làm thế. Khi ấy bạn có một đường cong đúng cho hôm nay, với cái khe này và thứ nước này. Tốt hơn là hãy hỏi.

::: figure fig:bee-three-bends {fig=a1-10-three-bends width=1}
Ba đường bị cong. Bên trái: 1 phần trăm ánh sáng lạc, với một cái trần. Ở giữa: một dải 20 nm trên sườn của xanh methylene. Bên phải: chất màu của @ex:bee-thin-a-dye, có đường cong *lên*. Đường mảnh là định luật. Được tính ra.
:::

Bạn cần một thí nghiệm đối xử với ba điều ấy khác nhau, và bạn đã có nó rồi. Đó là hai cốc trà. Hãy tăng gấp đôi *nồng độ*, và đo. Rồi lấy lại dung dịch đầu tiên, và tăng gấp đôi *quãng đường* đi qua nó, bằng một cuvette 2 cm.

Trong cả hai trường hợp, $c \cdot l$ tăng gấp đôi. Ánh sáng lạc và dải rộng sống ở trong máy. Chúng chỉ biết có bao nhiêu ánh sáng ra khỏi cuvette, nên cả hai lần chúng gây *cùng một* sai số, và hai số chỉ bằng nhau. Hoá học thì sống ở trong dung dịch. Một cuvette dài hơn không pha loãng gì, nên tỉ phần của các dạng vẫn như cũ, và hai số chỉ *khác nhau*. Nếu chúng khác nhau, hãy xem lại chất màu của bạn. Nếu chúng bằng nhau, hãy xem lại cái máy của bạn.

Một lần vặn núm nữa tách được hai lỗi của máy. Hãy làm khe hẹp lại, hoặc đi từ sườn lên đỉnh. Nếu đường trở nên thẳng hơn thì đó là do dải. Nếu nó không nhúc nhích, hãy tìm ánh sáng lạc, bằng một thứ gì đó màu đen.

::: figure fig:bee-which-test {fig=a1-10-which-bend-test width=1}
Hai câu hỏi cho một đường bị cong. Câu thứ nhất hỏi xem độ sâu và nồng độ có gây ra cùng một điều không. Câu thứ hai hỏi cái khe.
:::

| Điều bạn thấy | Độ sâu gấp đôi so với nồng độ gấp đôi | Một khe hẹp hơn | Cách chữa |
| --- | --- | --- | --- |
| ánh sáng lạc: một cái trần nằm ngang | cùng một số chỉ | không giúp gì | một cái máy tối hơn, một mẫu nhạt hơn |
| một dải rộng: một chỗ cong nhẹ | cùng một số chỉ | có giúp | một khe hẹp, đỉnh của dải |
| hai dạng: cong lên hoặc cong xuống | một số chỉ khác | không giúp gì | một dung dịch đệm, hoặc chỗ cắt nhau |

Còn nếu bạn không có thì giờ cho tất cả những việc này? Khi ấy hãy pha loãng mẫu, để bạn ở trong đoạn thẳng. Đó là cách chữa được dùng nhiều nhất trên thế giới. Nhưng bây giờ bạn biết với điều nào trong ba điều thì nó là một cái bẫy: với chất màu có hai dạng, pha loãng là nguyên nhân chứ không phải là cách chữa.

::: check chk:bee-which-bend
@fig:bee-check-bend có ba đường bị cong từ ba phòng thí nghiệm. Mỗi phòng thí nghiệm đã làm thêm một thí nghiệm nữa.

1. Ở phòng thí nghiệm 1, số chỉ dừng lại ở 1,30 dù họ rót gì vào. Tỉ phần của ánh sáng lạc là bao nhiêu?
2. Ở phòng thí nghiệm 2, một cuvette 2 cm với dung dịch 10 mg/L cho 0,71, và một cuvette 1 cm với 20 mg/L cho 0,71. Nguyên nhân nào bị loại?
3. Ở phòng thí nghiệm 3, cái thứ nhất cho 0,71 và cái thứ hai 0,83. Bạn sẽ thêm gì vào các dung dịch?
:::

::: figure fig:bee-check-bend {fig=a1-10-check-which-bend width=1}
Dùng cho phần kiểm tra. Các chấm là số chỉ, và đường mảnh là định luật. Các con số do chúng tôi đặt ra.
:::

---
title: Đo bên cạnh một người bạn
source: content/E4-geochemistry/02-goldschmidts-rules/01-measured-against-a-friend.md
source_hash: 6b43bd8f
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong bảng của Chương 1, vàng trong lớp vỏ ít hơn trong chondrite 37 lần, tính theo khối lượng. Có phải cứ 37 nguyên tử vàng thì 36 nguyên tử đã biến mất? Chưa chắc. Phép tính này có chỗ không ổn, và một cốc nước cho bạn thấy chỗ ấy.

## Phần giảm đi mà chẳng có gì bị mất {#sec:gds-a-share-can-fall}

Khuấy 10 g muối và 10 g đường vào một cái cốc, rồi thêm nước cho đủ 200 g. Muối chiếm 5 phần trăm. Bây giờ rót thêm 200 g nước nữa. Muối còn chiếm 2,5 phần trăm. *Có phải một nửa số muối đã rời khỏi cốc không?* Không. Những thứ khác đã nhiều lên.

Ở đâu phần trăm cũng có điểm yếu ấy. Khi thêm một thứ vào, phần của mọi thứ khác giảm xuống. Khi một thứ bỏ đi, phần của mọi thứ khác tăng lên. Nếu chỉ biết phần của muối, bạn không thể phân biệt hai trường hợp.

Nhưng bạn đã cho hai thứ vào cốc. Trước khi thêm nước, cứ mỗi gam đường có 1 g muối, và sau khi thêm nước vẫn vậy. Nước không đụng gì tới *tỉ số* này. Vậy hãy chọn đường làm người bạn, và luôn hỏi: *cứ một gam đường* thì có bao nhiêu muối? @fig:gds-friend cho thấy cả hai cách tính.

::: figure fig:gds-friend {fig=e4-02-why-a-friend width=1}
Hai cốc có cùng lượng muối và cùng lượng đường. Cốc bên phải chứa nhiều gấp đôi. Phần của muối đã giảm một nửa, còn tỉ số giữa muối và đường không đổi.
:::

Một người bạn tốt có một tính chất: *nó ở lại*. Nếu có ai lén lấy bớt đường, tỉ số của bạn sẽ nói dối bạn.

## Một người bạn trong đá {#sec:gds-a-friend}

Lớp vỏ và chondrite là hai cái cốc như thế. Trong một chondrite CI, nước chiếm đến một phần năm khối lượng, và còn có nhiều carbon cùng lưu huỳnh. Trái Đất đã mất phần lớn những thứ này. Vì vậy mọi nguyên tố còn ở lại bây giờ chiếm phần lớn hơn, dù chẳng ai mang thêm chúng tới.

Ta chọn ai làm bạn? Nó không được chạy vào kim loại. Nó không được bay đi, kể cả từ một hòn đá nóng. Nó phải dễ đo. Nhôm có đủ cả. Oxide của nó thuộc loại khó phá vỡ nhất, như bạn sẽ thấy ở @sec:gds-ladder, và chỉ nóng chảy ở nhiệt độ cao. Titanium cũng làm được việc ấy, và bạn sẽ thử nó trong @exr:gds-another-friend.

::: definition def:gds-enrichment-factor (Hệ số làm giàu) {lean="none: một định nghĩa bằng lời, không có gì để chứng minh"}
**Hệ số làm giàu** $\mathcal{F}_i$ của nguyên tố $i$ trong một loại đá cho biết ứng với mỗi phần nhôm, đá ấy có bao nhiêu nguyên tố đó, so với chondrite CI:

$$ \mathcal{F}_i = \frac{(w_i/w_\mathrm{Al})_\text{đá}}{(w_i/w_\mathrm{Al})_\text{chondrite}} . $$ {#eq:gds-factor}

Nó không có đơn vị. Hệ số bằng 1 nghĩa là đá giữ nguyên tố ấy tốt ngang với nhôm. Dưới 1 là đá đã mất bớt, và trên 1 là đá đã gom thêm.
:::

Bạn cũng có thể đọc nó thành hai bước. Trước hết, chia phần của nguyên tố trong đá cho phần của nó trong chondrite. Sau đó chia cho con số tương ứng của nhôm. Với lớp vỏ, con số ấy là $8{,}23/0{,}847 = 9{,}72$. Lớp vỏ có nhôm nhiều gấp gần mười lần chondrite, nên một nguyên tố khác cũng phải nhiều gấp mười lần thì ta mới nói rằng nó đã *được giữ lại*.

::: example ex:gds-nickel-lost (Bao nhiêu nickel đã mất?)
*Lớp vỏ có 75 ppm nickel, còn chondrite có 1,118 phần trăm. Bao nhiêu phần nickel còn lại?*

Đưa cả hai về ppm: 1,118 phần trăm là 11 180 ppm. Khi đó

$$ \mathcal{F}_\mathrm{Ni} = \frac{75/\qty{11180}{}}{\qty{8.23}{}/\qty{0.847}{}} = \frac{\qty{0.00671}{}}{\qty{9.72}{}} = \qty{0.00069}{} . $$

*Con số 0,00069 nghĩa là gì?* Hãy lật ngược nó: $1/0{,}00069 = 1450$. Lấy một mẩu chondrite có 1450 hạt nickel, và lấy mẩu vỏ Trái Đất có cùng lượng nhôm. Mẩu này có một hạt. 1449 hạt kia ở nơi khác.

*Kiểm tra.* Không có người bạn, ta được $11\,180/75 = 149$. Sự mất mát trông nhỏ hơn mười lần, vì lớp vỏ rất giàu mọi thứ ở lại với đá. Cả hai con số đều đúng. Chúng trả lời hai câu hỏi khác nhau, và chỉ câu hỏi có người bạn mới hỏi đá đã mất gì.
:::

Bây giờ trở lại bàn bếp.

::: example ex:gds-ring-and-pan (Chiếc nhẫn và cái chảo)
*Cứ một phần vàng thì có bao nhiêu nhôm, trong lớp vỏ và trong chondrite?*

Trong lớp vỏ có 82 300 ppm nhôm và 0,004 ppm vàng:

$$ \frac{\qty{82300}{}}{\qty{0.004}{}} = \qty{2.1e7}{} . $$

Trong chondrite là $8470/0{,}150 = 5{,}6 \times 10^4$. Vậy trên đường từ chondrite đến lớp vỏ, mỗi phần nhôm đã mất gần hết số vàng đi kèm. Hai tỉ số chênh nhau 364 lần, và đó chính là $1/\mathcal{F}_\mathrm{Au}$, với $\mathcal{F}_\mathrm{Au} = 0{,}0027$.

*Kiểm tra.* Một chiếc nhẫn có 4 g vàng cần toàn bộ số vàng của 1000 tấn vỏ Trái Đất trung bình. Một cái chảo có 1 kg nhôm cần 12 kg. Không thợ mỏ nào tìm vàng trong đá trung bình. Ở đâu đó Trái Đất hẳn đã gom vàng lại, và đó là câu chuyện của Chương 12.
:::

## Giữ được và mất đi {#sec:gds-kept-and-lost}

Chúng tôi đã làm phép tính ấy cho 24 nguyên tố. @fig:gds-against-aluminium đặt chúng trên một thang luỹ thừa của mười, vì không thang nào khác chứa nổi chúng.

::: figure fig:gds-against-aluminium {fig=e4-02-against-aluminium width=1 interactive=against-aluminium}
Hệ số làm giàu của lớp vỏ so với nhôm, tính từ bảng của Chương 1. Mỗi vạch của lưới gấp mười lần vạch bên dưới. Trên web, bạn đi từng bước: đầu tiên là tỉ số trần, rồi lấy nhôm làm bạn, rồi titanium, rồi magnesium.
:::

Hãy nhìn đầu dưới, vì câu trả lời cho phần dự đoán nằm ở đó. Sắt có 0,031, vàng 0,0027, nickel 0,00069 và lưu huỳnh 0,00052. *Lớp vỏ mất nhiều lưu huỳnh nhất, sau đó là nickel, rồi vàng, và mất sắt ít nhất.* Phần lớn mọi người đoán là vàng, vì vàng hiếm. Nhưng câu hỏi là về sự *mất mát*, còn vàng thì đã hiếm ngay từ đầu.

Đây là hình quan trọng nhất của chương, nên hãy dừng lại với nó một lát.

- *Trên 2:* barium, strontium, rubidium, kali. Lớp vỏ đã gom chúng lại. Uranium còn cao hơn nữa, với 34. Lớp vỏ gom bằng cách nào là chủ đề của Chương 4 và Chương 5.
- *Từ 2 đến 0,1:* tungsten, titanium, nhôm, chì, natri, calcium, silicon, oxygen. Chúng đã ở lại, nhiều hoặc ít. Oxygen đứng sát mép dưới. Phần của nó ở hai bên gần như nhau, nhưng phần của nhôm đã tăng gấp mười.
- *Từ 0,1 đến 0,01:* manganese, đồng, bạc, sắt, magnesium, kẽm.
- *Dưới 0,01:* cobalt, chromium, vàng, nickel, lưu huỳnh.

Hệ số nói *rằng* có thứ đang thiếu, và nó không nói thứ ấy *đã đi đâu*. Ngay bây giờ có hai cái tên trong danh sách đáng làm bạn băn khoăn. Vì sao có magnesium ở đó, một kim loại giữ oxygen rất chặt? Và vì sao có chromium? Hãy nhớ lấy chúng cho bài thực hành (@lab:gds-who-went-where).

## Hiếm là chuyện của một nơi {#sec:gds-rare-is-a-place}

*Nickel có phải là một nguyên tố hiếm không?* Trong lớp vỏ có 75 ppm, chưa đến một gam trong mười kilôgam. Trong chondrite có hơn một phần trăm. Trong lõi có hơn năm phần trăm. @fig:gds-rare-here cho thấy ba đống nickel ấy.

::: figure fig:gds-rare-here {fig=e4-02-rare-here-common-there width=1}
Lượng nickel trong 1 kg của ba vật liệu: chondrite, lõi và vỏ Trái Đất. Ba đống được vẽ với diện tích đúng tỉ lệ. Giá trị của lõi được tính bằng phép cân bằng của Chương 1.
:::

Vậy chữ "hiếm" không nói gì về nickel. Nó nói về nơi ta đang đứng. Điều này nghe có vẻ nhỏ nhặt, nhưng nó là lí do để có chương này. Nếu một nguyên tố hiếm do bản chất của nó thì chẳng có gì phải giải thích.

::: check chk:gds-two-rocks
@fig:gds-check-two-rocks cho kết quả phân tích của hai hòn đá. Một hòn đã mất nickel, còn hòn kia chỉ bị trộn thêm một thứ khác.

1. Tính tỉ số giữa nickel và nhôm của đá tươi, của A và của B.
2. Hòn nào đã mất nickel? Chuyện gì đã xảy ra với hòn kia?
3. Một người bạn chỉ nhìn vào nickel và nói: "Cả hai đã mất như nhau." Bạn trả lời thế nào?

::: figure fig:gds-check-two-rocks {fig=e4-02-check-two-rocks-one-factor width=1}
Ba hòn đá tự nghĩ ra, dùng cho câu tự kiểm tra.
:::
:::

Bây giờ bạn phân biệt được mất thật với một phần chỉ bị pha loãng, và nói được hệ số 0,001 nghĩa là gì. *Nhưng những nguyên tố đã mất đang ở đâu?*

---
title: Ngôi sao trên trần nhà
source: content/P9-photochemistry/04-forbidden-afterglow/06-the-star-on-the-ceiling.md
source_hash: 90f5b4c1
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại phòng ngủ. Mọi thứ đều chống lại ngôi sao. Phòng ấm, không khí đầy oxygen, và không phân tử nào trong nó bị đông cứng trong thuỷ tinh. Theo hai mục vừa rồi, nó phải tối ngay. Vậy mà nó sáng nửa giờ.

Vậy ở đây phải có một thứ khác đang chờ, và chờ theo một cách khác.

## Một electron rời nhà {#sec:aft-leaves-home}

Thứ bột màu lục trong một ngôi sao như vậy là *bột huỳnh quang* (@def:led-phosphor). Đó là một tinh thể mà trong đó vài nguyên tử của một nguyên tố thứ hai đã chiếm chỗ của nguyên tố thứ nhất. Trong các thứ bột ngày nay, tinh thể thường là strontium aluminate, và các vị khách là europium và dysprosium [@eeckhout2010]. Những vị khách cho ánh sáng, ở đây là europium, gọi là các *tâm*.

Trong một tinh thể, một electron bị kích thích có một thứ tự do mà trong phân tử nó không có. Nếu lên đủ cao, nó đến vùng dẫn (@def:mse-conduction-band), và ở đó nó không còn thuộc về một nguyên tử nào nữa. Nó có thể đi lang thang khắp cả hạt tinh thể. Phần lớn electron sớm rơi trở lại một tâm và cho ánh sáng của mình, trong vòng một phần nhỏ của một giây. Đó là sự phát sáng khi đèn còn bật.

Nhưng không tinh thể nào hoàn hảo. Chỗ này thiếu một nguyên tử, chỗ kia có một nguyên tử lạ, và ở vài khuyết tật như thế (@def:vac-point-defect), một electron có năng lượng thấp hơn trong vùng dẫn. Nó rơi vào, và nó không có năng lượng để ra. Một chỗ như vậy là một *cái bẫy*.

::: figure fig:aft-trap {fig=p9-04-electron-in-a-trap width=1}
Một electron trong tinh thể của ngôi sao. 1: ánh sáng nâng nó từ một tâm lên vùng dẫn. 2: nó lang thang và rơi vào một cái bẫy. 3: nó chờ. 4: một cú đẩy của nhiệt nâng nó trở lại vùng dẫn. 5: nó tìm được một tâm và cho ánh sáng ở đó. Một mô hình. Electron đi từ bẫy đến tâm bằng cách nào thì vẫn còn đang bàn cãi.
:::

::: definition def:aft-light-from-traps (Ánh sáng từ các bẫy) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự phát quang kéo dài** (*persistent luminescence*), hay ánh sáng từ các bẫy, là ánh sáng mà một chất rắn còn cho tiếp sau khi đèn tắt, vì các electron hay lỗ trống đã bị bắt trong các bẫy được nhiệt thả ra rồi đến một tâm cho ánh sáng.
:::

Hãy so với cái ống đông cứng. Ở đó một electron ngồi trong phân tử của chính nó, phía trên chỗ trống, và đường xuống bị cấm. Ở đây electron không hề ở phía trên chỗ của nó. Nó ở một nơi khác trong tinh thể, và *không ánh sáng nào có thể đến trước khi nó tìm được đường về*. Spin của nó không dính dáng gì đến việc chờ. Khi nó đã đến được một tâm thì ánh sáng đến nhanh.

Cái gì thả nó ra? Nhiệt, và nhiệt chỉ đến bằng những cú đẩy ngẫu nhiên. Bạn biết tình huống này. Có một năng lượng phải trả, và một đám đông mà trong đó ít ai có nó: đó là một tốc độ với một hàng rào, và @law:war-arrhenius mô tả nó. Nếu electron thử $s$ lần trong một giây và cái bẫy có độ sâu $E_\mathrm{trap}$, thì trung bình nó chờ

$$ t \approx \frac{1}{s}\, e^{E_\mathrm{trap}/k_\mathrm{B}T} . $$ {#eq:aft-trap}

::: example ex:aft-trap (Phòng lạnh, phòng ấm, bàn tay ấm)
*Câu hỏi.* Chúng ta chọn một cái bẫy có độ sâu 0,85 eV và $s = 1{,}0 \times 10^{12}\ \mathrm{s^{-1}}$, tức là gần bằng số lần các nguyên tử trong một tinh thể rung. Một electron chờ bao lâu ở 5 °C, ở 25 °C và ở 37 °C?

*Đoán trước đã.* Từ nhiệt độ đầu đến nhiệt độ cuối, nhiệt độ tuyệt đối chỉ tăng một phần mười. Thời gian ngắn đi một phần mười, một nửa, hay nhiều hơn?

*Tính.* Với $k_\mathrm{B} = 8{,}6173 \times 10^{-5}$ eV/K, ta có $k_\mathrm{B}T = 0{,}02397$ eV ở 278,15 K. Vậy
$$ t = 10^{-12}\ \mathrm{s} \times e^{\qty{0.85}{}/\qty{0.02397}{}} = 10^{-12}\ \mathrm{s} \times e^{\qty{35.46}{}} \approx 2500\ \mathrm{s} . $$
Ở 298,15 K, cùng dòng tính ấy cho 230 s, và ở 310,15 K nó cho 65 s.

*Nhìn lại.* Từ căn phòng lạnh đến bàn tay ấm, thời gian giảm gần 40 lần. Độ sâu của bẫy đứng trong một số mũ, và ở đó một thay đổi nhỏ của $T$ là một thay đổi lớn. Các con số thuộc về một cái bẫy tự nghĩ ra. Một thứ bột thật có bẫy ở nhiều độ sâu, từ 0,3 đến hơn 1 eV trong các phép đo trên strontium aluminate [@eeckhout2010].
:::

::: figure fig:aft-cold-warm {fig=p9-04-cold-room-warm-room width=1}
Một electron chờ bao lâu trong một cái bẫy, tính từ @eq:aft-trap với $s = 10^{12}\ \mathrm{s^{-1}}$. Ba độ sâu, vẽ theo nhiệt độ. Ba chấm là các kết quả của @ex:aft-trap. Một mô hình.
:::

Nhiều độ sâu như thế giải thích một ngôi sao sáng ra sao. Các bẫy nông cạn trước, nên lúc đầu ngôi sao sáng và tàn nhanh. Rồi đến các bẫy sâu hơn, mỗi cái theo nhịp riêng, và ánh sáng yếu dần, yếu dần mà không dứt ở một lúc nào nhất định. Một thứ bột tốt sau nhiều giờ vẫn còn thấy được [@eeckhout2010]. Bẫy quá nông thì mất electron ngay khi đèn còn bật. Bẫy quá sâu giữ chúng hàng năm trời, và ở nhiệt độ phòng thì không cho gì cả. Các nhà địa chất dùng những bẫy sâu như vậy. Một hạt trong một cái bình gốm cổ đã bắt electron kể từ lần cuối cái bình nóng lên, và khi người ta đun nóng nó trong phòng thí nghiệm, ánh sáng cho biết đã bắt được bao nhiêu.

## Hai phép thử {#sec:aft-two-tests}

Bây giờ bạn trả lời được câu hỏi của chương. Bạn thấy một ánh sáng muộn và muốn biết đó là thứ nào trong hai thứ. Hãy hỏi nó hai câu.

*Hơi ấm.* Bẫy thả ra khi trời ấm lên. Vì vậy một ngôi sao được sưởi ấm thì *sáng hơn*, rồi tối sớm hơn. Số electron trong các bẫy có bấy nhiêu thôi, và nhiệt tiêu chúng nhanh hơn. Một ngôi sao lạnh thì ngược lại. Nó mờ và kéo dài. Một triplet không có gì cất giữ theo kiểu ấy. Ánh sáng của nó có một hằng số tốc độ mà nhiệt không động đến, và nhiệt chỉ có thể giúp các đối thủ. Vì vậy một phân tử được sưởi ấm thì *mờ đi*, và ánh sáng của nó cũng hết sớm hơn.

*Không khí.* Oxygen chỉ lấy được năng lượng của một phân tử mà nó chạm tới được. Trong một chất lỏng, nó làm tắt triplet. Các bẫy nằm bên trong một hạt tinh thể, và không có oxygen nào vào được. Ngôi sao cả đời sáng trong không khí.

::: figure fig:aft-tests {fig=p9-04-two-tests width=1}
Hai câu hỏi cho một ánh sáng muộn. Mỗi phép thử có một câu trả lời từ một triplet và một câu trả lời khác từ một cái bẫy.
:::

Chỉ một trong hai phép thử tự nó là chắc chắn. Hãy nghĩ đến NPB trong thứ nhựa cứng của nó. Nó là một triplet, vậy mà không khí ít làm hại nó khi nhựa giữ oxygen ở ngoài. Vậy phép thử với không khí có thể bị lừa, và phép thử với hơi ấm mới quyết định. Còn với hơi ấm, hãy nhìn độ sáng chứ đừng chỉ nhìn thời gian: cả hai thứ ánh sáng đều ngắn đi, và chỉ một thứ sáng hơn.

Có một thứ ánh sáng có thể đánh lừa bạn ở đây: sự phát sáng muộn của @fig:aft-slow-error, C. Nó cũng cần một cú đẩy của nhiệt, nên hơi ấm có thể làm nó mạnh hơn. Nó tự lộ ra bằng màu, vì nó có màu của sự phát sáng.

::: misconception mis:aft-star (Ngôi sao sáng trong bóng tối lân quang như một phân tử)
*Vì sao người ta nghĩ vậy.* Cả hai đều sáng sau khi đèn tắt, và cả hai có cùng một tên trong cửa hàng, trên báo và trong nhiều cuốn sách.

*Sai ở đâu* (@sec:aft-two-tests). Trong phân tử, electron ở nhà, và spin của nó cấm bước cuối cùng. Trong ngôi sao, electron đi vắng, ở trong một cái bẫy, và nó chờ nhiệt. Chuyện thứ nhất là câu hỏi về spin, chuyện thứ hai là câu hỏi về độ sâu.

*Một phép thử.* Một ngôi sao ấm lúc đầu sáng hơn một ngôi sao lạnh đã nhận cùng lượng ánh sáng. Nếu ánh sáng đến từ các triplet thì không thể như thế.
:::

::: remark
*Ba từ nghe giống nhau.* *Phosphor* (bột huỳnh quang) là một chất rắn biến ánh sáng này thành ánh sáng khác, và nó không hề cần ánh lưu quang. Thứ bột màu vàng trong một chiếc đèn trắng không được có ánh lưu quang. *Phosphorescence* (sự lân quang) là ánh sáng có sự lật spin, còn trong các sách cũ và ngoài cửa hàng thì đó là mọi thứ ánh sáng còn ở lại. *Phosphorus* (photpho, cũng gọi là lân) là một nguyên tố, nó phát sáng trong không khí ở chỗ tối vì hơi của nó phản ứng với oxygen (@sec:pho-what-glows). Cả ba đến từ tiếng Hy Lạp có nghĩa là "người mang ánh sáng", và không thứ nào trong đó chứa một trong hai thứ kia.
:::

Electron đi từ bẫy đến tâm bằng cách nào? Nó có phải đi qua vùng dẫn không, hay nó bước sang được khi hai chỗ ở gần nhau? Trong strontium aluminate, khuyết tật nào là cái bẫy, một nguyên tử oxygen bị thiếu hay dysprosium? Năm 2010 có ít nhất bốn mô hình, và các phép đo không quyết định được giữa chúng [@eeckhout2010]. Chín năm sau, chuyện này vẫn còn được bàn [@du2019]. Món đồ chơi trên trần nhà đi trước lí thuyết.

## Tự kiểm tra

::: check chk:aft-which-light
@fig:aft-check-light kể bốn câu chuyện ngắn. Với mỗi chuyện, hãy nói ánh sáng muộn đến từ các triplet, từ các bẫy, hay không từ cả hai.

1. Những chuyện nào trong bốn chuyện là bẫy?
2. Chuyện nào là triplet?
3. Một chuyện không phải cả hai. Đó là gì?
:::

::: figure fig:aft-check-light {fig=p9-04-check-which-light width=1}
Cho @chk:aft-which-light. Bốn câu chuyện về ánh sáng trong bóng tối.
:::

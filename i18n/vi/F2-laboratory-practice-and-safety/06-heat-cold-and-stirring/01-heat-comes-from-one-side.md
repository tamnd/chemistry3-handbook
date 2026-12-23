---
title: Nhiệt đến từ một phía
source: content/F2-laboratory-practice-and-safety/06-heat-cold-and-stirring/01-heat-comes-from-one-side.md
source_hash: f6aa2210
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái bếp điện có núm vặn ghi các con số, và núm chỉ 100. Trên bếp là một bình nước. Nhiệt độ trong bình là bao nhiêu?

Bạn không thể biết. Con số ấy là của mặt bếp, hoặc của một cảm biến nằm đâu đó bên dưới. Từ cảm biến đến giữa chất lỏng, nhiệt phải đi qua mặt bếp, một khe không khí mỏng, lớp thuỷ tinh và một lớp nước hầu như không động đậy. Nhiệt chỉ chảy khi mỗi lớp ấy có một phía nóng hơn phía kia. Vậy chiếc bình đặt trên bếp không có một nhiệt độ. Nó có nhiều nhiệt độ, và chỗ cao nhất là chỗ bạn không nhìn đến: bên ngoài, dưới đáy. @fig:bat-one-flask-five-temperatures vẽ năm nhiệt độ trong số đó.

::: figure fig:bat-one-flask-five-temperatures {fig=f2-06-one-flask-five-temperatures width=1}
Năm chỗ của một chiếc bình trên bếp để trần, khi bếp đưa vào 300 W. Hai con số của thuỷ tinh lấy từ ví dụ ở dưới, tính với đáy phẳng 50 cm². Mặt bếp phải nóng hơn mặt ngoài của thuỷ tinh, nhưng hơn bao nhiêu thì không đo thì không ai nói được.
:::

## Một trăm độ trong hai milimét {#sec:bat-through-the-glass}

Các bậc ấy cao đến đâu? Hãy bắt đầu từ chính phần nhiệt.

::: example ex:bat-warm-the-water (Bao nhiêu nhiệt, và mất bao lâu?)
Một bình có 250 mL nước ở 20 °C. Cần bao nhiêu nhiệt để nước lên 80 °C, và mất bao lâu nếu 300 W đi vào nước?

Nước có khối lượng 250 g và ấm thêm 60 K:
$$ q = \qty{250}{g} \times \qty{4.18}{J/(g K)} \times \qty{60}{K} = \qty{62700}{J} = \qty{62.7}{kJ}. $$
Một oát là một jun trong một giây, nên thời gian là
$$ t = \frac{\qty{62700}{J}}{\qty{300}{J/s}} = \qty{209}{s}, $$
tức ba phút rưỡi.

Với bình thật thì lâu hơn. Thuỷ tinh cũng phải nóng lên, và căn phòng lúc nào cũng lấy phần của nó. Phép tính này cho thời gian ngắn nhất có thể có.
:::

Ba phút rưỡi nghe thật vô hại. Bây giờ hãy hỏi thuỷ tinh phải làm gì cho việc ấy. Nhiệt đi qua đáy bình, mà thuỷ tinh phòng thí nghiệm thì dẫn nhiệt kém.

::: example ex:bat-through-the-glass (Bậc nhiệt độ trong thuỷ tinh)
Đáy phẳng của bình có diện tích 50 cm² và dày 2,0 mm. Cả 300 W đi qua đó. Mặt ngoài của thuỷ tinh nóng hơn mặt trong bao nhiêu?

Với một tấm phẳng, phần nhiệt đi qua trong mỗi giây tăng theo diện tích $A$ và độ chênh $\Delta T$, và giảm theo bề dày $d$:
$$ P = \frac{\lambda A\,\Delta T}{d}. $$
Con số $\lambda$ là độ dẫn nhiệt của vật liệu, và với thuỷ tinh phòng thí nghiệm thì bằng 1,2 W/(m K) [@schott2026]. Vậy
$$ \Delta T = \frac{P\,d}{\lambda A} = \frac{\qty{300}{W} \times \qty{0.0020}{m}}{\qty{1.2}{W/(m K)} \times \qty{0.0050}{m^2}} = \qty{100}{K}. $$
Khi nước ở 80 °C thì mặt ngoài của đáy bình đã trên 180 °C.

Với một phần ba công suất, độ chênh còn một phần ba, tức 33 K, và thời gian đun dài gấp ba. Vội thì phải trả bằng độ.
:::

Hãy nhìn lại dòng cuối của ví dụ. Độ chênh nhiệt độ là cái giá của tốc độ. Nếu muốn bình ấm lên mà không có chỗ nào quá nóng, bạn có thể dùng nhiều thời gian hơn, hoặc dùng nhiều diện tích hơn. Mặt bếp phẳng chỉ chạm vào đáy bình. Nếu nhiệt có thể đến từ mọi phía thì sao?

## Một cái bể {#sec:bat-a-bath}

::: definition def:bat-heating-bath (Bể gia nhiệt) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Bể gia nhiệt** là chất lỏng ấm, hoặc cát ấm, bao quanh phần bình có chất lỏng ở trong. Bếp làm nóng bể, và bể làm nóng bình.
:::

Trông như đi vòng, và đúng là đi vòng. Nhưng hãy nghĩ xem bây giờ thành bình có thể làm gì. Thành bình nhận nhiệt từ bể, nên không điểm nào của nó nóng hơn bể được. Nếu bể ở 90 °C thì trong bình không có chỗ nào 180 °C, bạn có chờ bao lâu cũng vậy. Diện tích cũng lớn hơn, vì một bình cầu ngồi trong bể thì nhận nhiệt qua gần một nửa bề mặt của nó, hoặc hơn.

Cái giá là phải kiên nhẫn. Bể phải nóng trước đã rồi mới làm nóng được thứ khác, và khi bạn muốn nó nguội thì nó vẫn cứ nóng. Trong bình lúc nào cũng mát hơn trong bể một chút [@nichols2026baths]. Mát hơn bao nhiêu thì nhiệt kế thứ hai sẽ cho biết, cái nhiệt kế nằm trong chất lỏng. Trong @fig:bat-bath-or-bare, cùng một phần nhiệt đi vào từ mặt bếp và từ bể.

::: figure fig:bat-bath-or-bare {fig=f2-06-bath-or-bare width=1 interactive=bath-or-bare}
Từ nguồn nhiệt, qua 2,0 mm thuỷ tinh, vào một chất lỏng 60 °C đang khuấy, với 100 W. Mặt bếp chạm 50 cm² thuỷ tinh, còn bể chạm 150 cm². Lớp chất lỏng sát thành truyền nhiệt tốt đến đâu là con số chúng tôi chọn cho hình này, 1000 W cho mỗi mét vuông và mỗi kelvin; không ai đo nó.
:::

Bể nào? Điều đó tuỳ bình phải nóng đến đâu.

| Bể | Lên đến khoảng | Tốt ở chỗ nào | Hỏng ra sao |
| --- | --- | --- | --- |
| nước | 100 °C | rẻ, trong, không cháy | nước bay hơi, và bể cạn khô |
| dầu silicone | 230 đến 250 °C | trong, dùng được nhiều tuần | có nước lẫn vào thì dầu bắn tung khi nóng; nóng quá thì bốc khói và có thể cháy |
| dầu khoáng | thấp hơn dầu silicone theo một nguồn [@berkeley2013], cao hơn theo nguồn khác [@nichols2026baths] | rẻ | dễ cháy hơn |
| cát | 250 °C và còn cao hơn nhiều | không cháy | chậm; dưới nóng mà trên mặt thì mát |
| khối kim loại | đọc trên khối | khô, sạch, không có gì để đổ | chỉ vừa những bình mà nó được làm ra để dùng cùng |

Giới hạn của các chất lỏng và của cát lấy từ hai trang giảng dạy [@iowabath2026; @nichols2026baths], và hai trang ấy không khớp nhau ở mọi dòng. Với dầu khoáng, một trang lên đến 300 °C, chỉ kém nhiệt độ sôi của dầu 10 độ. Nhà hoá học không lấy một con số như thế từ một cái bảng trong sách, kể cả sách này. Loại dầu nào cũng có phiếu an toàn hoá chất, và trong phần 9 của phiếu có điểm chớp cháy. Bể phải luôn ở thấp hơn điểm ấy nhiều.

Bạn thấy đấy, câu hỏi đầu tiên luôn là nóng đến đâu, còn câu thứ hai là bể sẽ hỏng ra sao. Nước là bể tốt nhất, chừng nào nó còn đủ nóng. @fig:bat-four-baths đặt hai câu hỏi ấy cạnh nhau.

::: figure fig:bat-four-baths {fig=f2-06-four-baths width=1}
Bốn loại bể, mỗi loại lên được đến đâu, và cần để ý điều gì.
:::

## Cảm biến ở sai chỗ {#sec:bat-sensor}

Nhiều bếp điện có một đầu dò ở cuối sợi dây. Đầu dò nằm trong bể, và bếp so sánh: bể có thấp hơn nhiệt độ mong muốn không? Vậy thì đun. Có cao hơn không? Vậy thì chờ. Cách ấy chạy tốt, chừng nào đầu dò còn ở trong bể. Không có sợi dây thì bếp chỉ còn cảm biến của chính nó, và @fig:bat-hot-plate-in-section cho thấy cảm biến ấy nằm ở đâu.

::: figure fig:bat-hot-plate-in-section {fig=f2-06-hot-plate-in-section width=1}
Dưới mặt một cái bếp điện có máy khuấy. Cảm biến nằm sát mặt bếp, nên con số trên núm nói về mặt bếp chứ không nói về bể. Hình này chỉ vẽ ý chính. Bên trong bếp thật thì mỗi hãng làm một khác.
:::

Nếu đầu dò không ở trong bể thì bếp làm gì? Hình thứ ba của @fig:bat-sensor-in-or-out là trường hợp ấy.

::: figure fig:bat-sensor-in-or-out {fig=f2-06-sensor-in-or-out width=1}
Ba chỗ đặt đầu dò. Ở (a), bếp giữ nhiệt độ của bể; ở (b), bếp giữ nhiệt độ của chất lỏng. Ở (c), đầu dò đo không khí, và bếp cứ đun, đun mãi.
:::

Tại một trường y ở New York, có người muốn một bể dầu 100 °C. Đầu dò bị để lại trên miệng đĩa chứ không nằm trong dầu. Thế là nó đo không khí, mà không khí thì không ở 100 °C và sẽ không bao giờ lên đến đó. Bếp làm đúng điều người ta bảo, và cứ đun tiếp. Mặt bếp ấy lên được đến 550 °C. Dầu này tự bốc cháy ở 275 °C. Sau 10 đến 15 phút, dầu cháy [@weill2018].

Bản tường trình không nói có ai bị thương. Có người úp một cái hộp nhôm lên đĩa dầu, và không có không khí thì lửa tắt. Trước đó bình chữa cháy đã làm mọi chuyện tệ hơn, vì luồng phun của nó thổi dầu đang cháy văng khắp tủ hút.

Hãy đọc lại câu chuyện và tìm chỗ sai. Không bộ phận nào hỏng cả. Bếp chạy tốt, đầu dò cũng chạy tốt. Nhưng đầu dò nằm trên miệng đĩa chứ không ở trong dầu, và suốt mười phút hay lâu hơn không ai nhận ra. Trường đã viết lại những gì lẽ ra giúp được [@weill2018]. Bếp phải tự tắt khi đầu dò không ở trong bể. Dầu phải có điểm chớp cháy cao hơn nhiệt độ làm việc ít nhất 50 °C. Và ai làm việc này lần đầu thì làm cùng một người đã biết bộ dụng cụ.

Còn một bản tường trình thứ hai, từ Berkeley năm 2013. Một cái bếp kiểu cũ, mượn về, có núm vặn được quá chữ "tắt" sang mức cao nhất, và núm đứng ở đó khi nhà nghiên cứu tưởng là bếp đã tắt. Nửa giờ sau, dầu cháy. Một người rót chất lỏng cực lạnh lên dầu nóng thì bị bỏng ở tay và mặt, vì chất lỏng ấy sôi ngay lập tức và hất dầu ra khỏi đĩa [@berkeley2013]. Nước rơi vào dầu nóng cũng làm y như vậy. Để phòng cháy dầu, phòng thí nghiệm có một cái nắp, một bình chữa cháy đúng loại, một nút báo động và một lối ra, và người ta tìm ra cả bốn thứ ấy *trước khi* bật bếp.

## Không có lửa, vậy mà vẫn cháy {#sec:bat-no-flame}

"Ở đây tôi không có lửa, chỉ có bếp điện. Vậy thì không gì bắt lửa được." Nghe thì đúng, mà lại sai.

Trong @sec:lbl-where-it-starts, hơi cần hai thứ để cháy: có đủ hơi trong không khí, và có một ngọn lửa. Ngọn lửa chỉ là cách thường gặp để làm cho một phần nhỏ của hỗn hợp đủ nóng. Một mặt nóng cũng làm được điều đó. Hơi nào cũng có một nhiệt độ mà ở đó nó tự bắt cháy trong không khí, không cần ngọn lửa nào ở gần. Người ta gọi đó là *nhiệt độ tự bốc cháy*, và nó nằm trong phần 9 của phiếu an toàn hoá chất, ngay cạnh điểm chớp cháy.

| Chất lỏng | Điểm chớp cháy | Tự bốc cháy ở |
| --- | --- | --- |
| diethyl ether | −45 °C | 160 đến 180 °C |
| hexane | −22 °C | 225 °C |
| ethanol | 12 °C | 363 đến 400 °C |
| ethyl acetate | −4 °C | 427 °C |
| acetone | −18 °C | 465 °C |

Các giá trị lấy từ [@pubchem2026, compounds 3283, 8058, 702, 8857 and 180]. Hai cột không liên quan gì đến nhau: acetone có điểm chớp cháy thấp hơn ethanol nhiều, vậy mà hơi của nó cần một mặt nóng hơn. Bây giờ đến cái bếp. Mặt bếp lên được đến khoảng 350 °C [@nichols2026plates], còn cái ở New York thì đến 550 °C. Với ether và hexane, mặt bếp là một ngọn lửa mà bạn không nhìn thấy. @fig:bat-flash-point-and-plate đặt các con số ấy lên cùng một trục.

::: figure fig:bat-flash-point-and-plate {fig=f2-06-flash-point-and-plate width=1}
Vòng tròn rỗng là điểm chớp cháy, dấu đặc là nhiệt độ mà hơi tự bốc cháy. Chỗ có thanh ngang là chỗ các nguồn cho một khoảng. Hai dấu màu đỏ nằm dưới mức 350 °C của bếp điện. Bể nước vẽ ở 60 °C.
:::

Đó là lí do thứ hai để dùng bể. Nước nóng 60 °C không thể làm chất nào trong năm chất ấy bắt cháy.

## Dừng lại ra sao {#sec:bat-how-it-stops}

Giả sử chất lỏng bỗng sôi quá mạnh. Bạn tắt bếp. Rồi chuyện gì xảy ra?

Trong vài phút thì chẳng có gì mấy. Bếp còn nóng, dầu còn nóng, và dầu nóng cứ tiếp tục đun chiếc bình. Nó cũng tiếp tục nguy hiểm cho người. "Tắt" không phải là "nguội". Điều có tác dụng ngay là đưa cái bể ra khỏi bình. Vì vậy nhà hoá học nghĩ sẵn đến giây phút ấy khi lắp bộ dụng cụ: chiếc bình treo trong một cái kẹp và tự nó đứng được, còn bếp cùng với bể thì đặt trên một cái bàn nâng nhỏ. Hạ bàn xuống, và bình treo trong không khí. Từ giây đó nó nguội đi. @fig:bat-lift-to-stop vẽ cả hai vị trí.

::: figure fig:bat-lift-to-stop {fig=f2-06-lift-to-stop width=1}
Giá đỡ mang chiếc bình, còn bàn nâng mang bếp và bể. Khi bàn hạ xuống, bình vẫn ở nguyên chỗ cũ.
:::

Cho nên thứ đầu tiên trong bộ dụng cụ không phải là nhiệt mà là cái kẹp. Nó giữ chiếc bình ở cổ. Kẹp gắn ở phía trên chân đế của giá chứ không chìa ra ngoài, nếu không thì giá có thể đổ (@fig:bat-clamp-over-the-foot).

::: figure fig:bat-clamp-over-the-foot {fig=f2-06-clamp-over-the-foot width=1}
Trọng lượng của bình kéo thẳng xuống. Ở (a), mũi tên rơi vào chân đế. Ở (b), mũi tên đi ra ngoài chân đế, và giá đổ.
:::

Cái kẹp trong @fig:bat-clamp-anatomy có hai khớp, và mỗi khớp có con ốc riêng. *Khối kẹp* là khối giữ cánh tay kẹp vào thanh đứng. Ở đầu kia của cánh tay, hai hàm kẹp giữ cổ bình. Hàm kẹp có một lớp mềm, vì thép cọ vào thuỷ tinh thì để lại vết xước, và thuỷ tinh vỡ từ chính vết xước. Nhà hoá học kiểm tra cả hai con ốc, vì chỉ cần một trong hai bị lỏng là bình rơi. Ở nhiều cái kẹp, khối kẹp là một món rời, và có con ốc thứ ba giữ cánh tay trong đó. Khi ấy phải kiểm tra cả ba.

::: figure fig:bat-clamp-anatomy {fig=f2-06-clamp-anatomy width=1}
Một kiểu kẹp, nhìn từ trên xuống. Con ốc bên trái giữ khối kẹp trên thanh đứng, con ốc bên phải siết hai hàm.
:::

Người ta chỉ đổ chất lỏng đến nửa bình là cùng, vì chất lỏng đang sôi cần chỗ. Mặt bể ngang với mặt chất lỏng trong bình. Nếu bể cao hơn, nó đun nóng một mảng thành khô, và thứ gì khô lại ở đó có thể cháy như món súp (@fig:bat-bath-below-the-level).

::: figure fig:bat-bath-below-the-level {fig=f2-06-bath-below-the-level width=1}
Ở (b), bể đun nóng phần thuỷ tinh không có chất lỏng phía sau. Các giọt khô lại trên đó, và lớp cặn khô nóng lên bằng bể.
:::

::: check chk:heat-comes-from-one-side
1. Một cái bếp chỉ 150 °C. Một bình cầu đứng trên đó, không có bể, và chất lỏng trong bình ở 60 °C. Chỗ nào có 150 °C, và chỗ nào trong chất lỏng nóng hơn 60 °C?
2. Bạn chọn bể nào cho một chiếc bình phải ở 60 °C trong hai giờ? Sau một giờ thì bạn nhìn vào cái gì?
3. Một đầu dò rơi ra khỏi bể và chạm vào mặt bàn. Bể sẽ nguội quá hay nóng quá? Vì sao?
4. Một bình hexane phải sôi ở 69 °C. Vì sao nhà hoá học không đặt nó thẳng lên một cái bếp chỉ 250 °C?
:::

Cái bể bảo đảm rằng thành bình không quá nóng. Nhưng nó không giúp được phần ở giữa bình, nơi chỉ nhận được những gì chính chất lỏng mang đến.

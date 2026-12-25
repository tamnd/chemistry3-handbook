---
title: Vẫn hình ấy, ở nơi khác
source: content/T1-chemical-engineering-principles/07-two-phases-in-one-tank/05-the-same-picture-elsewhere.md
source_hash: f085981b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai lớp, hai thành phần, một phép cân bằng. Đã thấy hình này một lần rồi thì bạn gặp lại nó ở cả những nơi không ai nói đến propane.

## Nước muối nóng vào bồn áp suất thấp hơn {#sec:fls-brine}

Ở những bờ biển khô hạn, người ta uống nước biển. Một cách làm nước ngọt đã có từ lâu là đun nóng nước biển rồi cho nó chảy vào một cái bồn có áp suất thấp hơn áp suất hơi của nước. Ở đó nó sôi mà không cần lửa ở dưới. Hơi nước không có muối. Nó thành nước lỏng trên những ống lạnh, và đó là nước uống.

::: example ex:fls-brine (Chín mươi độ gặp ba mươi mốt kilôpascal)
*Câu hỏi.* Nước biển 90 °C, mỗi kilôgam có 35 g muối, chảy vào một cái bồn có áp suất 31,2 kPa. Bao nhiêu nước biển thành hơi nước?

*Bảng nói gì.* Ở 31,2 kPa nước sôi ở 70 °C (Chương 6). Vậy nước muối không thể ở lại 90 °C. Nó sôi, và vì sôi mà nó nguội đi, cho đến khi còn 70 °C.

*Bao nhiêu?* Nhiệt để sinh ra hơi lấy từ chính nước ấy. Bảng hơi nước cho nước lỏng 377,0 kJ/kg ở 90 °C và 293,0 ở 70 °C, còn một kilôgam hơi nước 70 °C cần nhiều hơn chất lỏng 2333 kJ [@iapws2012]. Vậy từ một kilôgam nước muối ta được
$$ \frac{\qty{377.0}{} - \qty{293.0}{}}{2333} = \qty{0.036}{} . $$
Đó là 3,6 phần trăm. Chương 8 sẽ tính lại khoản này thật kĩ.

*Muối.* Tất cả muối ở lại trong chất lỏng. Từ 1000 kg có 35,0 kg muối, còn lại 964 kg. Như thế là 36,3 g/kg.

*Nhìn lại.* Chúng tôi đã dùng số của nước tinh khiết. Muối trong nước làm nhiệt độ sôi dịch đi một chút, ở đây chừng nửa độ, và làm nhiệt dung thấp hơn vài phần trăm. Với bản thiết kế đầu tiên thì thế là đủ tốt, còn với nhà máy thật thì chưa.
:::

Chỉ có 3,6 phần trăm. Vậy có đáng làm không? Nước muối vẫn còn nóng 70 °C. Thế thì cho nó chảy sang bồn tiếp theo, 12,4 kPa. Nó lại sôi và nguội xuống 50 °C. Sau bồn thứ ba, 4,25 kPa, nó còn 30 °C (@fig:fls-brine-flashes). Từ 1000 kg, bây giờ bạn có 102 kg nước ngọt. Nhà máy thật đặt hai mươi bồn hoặc nhiều hơn thành một dãy, bồn sau có áp suất thấp hơn bồn trước một chút.

::: figure fig:fls-brine-flashes {fig=t1-07-brine-flashes width=1}
Ba bồn có áp suất giảm dần, cho 1000 kg nước biển. Phép tính của chúng tôi, với các con số của nước tinh khiết. Hơi nước đi ra ở trên, còn nước muối thì nguội hơn và mặn hơn sau mỗi bồn.
:::

Ở đây $K$ của muối là bao nhiêu? Trong hơi nước không có chút muối nào. Vậy $K = 0$, và phương trình tách vẫn có nghiệm. (Định lí đòi các tỉ số lớn hơn 0. Với $K = 0$ thì chỉ riêng $\beta = 1$ là không được phép, và như vậy là phải, vì muối không thể đi ra dưới dạng hơi.) Một trong hai chất hoàn toàn không góp mặt trong hơi, nên hai chất tách khỏi nhau sạch đến mức không thể sạch hơn.

## Nước biển đóng băng {#sec:fls-sea-ice}

Bây giờ hãy đi hướng ngược lại, vào chỗ lạnh. Khi biển đóng băng, các tinh thể nước đá lớn lên, và trong tinh thể nước đá không có chỗ cho muối. Vậy muối ở lại trong phần nước còn lại. Phần nước này, tức *nước muối đặc*, nằm trong những túi và khe nhỏ giữa các tinh thể. Phần lớn nó chìm ra khỏi băng, xuống nước biển bên dưới, vì nó nặng [@notz2009; @nsidcseaice2026].

::: figure fig:fls-sea-ice {fig=t1-07-sea-ice width=1}
Băng non trên biển. Giữa các tinh thể là những túi nước muối, và những khe để nước muối chảy xuống. Các túi được vẽ to hơn thật rất nhiều.
:::

Ở đây là chất rắn và chất lỏng, thay cho chất lỏng và hơi. Hình vẽ vẫn thế: hai lớp, hai thành phần, và một thấu kính mà ở đây chỉ còn là một đường. Ở mỗi nhiệt độ chỉ có một loại nước muối cân bằng với nước đá. Ở −6 °C, mỗi kilôgam của nó có 100 g muối, còn ở −2 °C có 39 [@notz2009].

::: example ex:fls-sea-ice (Bao nhiêu nước biển đã đóng băng?)
*Câu hỏi.* Một kilôgam nước biển có 35 g muối được làm lạnh đến −6 °C, và không có gì chảy đi. Bao nhiêu trong đó là nước đá? Và nếu một tảng băng vớt lên có 5 g/kg, còn nước muối đã chảy ra có 100, thì sao?

*Không có gì chảy đi.* Tất cả muối nằm trong nước muối đặc, vậy nước muối đặc nặng $35/100 = 0{,}35$ kg. Còn lại 65 phần trăm là nước đá.

*Tảng băng.* Bây giờ hai lớp là "tảng băng" và "nước muối đã chảy ra". Gọi $f$ là phần của tảng băng. Phép cân bằng của muối là
$$ 35 = 5f + 100\,(1 - f), \qquad f = \frac{100 - 35}{100 - 5} = \qty{0.68}{} . $$

*Nhìn lại.* Đây lại là @eq:fls-arms: một cánh tay chia cho cả chiều dài. Tảng băng là 68 phần trăm chứ không phải 65, vì nó mang theo một ít nước muối trong các túi. Lượng muối trong tảng băng, 5 g/kg, là số tròn của chúng tôi. Băng thật mà người ta đo thì có nhiều muối hơn khi còn non và ít hơn khi đã già.
:::

Dòng nước muối nặng và lạnh chìm xuống từ băng góp phần đẩy nước sâu của các đại dương. Một bình tách to bằng cả Bắc Cực thì phải gây ra chuyện lớn.

## Một nửa, rồi một nửa, rồi lại một nửa {#sec:fls-three-tanks}

Một bồn biến 50 phần trăm propane thành 67. Không tệ, nhưng chưa tinh khiết. Nếu bạn lấy hơi này, làm nguội một chút cho đến khi một nửa thành chất lỏng, rồi lại lấy hơi thì sao?

::: example ex:fls-three-tanks (Ba bồn nối nhau)
*Câu hỏi.* 100 mol nửa propane nửa butane ở 4,2 bar. Trong mỗi bồn, một nửa những gì đi vào sẽ ra dưới dạng hơi và sang bồn tiếp theo, lạnh hơn. Sau ba bồn, propane tinh khiết đến đâu, và còn lại bao nhiêu?

*Bồn thứ nhất* phải ở 20,3 °C để được như thế. Hơi có 67 phần trăm propane. *Bồn thứ hai* cần 11,6 °C, và hơi có 82 phần trăm. *Bồn thứ ba* cần 4,1 °C, và hơi có 92.

*Còn bao nhiêu?* 100 mol thành 50, rồi 25, rồi 12,5. Trong 12,5 mol này có 11,5 mol propane. Lúc đầu có 50.

*Nhìn lại.* Cách này làm được, nhưng lãng phí kinh khủng. Ba phần tư propane nằm lại trong chất lỏng của ba cái bồn, lẫn với butane.
:::

::: figure fig:fls-three-tanks {fig=t1-07-three-tanks width=1}
Ba cái bồn, bồn sau lạnh hơn bồn trước, ở cùng một áp suất. Các mũi tên gạch đứt là một ý tưởng: đưa mỗi chất lỏng trở lại bồn đứng trước nó.
:::

Bạn sẽ làm gì với ba phần chất lỏng ấy? Chắc bạn không vứt chúng đi. Chất lỏng của bồn thứ ba có 72 phần trăm propane, nhiều hơn cả *nguyên liệu* của bồn thứ hai. Vậy hãy đưa nó trở lại đó. Nếu bồn nào cũng nhận chất lỏng của bồn đứng sau, sẽ đỡ lãng phí đi nhiều, và bạn dùng bao nhiêu bồn cũng được. Hãy xếp chúng chồng lên nhau, thì hơi bay lên trong khi chất lỏng chảy xuống. Đó là một *cái tháp*. Tập T2 bắt đầu từ ý này.

::: note {for=history}
**Lần rửa không khí đầu tiên.** Không khí là hỗn hợp của oxygen và nitơ, và nó tách ra giống propane và butane, chỉ khác là lạnh hơn nhiều. Khoảng năm 1900, Carl von Linde đã hoá lỏng được không khí. Rồi ông cho nó sôi và đưa hơi đi lên, ngược với chất lỏng chảy xuống. Quá trình này được cấp bằng sáng chế năm 1902, và năm 1903 một nhà máy lớn bắt đầu chạy ở Höllriegelskreuth, gần Munich [@wikipedialinde2026].
:::

::: figure fig:fls-history-first-wash-of-air {fig=t1-07-history-first-wash-of-air width=1}
Ý tưởng của năm 1902, do chúng tôi vẽ thành sơ đồ chứ không lấy từ bản vẽ của nhà máy. Không khí lỏng sôi ở đáy, hơi đi lên, và chất lỏng chảy xuống ngược chiều với nó. Oxygen gom lại ở đáy, vì nó là chất khó rời đi hơn.
:::

::: check chk:fls-elsewhere
1. Trong hai lớp, lớp nào nhận muối khi nước biển sôi, và khi nó đóng băng?
2. Nước muối 70 °C đi vào một cái bồn có 31,2 kPa. Bao nhiêu trong đó thành hơi nước?
3. Nước biển có 35 g/kg đã thành 80 phần trăm nước đá không muối. Mỗi kilôgam nước muối còn lại có bao nhiêu muối?
4. Trong @ex:fls-three-tanks, chất lỏng thứ ba trở lại bồn thứ hai. Bồn thứ hai nhận nhiều propane hơn hay ít hơn trước?
:::

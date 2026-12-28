---
title: Lời giải
source: content/A3-instrumental-analysis/10-mass-spectrometers/solutions.md
source_hash: 84953d36
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các câu hỏi trong các mục

::: answer chk:msp-empty
1. Với cái ống thì chỉ có R, ở $10^{-3}$ Pa: quãng đường tự do trung bình là 5,8 m. Với buồng va chạm thì Q đủ tốt. Ở 0,1 Pa, quãng đường tự do trung bình là 5,8 cm, còn buồng dài 1 cm. P, ở 10 Pa, có quá nhiều khí cho cả hai chỗ.
2. 58 cm, tức là một phần mười. Trong một cái ống dài 1 m, bây giờ phần lớn các ion gặp phải một thứ gì đó.
3. Bơm lấy khí đi và tạo ra chỗ trống. Các ion chuyển động là nhờ điện áp. Một cái bơm mà hút được ion thì cũng hút khí y như thế, và chẳng có gì được phân loại.
:::

::: answer chk:msp-which-passes
1. Ion có 195,1. Nó nằm ngay phía trong, bên dưới cái đỉnh. Ion nhẹ có 177,4 nằm bên phải cạnh phải của tam giác và dao động văng ra hai bên. Ion nặng có 214,6 nằm phía trên cạnh trái và trôi dần ra ngoài, lên trên hoặc xuống dưới.
2. Mọi điểm rời xa gốc toạ độ thêm một phần mười, mỗi điểm đi dọc theo đường thẳng. Ion nặng đến đúng chỗ bên dưới cái đỉnh, và bây giờ nó đi lọt.
3. Không có ion nào. Đường thẳng dốc hơn và chạy phía trên cái đỉnh. Trên đường ấy không ion nào ổn định, dù khối lượng là bao nhiêu.
:::

::: answer chk:msp-flight
1. R ở 7,110 µs là caffeine. S ở 7,128 µs là ion láng giềng, đến muộn hơn 18 ns và nhỏ hơn nhiều.
2. Có. Với hai proton thì $m/z$ là 98,05, và thời gian là $7{,}110 \times \sqrt{98{,}05/195{,}09} = 5{,}04$ µs. Nhưng một ion khác mang một điện tích và có 98,05 cũng đến đúng lúc ấy. Hãy tìm ion láng giềng có một nguyên tử ¹³C: nó phải cách nửa đơn vị chứ không phải cả một đơn vị.
3. Nó tăng gấp đôi, thành 36,5 ns. Mỗi thời gian tăng gấp đôi, nên hiệu của chúng cũng vậy.
:::

::: answer chk:msp-tells
1. Không biết cả hai. Các thanh chỉ thấy từng đơn vị nguyên, và có nhiều công thức cho một ion ở 195.
2. Một công thức, và có cơ sở vững. Sai số là 2 phần triệu, và ít có công thức nào gồm C, H, N và O nằm gần đến thế. Trong đó không có cái tên.
3. Gần như một cái tên. Công thức và thời gian khớp với chất tinh khiết. Có thêm một mảnh ở 138 thì càng tốt.
4. Không biết cả hai. Một ngọn đồi quá rộng có thể chứa hai ion, và khi ấy chỗ giữa của nó không thuộc về ion nào.
:::

::: answer chk:msp-pair
1. Đúng. Câu ấy nói điều đã thấy, và không nói gì hơn.
2. Câu này đi quá xa. Thiết bị đã theo dõi hai cặp. Nó không thấy đường ăn, muối và mọi thứ còn lại.
3. Câu này đi quá xa. Trong mẫu có ít hơn lượng nhỏ nhất mà phương pháp thấy được, và con số ấy phải có mặt trong câu.
4. Sai. Chẳng có gì được cân. Người ta đã đếm các ion, và lượng chất đến từ phép so sánh với một dung dịch chuẩn.
:::

## Những bước đầu

::: answer exr:msp-two-sugars-run
*(a)* 119 400 m/s và 89 000 m/s. *(b)* 12,56 µs và 16,85 µs. *(c)* 1,34.
:::

::: solution exr:msp-two-sugars-run
*(a)* $v = \sqrt{2eU/m}$. Với glucose, khối lượng là $203{,}053 \times 1{,}6605 \times 10^{-27} = 3{,}372 \times 10^{-25}$ kg, và $2eU = 4{,}807 \times 10^{-15}$ J. Vậy $v = \qty{119400}{m/s}$. Với đường ăn, $m = 6{,}063 \times 10^{-25}$ kg, và $v = \qty{89040}{m/s}$.

*(b)* $1{,}500/119\,400 = 12{,}56$ µs, và $1{,}500/89\,040 = 16{,}85$ µs.

*(c)* $16{,}85/12{,}56 = 1{,}34$, và $\sqrt{1{,}798} = 1{,}34$. Thời gian tỉ lệ với căn bậc hai của khối lượng.
:::

::: answer exr:msp-empty-enough
*(a)* 2,9 cm và 2,9 m. *(b)* Khoảng 0,004 Pa. *(c)* Khoảng 0,0004 Pa.
:::

::: solution exr:msp-empty-enough
*(a)* Quãng đường tự do trung bình tỉ lệ với $1/p$. $58\ \text{nm} \times 10^5/0{,}2 = 2{,}9$ cm, và ở một phần trăm của áp suất này, quãng ấy là 2,9 m.

*(b)* $10^5 \times 58 \times 10^{-9}/1{,}5 = 3{,}9 \times 10^{-3}$ Pa.

*(c)* Phần ion không va chạm là $\mathrm{e}^{-L/\ell}$ (@sec:msp-how-empty). Nó bằng 0,9 khi $L/\ell = 0{,}105$. Vậy quãng đường tự do trung bình phải là 14 m, và áp suất là $4{,}1 \times 10^{-4}$ Pa. "Dài bằng cái ống" thì không đủ: ở áp suất của câu (b), chỉ 37 trong 100 ion đến nơi mà không va chạm.
:::

::: answer exr:msp-two-charges
*(a)* 98,0475. *(b)* 98,549, bước là 0,50. *(c)* Ion mang hai proton nhanh gấp 1,41 lần.
:::

::: solution exr:msp-two-charges
*(a)* $(194{,}0804 + 2 \times 1{,}0073)/2 = 98{,}0475$.

*(b)* Một nguyên tử ¹³C thêm 1,0034, và khi có hai điện tích thì bước trên trục chỉ bằng một nửa: 0,5017. Bước này cho biết số điện tích.

*(c)* Từ cùng một điện áp, hai điện tích nhận năng lượng gấp đôi, còn khối lượng thì gần như không đổi. Vậy tốc độ lớn gấp $\sqrt 2$ lần.

*(d)* Trên màn hình có một vạch ở 98,05 và một vạch nhỏ ở sau nó nửa đơn vị. Trong ống, ion mang hai điện tích chạy trước ion mang một điện tích. Trên giấy, bạn viết $\ce{C8H12N4O2^2+}$. Một câu trả lời tốt có điện tích trong cả ba hình, và không vẽ ion mang hai điện tích to gấp đôi.
:::

::: answer exr:msp-which-room
*(a)* Cái kim và cái lỗ đầu tiên. *(b)* Một chỗ rò, hoặc cái bơm cuối cùng. *(c)* Thang đo của bộ phân tích. *(d)* Những bộ phận mà mẫu trước đã chạm vào.
:::

::: solution exr:msp-which-room
*(a)* Muối đọng lại thành một lớp cặn ở nơi các giọt khô đi, tức là ở cái kim và ở cái lỗ đầu tiên. Ít ion qua cửa hơn, và điều này đúng với mọi chất.

*(b)* Hoặc khí vào nhiều hơn, qua một chỗ rò hay qua một cái lỗ đã rộng ra, hoặc cái bơm cuối cùng lấy đi ít hơn. Cả hai trường hợp, các ion gặp nhiều khí hơn trên đường đi.

*(c)* Dung dịch chuẩn cũng sai đúng một bước như thế. Vậy lỗi không ở mẫu. Các điện áp đã trôi so với thang đo, và phải lập lại thang đo bằng những ion đã biết.

*(d)* Caffeine ấy có thật, nhưng nó đến từ cà phê. Nó bám trong kim, trong các ống dẫn hoặc trong cột. Một mẫu trắng chạy sau một mẫu đậm cho thấy điều đó.
:::

## Hai ý

::: answer exr:msp-one-hill-two-formulas
*(a)* 0,13, và $R \approx 1000$. *(b)* $\ce{C7H15O2+}$. *(c)* Khoảng 9 phần trăm. *(d)* Ít nhất khoảng 3600. *(e)* Không.
:::

::: solution exr:msp-one-hill-two-formulas
*(a)* Ngọn đồi cao bằng một nửa ở khoảng 131,04 và ở 131,17. Bề rộng là 0,13, và $R = 131{,}1/0{,}13 \approx 1000$.

*(b)* Giữa 131,1035 và 131,1095 chỉ có $\ce{C7H15O2+}$, với 131,1067. Hai công thức kia cách đó 0,036, bằng mười hai lần sai số.

*(c)* Nếu ion nhẹ nhất chiếm một phần $x$ thì nó kéo chỗ giữa xuống $0{,}0364\,x$. Đầu dưới của khoảng sai số là 131,1035, thấp hơn khối lượng chính xác 0,0032. Vậy $x$ có thể lên đến 0,09. Ngọn đồi không thể nói rằng $\ce{C6H11O3+}$ vắng mặt. Nó chỉ có thể nói "ít hơn 9 phần trăm".

*(d)* $131{,}1/0{,}0364 = 3600$. Ở giá trị này, chỗ lõm mới bắt đầu hiện ra. Muốn có một thung lũng rõ ràng, bạn cần gấp hai hoặc ba lần như thế.

*(e)* Không. Chất có mùi chuối và chất có mùi kẹo lê đều có công thức này, và còn những chất khác nữa.
:::

::: answer exr:msp-a-scale-from-two
*(a)* $k = 1{,}4176$ cho mỗi µs, và $t_0 = 0{,}059$ µs. *(b)* $203{,}05 \pm 0{,}04$. *(c)* Glucose mang natri, hoặc một loại đường khác có cùng công thức. *(d)* Chỉ khi thật thận trọng.
:::

::: solution exr:msp-a-scale-from-two
*(a)* Hai căn bậc hai là 10,4915 và 13,9674. Vậy $k = 3{,}4759/2{,}452 = 1{,}4176$, và $t_0 = 7{,}460 - 10{,}4915/1{,}4176 = 0{,}059$ µs.

*(b)* $\sqrt{m/z} = 1{,}4176 \times (10{,}111 - 0{,}059) = 14{,}2495$, và bình phương của nó là 203,05. Muộn thêm một nanô giây thì được 203,09, sớm hơn một nanô giây thì được 203,01.

*(c)* $\ce{C6H12O6Na+}$ có 203,053. Vị trí này khớp. Nó không cho biết đường ấy là glucose hay fructose.

*(d)* Thang đo được lập giữa 110 và 195. Ở 203, bạn chỉ bước ra ngoài một bước nhỏ. Ở 900, những sai số nhỏ của hai thời gian đã biết lớn lên, và chưa ai kiểm tra đường thẳng ở đó. Hãy lấy một ion đã biết ở gần 900.

::: figure fig:msp-answer-flight-page {fig=a3-10-answer-flight-page width=1}
Lời giải của @exr:msp-a-scale-from-two. Căn bậc hai của khối lượng theo thời gian là một đường thẳng, và ion thứ ba nằm trên đường ấy.
:::
:::

::: answer exr:msp-blank-after-coffee
*(a)* Trước lượt 3, giữa 300 và 1500; trước lượt 7, khoảng 20. *(b)* Từ cà phê, trong hộp mẫu. *(c)* Không. *(d)* Mẫu loãng chạy trước, và sau mỗi mẫu đậm có một mẫu trắng.
:::

::: solution exr:msp-blank-after-coffee
*(a)* Với lượt 7 thì dễ: mẫu nước ngay trước nó cho 20, nên trà cũng sẽ cho khoảng 20. Với lượt 3 thì chưa ai đo. Mẫu nước chạy *sau* nó cho 300, còn một mẫu nước chạy ngay sau cà phê hẳn đã cho nhiều hơn. Từ lượt 7, bạn có thể đoán $5400 - 3900 + 20 \approx 1500$.

*(b)* 100 000 ở lượt 2, rồi khoảng 1500, 300, 60 và 20. Từ lượt này sang lượt sau, con số giảm khoảng năm lần. Nếu là nền của đầu dò thì ở lượt 1 cũng phải có. Vậy caffeine của cà phê bám trong kim, trong các ống dẫn hoặc trong cột, rồi ra dần từng chút một. Đó là hộp mẫu.

*(c)* Không. Con số mà bạn muốn trừ đi chưa hề được đo. Lượt 7 thì tốt. Hãy báo cáo lượt 7.

*(d)* Nước, trà loãng, nước, cà phê đậm, rồi lại nước cho đến khi con số trở về 20. Tốt hơn nữa: hãy pha loãng cà phê, để nó không đậm gấp hai mươi lần mọi mẫu khác.
:::

::: answer exr:msp-tea-swallows
*(a)* Một nửa. *(b)* 0,75 mg/L khi không có người anh em sinh đôi, 1,50 mg/L khi có. *(c)* Thứ nuốt tín hiệu nằm trong trà, và bây giờ nó ít đi mười lần. *(d)* Tín hiệu của caffeine nhỏ đi mười lần.
:::

::: solution exr:msp-tea-swallows
*(a)* Cùng một lượng người anh em sinh đôi cho 10 000 trong nước và 5000 trong trà.

*(b)* Không có người anh em sinh đôi, bạn so sánh $6000/8000 = 0{,}75$. Có nó, bạn so sánh hai tỉ số: $1{,}20/0{,}80 = 1{,}50$. Kết quả không có người anh em sinh đôi chỉ bằng một nửa số đúng, và không có gì trên màn hình cảnh báo bạn.

*(c)* 95 phần trăm của tín hiệu đã trở lại. Vậy mất mát ấy không do người anh em sinh đôi, cũng không do thiết bị. Nó do những chất khác trong trà, những chất giành lấy điện tích ở mặt ngoài của các giọt, và bây giờ chúng ít đi mười lần.

*(d)* Caffeine cũng loãng đi mười lần. Tín hiệu của nó xuống gần nền hơn, và với một loại trà loãng thì nó có thể chìm mất trong nền. Người anh em sinh đôi cùng với một lần pha loãng vừa phải thì tốt hơn là chỉ dùng một trong hai cách.
:::

## Mỗi bài một buổi tối

::: hint exr:msp-the-push-takes-time
Khi đẩy đều, tốc độ tăng đều từ 0 đến $v$. Trên đoạn đường này, tốc độ trung bình là bao nhiêu?
:::

::: answer exr:msp-the-push-takes-time
*(c)* Thêm 4 phần trăm, tức là 0,284 µs. *(d)* Không.
:::

::: solution exr:msp-the-push-takes-time
*(a)* Trong cú đẩy, lực ở mọi nơi đều như nhau, nên tốc độ tăng đều, và giá trị trung bình của nó là $v/2$. Thời gian cho quãng $d$ là $d/(v/2) = 2d/v$.

*(b)* Đi hết quãng trống mất $L/v$. Tổng là $(L + 2d)/v$, và $v = \sqrt{2zeU/m}$.

*(c)* $2d/L = 0{,}040$. Vậy caffeine cần $7{,}110 \times 1{,}040 = 7{,}394$ µs, tức là thêm 0,284 µs.

*(d)* Các khối lượng của họ vẫn đúng. Công thức vẫn có dạng "một hằng số nhân với căn bậc hai của $m/z$". Chỉ có hằng số là khác, và hai ion đã biết cho ra nó. Vì thế không ai đo chiều dài ống bằng thước: thang đo đến từ những ion đã biết.
:::

::: hint exr:msp-longer-or-stronger
Ở câu (a), hãy viết $m = Ct^2$ rồi xét một bước nhỏ của $t$. Ở câu (c), hãy làm như vậy với $t = C'/\sqrt{E}$.
:::

::: answer exr:msp-longer-or-stronger
*(b)* Chiều dài gấp đôi: lợi 2 lần. Một nửa điện áp: lợi 1,41 lần. *(d)* Ở 20 000 V, đồng hồ cho phép 3600 và độ tản mát cho phép 40 000. Ở 2000 V, đồng hồ cho phép 11 200 và độ tản mát cho phép 4000.
:::

::: solution exr:msp-longer-or-stronger
*(a)* $m = Ct^2$. Một bước nhỏ cho $\Delta m = 2Ct\,\Delta t$, nên $\Delta m/m = 2\,\Delta t/t$. Độ phân giải là $m/\Delta m = t/2\Delta t$.

*(b)* $R = \dfrac{L}{2\,\Delta t}\sqrt{\dfrac{m}{2zeU}}$. Nó tỉ lệ với $L$ và với $1/\sqrt U$. Mọi thứ làm chuyến bay *lâu hơn* đều giúp cho đồng hồ.

*(c)* Thời gian tỉ lệ với $1/\sqrt E$. Một bước nhỏ cho $\Delta t/t = \delta/2E$, và cùng với (a) thì $R = E/\delta = zeU/\delta$. Đó là mức tốt nhất bạn có thể đạt, dù đồng hồ có hoàn hảo.

*(d)* Ở 20 000 V: $t = 7{,}110$ µs, nên đồng hồ cho phép $7110/2 = 3555$, và độ tản mát cho phép $20\,000/0{,}5 = 40\,000$. Ở 2000 V: $t = 22{,}48$ µs, đồng hồ cho phép 11 240, và độ tản mát cho phép 4000. Lần nào số nhỏ hơn cũng quyết định. Vậy rốt cuộc 20 000 V và 2000 V gần như ngang nhau, điện áp thứ nhất vì đồng hồ, điện áp thứ hai vì độ tản mát. Một cú đẩy ở khoảng giữa thì tốt hơn. Và tốt nhất là dùng một tấm gương để độ tản mát không còn gây hại (@sec:msp-mirror), rồi nhận luôn quãng đường dài hơn mà tấm gương cho không bạn.
:::

::: hint exr:msp-how-far-does-it-fall
Quãng rơi là $\tfrac12 g t^2$, với hòn đá cũng như với ion. Ở câu (d), hãy lấy căn bậc hai của $k_\mathrm{B}T/m$ làm tốc độ.
:::

::: answer exr:msp-how-far-does-it-fall
*(a)* 0,25 nm, khoảng bằng một nguyên tử. *(b)* Không. *(c)* 2 km. *(d)* 0,8 mm, gấp khoảng ba triệu lần. *(e)* Về chuyển động sang bên.
:::

::: solution exr:msp-how-far-does-it-fall
*(a)* $\tfrac12 \times 9{,}81 \times (7{,}11 \times 10^{-6})^2 = 2{,}5 \times 10^{-10}$ m. Một nguyên tử rộng từ 0,1 đến 0,5 nm.

*(b)* Khối lượng không có trong công thức. Trong một căn phòng trống, mọi vật rơi nhanh như nhau. Một ion nặng hơn rơi xa hơn một chút, nhưng chỉ vì nó cần nhiều thời gian hơn cho quãng đường.

*(c)* Rơi 1 mm mất $\sqrt{2 \times 0{,}001/9{,}81} = 14{,}3$ ms. Trong thời gian này, ion bay được $\qty{141000}{m/s} \times \qty{0.0143}{s} \approx 2000$ m.

*(d)* $\sqrt{k_\mathrm{B}T/m} = \sqrt{4{,}12 \times 10^{-21}/3{,}24 \times 10^{-25}} = 113$ m/s. Trong 7,11 µs, quãng ấy là 0,8 mm.

*(e)* Về tốc độ sang bên, không phải về trọng lực. Vì vậy các ống thật có những thấu kính làm bằng điện trường để giữ đám ion lại với nhau. Điện trường từ bên ngoài cũng đáng lo như thế: một điện áp nhỏ ở sai chỗ làm một ion lệch đi xa hơn rất nhiều so với sức hút của cả Trái Đất.
:::

::: hint exr:msp-ten-thousand-waters
Trước hết hãy hỏi: với mỗi mẫu, phòng thí nghiệm có bao nhiêu câu hỏi? Một câu, hay một số câu chưa biết trước?
:::

::: answer exr:msp-ten-thousand-waters
*(a)* Ba bộ thanh. *(b)* Một cái ống hoặc một cái bẫy có độ phân giải cao. *(c)* 24 phút. *(d)* Thiết bị thứ hai.
:::

::: solution exr:msp-ten-thousand-waters
*(a)* Chất cần tìm đã biết, và lần nào cũng là một việc ấy. Ba bộ thanh theo dõi cặp 195 sang 138, cặp 195 sang 110 và cặp của người anh em sinh đôi. Bạn trả tiền cho một cái nền thấp và cho một thiết bị bền, chạy được ngày này qua ngày khác. Bạn chịu mất khối lượng chính xác, và chịu mất mọi chất khác.

*(b)* Ở đây không ai biết phải tìm chất nào. Bạn cần mọi ion cùng một lúc, kèm khối lượng chính xác, nên cần một cái ống có gương hoặc một cái bẫy. Bạn chịu giá cao hơn và chịu chậm hơn, và với 20 mẫu thì điều đó không sao.

*(c)* 10 000 mẫu là bốn phần năm số lượt chạy, vậy có 12 500 lượt. Thời gian là $250 \times 20 \times 60 = 300\,000$ phút, và mỗi lượt có 24 phút.

*(d)* Cái ống hoặc cái bẫy, vì nó đã ghi lại mọi ion. Các thanh chỉ nhìn những cặp mà ai đó đã chọn. Những gì chúng không theo dõi thì đã mất. Đây là một điểm cộng cho thiết bị đắt hơn mà không bảng giá nào cho thấy. Một câu trả lời tốt nêu rõ mình chịu mất điều gì. Một câu trả lời chỉ có ưu điểm là một tờ quảng cáo.
:::

::: hint exr:msp-is-the-ratio-right
Với C, trước hết hãy tính bạn *dự đoán* bao nhiêu số đếm ở 110 nếu tất cả là caffeine. Sau đó so với sai số của những số đếm ít ỏi như thế.
:::

::: answer exr:msp-is-the-ratio-right
*(a)* 0,112; 0,333 và 0,28. *(b)* Chỉ có A. *(c)* Một chất khác cũng cho 195 sang 110. *(d)* Chưa đủ số đếm để viết một câu kết luận.
:::

::: solution exr:msp-is-the-ratio-right
*(a)* và *(b)* Quy tắc chấp nhận từ 0,088 đến 0,132. A đạt với $0{,}112 \pm 0{,}005$. B không đạt, và nó có đủ số đếm. C cũng không đạt.

*(c)* Ở B, cặp có 110 bị thừa. Nếu mọi số đếm ở 138 đều là của caffeine thì ở 110 phải có $0{,}110 \times 4200 = 460$ số đếm. 940 số đếm còn lại đến từ một chất khác có ion ở 195 và cũng cho 110. Bạn được phép nói: "Nhiều nhất 4200 số đếm thuộc về caffeine." Bạn không được nói rằng tất cả đều là của nó, vì chất chưa biết kia cũng có thể cho một ít ở 138.

*(d)* Caffeine sẽ cho $0{,}110 \times 90 = 10$ số đếm ở 110, còn người ta thấy 25. Số đếm và nền cộng lại có sai số khoảng 7. Hiệu này bằng hai lần sai số ấy. Nó có thể do ngẫu nhiên, và cũng có thể do một chất thứ hai. Hãy đo lâu hơn, hoặc lấy một mẫu lớn hơn, và cho đến lúc đó hãy viết "có tín hiệu ở 195 sang 138, chưa kiểm tra được cặp thứ hai".

*(e)* Không nhiều. Thời gian cho biết caffeine có thể có mặt. Nó không cho biết rằng không có chất nào khác ra cùng lúc. Hãy đổi một chút cái cột hoặc chất lỏng. Nếu khi ấy hai cặp tách nhau theo thời gian thì bạn đã tìm ra chất thứ hai.
:::

::: hint exr:msp-a-leak
Khí nào gồm một phần ứng với 28, một phần ứng với 32 và gần một phần trăm là một loại nguyên tử ở 40?
:::

::: answer exr:msp-a-leak
*(b)* 28 so với 32 là 3,68, và 40 so với 28 là 0,012. *(c)* Không khí lọt vào qua một chỗ rò. *(d)* Vạch ở 18.
:::

::: solution exr:msp-a-leak
*(a)* Nước ở 18, nitơ ở 28, oxygen ở 32 và argon ở 40.

*(b)* Các phần mới là 3860, 1048 và 46. Vậy 28 so với 32 là 3,68, và 40 so với 28 là 0,0119.

*(c)* Trong không khí, nitơ so với oxygen là $78{,}1/20{,}9 = 3{,}74$, và argon so với nitơ là $0{,}93/78{,}1 = 0{,}0119$. Cả hai đều khớp. Vậy không khí đang lọt vào. (Ở đây chúng tôi coi thiết bị nhạy như nhau với cả ba khí. Thiết bị thật thì không như vậy, và khi ấy chỉ có phép so sánh với không khí thật mới giúp được.)

*(d)* Một cái bơm yếu sẽ làm *mọi* khí tăng theo cùng một hệ số. Nước tăng 6 phần trăm, còn nitơ tăng gấp khoảng 100 lần.

*(e)* Nước bám trên mọi thành kim loại và thuỷ tinh, và rời khỏi đó rất chậm. Nó đã ở đó trước khi bật bơm, và nó không đến từ chỗ rò.

*(f)* Ở căn phòng cuối cùng. Áp suất ở đó thấp nhất, và quãng đường của ion ở đó dài nhất. Một chỗ rò cùng cỡ ở căn phòng đầu tiên thì hầu như không thấy được, vì đằng nào cũng có nhiều khí đi qua đó.
:::

::: hint exr:msp-banana-and-pear
Cắt mỗi ester ở liên kết giữa nhóm C=O và nguyên tử oxygen kia. Đếm các nguyên tử ở phía có nhóm C=O.
:::

::: answer exr:msp-banana-and-pear
*(a)* Cùng một con số cho cả hai. *(b)* 43,018 và 57,034. *(c)* Thiết bị có độ phân giải lớn hơn 1600. *(d)* Thời gian trong một cột sắc kí khí.
:::

::: solution exr:msp-banana-and-pear
*(a)* $\ce{CH3-CO-O-C5H11}$ và $\ce{C2H5-CO-O-C4H9}$. Cả hai là $\ce{C7H14O2}$, và khối lượng chính xác của mỗi chất đều là 130,0994. Không độ phân giải nào tách được chúng.

*(b)* Chất thứ nhất cho $\ce{CH3CO+}$ với 43,0178. Chất thứ hai cho $\ce{C2H5CO+}$ với 57,0335. Bây giờ chúng khác nhau, vì các mảnh có những nguyên tử khác nhau.

*(c)* Ester thứ hai còn có một nhóm butyl, và $\ce{C4H9+}$ có 57,0699. Hiệu lại là 0,0364. Vậy $57{,}03/0{,}0364 = 1570$ là độ phân giải nhỏ nhất cần có, và các thanh chỉ thấy từng đơn vị nguyên thì không đạt. Muốn có một thung lũng rõ ràng thì cần vài nghìn.

*(d)* Thời gian trong một cái cột (@sec:msp-pair cho biết vì sao hai bằng chứng đi cùng nhau thì mạnh). Mẫu tinh khiết của hai ester cho biết thời gian nào thuộc về chất nào.

*(e)* Ví dụ: "Thiết bị đã tìm thấy những ion có công thức và các mảnh của một ester cũng có trong quả chuối." Một hình vẽ tốt cho câu (a) có hai mạch khác nhau và cùng một con số ở bên dưới cả hai.
:::

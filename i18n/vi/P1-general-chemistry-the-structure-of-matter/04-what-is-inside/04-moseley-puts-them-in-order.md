---
title: Moseley xếp chúng theo thứ tự
source: content/P1-general-chemistry-the-structure-of-matter/04-what-is-inside/04-moseley-puts-them-in-order.md
source_hash: f7a85c64
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy xếp các nguyên tố thành hàng theo khối lượng nguyên tử, nhẹ trước nặng sau. Đến nickel và cobalt thì có gì đó không ổn. Khối lượng trung bình của nguyên tử nickel là 58,69 u, của nguyên tử cobalt là 58,93 u [@ciaaw2026], vậy nickel phải đứng trước. Nhưng nickel có tính chất giống palladium và platinum, nên chỗ của nó là sau cobalt. Năm 1913, các nhà hoá học xếp hai nguyên tố này theo tính chất hoá học. Họ không nói được mình đang đếm cái gì.

Henry Moseley, làm việc trong phòng thí nghiệm của Rutherford ở Manchester, đi tìm một con số có thể đọc được từ chính nguyên tử.

## Mỗi kim loại hai vạch {#sec:nuc-two-lines-for-each-metal}

Khi các electron nhanh đập vào một miếng kim loại trong ống đã hút hết không khí, kim loại phát ra tia X. Tia X cũng là ánh sáng, nhưng sóng của nó ngắn hơn sóng của ánh sáng bạn nhìn thấy chừng một nghìn lần. Moseley cho tia X rọi vào một tinh thể rồi đặt kính ảnh ở chỗ tinh thể hắt nó tới. Tinh thể làm với tia X điều mà lăng kính làm với ánh sáng mặt trời. Nó hắt mỗi bước sóng đi theo một góc riêng.

::: experiment xp:nuc-moseley-plates (Mười kim loại, lần lượt từng thứ một)
Moseley lần lượt đưa từng kim loại vào ống, và mỗi lần ông cho kính ảnh hứng tia chừng năm phút [@moseley1913]. Trên mỗi tấm kính có hai vạch tối sắc nét, một vạch mạnh và một vạch yếu. Từ góc của vạch, ông tính ra bước sóng.
:::

Trước khi xem các tấm kính, bạn hãy đoán thử. Mười kim loại từ calcium đến kẽm có màu khác nhau, nóng chảy ở những nhiệt độ khác nhau và phản ứng theo mười kiểu khác nhau. Các vạch của chúng sẽ thế nào? Hãy xem @fig:nuc-x-ray-staircase.

::: figure fig:nuc-x-ray-staircase {fig=p1-04-x-ray-staircase width=0.85}
Hai vạch của mười kim loại, vẽ ở các góc trong [@moseley1913, Table I]. Scandium có trong hàng, nhưng ông không có tấm kính nào của nó.
:::

Các vạch này chẳng biết gì về màu sắc hay nhiệt độ nóng chảy. Chúng đi xuống một cái cầu thang, và nguyên tố nào cũng có hai vạch giống như nguyên tố bên cạnh, chỉ dịch đi một bậc. Hai vạch này là một họ vạch. Giữa calcium và titanium, các vạch nhảy một lần qua hai bậc, vì ở đó thiếu một nguyên tố.

## Một vạch biết đếm {#sec:nuc-a-line-that-counts}

Mỗi bậc cao bao nhiêu? Từ nguyên tố này sang nguyên tố kế tiếp, góc và bước sóng không thay đổi đều. Vậy hãy thử tần số $\nu = c/\lambda$, trong đó $c$ là tốc độ ánh sáng. Cứ hai nguyên tố lấy một, với bước sóng của vạch mạnh trong [@moseley1914, Table I]:

| | Ca | Ti | Cr | Fe | Ni | Zn |
| --- | --- | --- | --- | --- | --- | --- |
| Vị trí trong hàng | 20 | 22 | 24 | 26 | 28 | 30 |
| Bước sóng $\lambda$, pm | 336,8 | 275,8 | 230,1 | 194,6 | 166,2 | 144,5 |
| Tần số $\nu$, $10^{17}$ Hz | 8,90 | 10,87 | 13,03 | 15,41 | 18,04 | 20,75 |
| Căn bậc hai $\sqrt{\nu}$, $10^{8}\,\sqrt{\text{Hz}}$ | 9,43 | 10,43 | 11,41 | 12,41 | 13,43 | 14,40 |

Tần số tăng mỗi lúc một nhanh: lúc đầu 1,97, về cuối 2,71. Thứ gì tăng như vậy thì có thể là một bình phương, nên hãy lấy căn bậc hai. Bây giờ nhìn hàng cuối. Nó tăng 1,00; 0,98; 1,00; 1,02 và 0,97. Đi hai chỗ trong hàng là lên một bậc chừng 1, và từ calcium đến kẽm bậc nào cũng như vậy. @fig:nuc-moseley-line có tất cả các nguyên tố mà ông đo được vạch này. Ta viết $Z$ cho vị trí trong hàng.

::: figure fig:nuc-moseley-line {fig=p1-04-moseley-line width=0.85}
Căn bậc hai của tần số vạch mạnh, tính bằng $10^8\,\sqrt{\text{Hz}}$, của 21 nguyên tố [@moseley1914, Table I]. Đường xanh lam là đường thẳng khớp nhất với mười bốn điểm đầu.
:::

::: law law:nuc-moseley (Định luật Moseley) {evidence=xp:nuc-moseley-plates lean="none: định luật tìm ra bằng phép đo"}
Với vạch tia X mạnh nhất của họ vạch này, căn bậc hai của tần số là một đường thẳng theo $Z$:
$$ \nu = \nu_1\,(Z - \sigma)^2. $$ {#eq:nuc-moseley}
Hai số $\nu_1 = \qty{2.459e15}{Hz}$ và $\sigma = 0{,}963$ là như nhau cho mọi nguyên tố từ nhôm đến kẽm.
:::

Định luật có giới hạn của nó. Từ yttrium trở đi, các điểm nhích lên trên đường thẳng một chút. Với bạc, ở vị trí 47, đường thẳng cho 47,6. Moseley cũng thấy điều này, và ông không giấu.

Dùng định luật theo chiều ngược lại, một vạch tia X cho bạn biết vị trí của một nguyên tố. Với cobalt nó cho 27,00, với nickel 28,05. Vậy cobalt đứng trước, đúng như các nhà hoá học đã nói, và khối lượng là thứ không nên dùng để đếm. @fig:nuc-weight-order-fails cho thấy hai cách xếp cùng sáu điểm ấy thành hàng.

::: figure fig:nuc-weight-order-fails {fig=p1-04-weight-order-fails width=1}
Căn bậc hai của tần số, tính bằng $10^8\,\sqrt{\text{Hz}}$, của sáu kim loại. (a) Xếp theo nguyên tử khối dùng năm 1913, nickel quá cao còn cobalt quá thấp. (b) Xếp theo vị trí trong hàng, mọi điểm nằm trên một đường thẳng.
:::

## Người ta đang đếm cái gì? {#sec:nuc-what-is-counted}

Một con số tăng thêm một khi đi từ nguyên tố này sang nguyên tố kế tiếp hẳn phải đếm một thứ gì đó trong nguyên tử. Rutherford đã tìm ra phần giữa mang điện dương, và Antonius van den Broek đã đề xuất rằng điện tích của nó tăng một đơn vị từ nguyên tố này sang nguyên tố kế. Moseley ghép hai điều lại: $Z$ là số đơn vị điện dương trong hạt nhân [@moseley1913, p. 1031]. Đó chính là [số hiệu nguyên tử]{.idx} mà bạn biết từ bảng tuần hoàn, tức là số proton.

Hãy để ý bước đi từ một phép đo đến một ý nghĩa. Các tấm kính cho thấy có cái gì đó tăng lên từng bậc bằng nhau. Nói rằng đó là điện tích hạt nhân thì đã là một kết luận, và là một kết luận tốt. Vạch này đến từ một electron ở sát hạt nhân, và electron như thế phải cảm nhận được điện tích ở đó. Nó không cảm nhận được tất cả. Một electron khác gần hạt nhân che mất chừng một đơn vị, và vì thế $\sigma$ gần bằng 1. Chương 8 sẽ trở lại chuyện các electron che hạt nhân của nhau.

Như vậy con số 79 của mục trước đã có nguồn gốc. Các vạch tia X của vàng đặt nó vào vị trí 79 [@moseley1914, Table II]. Rutherford đã đoán chừng 100.

## Những chỗ trống {#sec:nuc-the-empty-places}

Nếu các nguyên tố được đếm chứ không phải được cân thì ta thấy được chỗ nào thiếu một nguyên tố. Với những nguyên tố nặng hơn, Moseley dùng một họ vạch thứ hai, và ở ba chỗ bậc thang cao gấp đôi, như trong @fig:nuc-gap-at-43.

::: figure fig:nuc-gap-at-43 {fig=p1-04-gap-at-43 width=1}
Ba đoạn trên đường của họ vạch thứ hai [@moseley1914, Table II]. Trục đứng vẫn là căn bậc hai của tần số. Vòng tròn rỗng nằm chính giữa hai nguyên tố bên cạnh. Chúng tôi bỏ số 59, vì ông không tách được vạch của nó khỏi một vạch của số 57.
:::

::: example ex:nuc-moseley (Đoán trước vạch của một nguyên tố)
Moseley không có scandium. Vạch mạnh của nó phải ở đâu? Scandium có $Z = 21$.

*Giải.* Thay định luật vào $\lambda = c/\nu$:
$$ \lambda = \frac{\const{c}}{\qty{2.459e15}{Hz} \times (21 - \qty{0.963}{})^2} = \qty{3.037e-10}{m}. $$

*Nhìn lại.* Đó là 303,7 pm, nằm giữa calcium 336,8 pm và titanium 275,8 pm. Về sau người ta đã đo vạch này, được 303,1 pm [@nistxray2026]. Định luật lập từ những nguyên tố khác mà đúng đến 0,2 phần trăm.
:::

Vậy có thể đi tìm một nguyên tố còn thiếu khi trong tay đã có các vạch của nó. Moseley viết rằng giữa nhôm và vàng còn "ba, và chỉ ba" nguyên tố chưa tìm ra: số 43, 61 và 75 [@moseley1914, p. 712]. Số 75, rhenium, được phát hiện nhờ các vạch tia X vào năm 1925 [@ciaaw2026].

Nhưng ông đếm chưa đúng. Ông đã tin một báo cáo nói rằng thulium là hai nguyên tố, và cho nó hai chỗ 69 và 70. Thế là ytterbium và lutetium bị đẩy lên cao một chỗ, và lutetium ngồi vào chỗ 72. Thật ra chỗ 72 đang trống. Dirk Coster và George de Hevesy tìm thấy hafnium ở đó vào năm 1923 [@ciaaw2026]. Định luật thì tốt, chỉ có một mục trong danh sách là sai. Moseley không kịp sửa. Ông tử trận ở Dardanelles trong Chiến tranh thế giới thứ nhất [@nobel1924].

Lần này phải bỏ điều gì? Khối lượng phải nhường chỗ, nó không còn là con số nói một nguyên tử thuộc nguyên tố nào. Giờ thì một câu hỏi cũ trở lại, và còn khó hơn trước. Nếu $Z$ tăng từng bậc bằng nhau, sao khối lượng lại không như thế? Và sao cobalt, kém một điện tích, lại nặng hơn nickel?

::: check chk:moseley-puts-them-in-order
1. Một kim loại có vạch mạnh ở 154,9 pm. Hãy tìm $Z$ bằng @eq:nuc-moseley. Đó là kim loại nào?
2. Vạch mạnh của molybdenum ($Z = 42$) ở 72,1 pm, của ruthenium ($Z = 44$) ở 63,8 pm. Hãy ước lượng vạch của nguyên tố 43. Vì sao lấy trung bình hai bước sóng không phải là cách tốt nhất?
3. Tellurium có nguyên tử khối lớn hơn iodine mà lại đứng trước. Bạn dự đoán gì về các vạch tia X của hai nguyên tố này?
4. Có người nói: "Moseley đã nhìn thấy các proton trên kính ảnh." Ông đã thấy gì, và đã kết luận gì?
:::

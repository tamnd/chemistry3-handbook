---
title: Bước chuyển ở một nhiệt độ
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/03-a-change-at-one-temperature.md
source_hash: 0e8828df
translator: agent:vi-2026-12
reviewed_by: ""
---

Mười sáu ô mất sự đồng màu từng chút một. Carbon dioxide thì mất vạch của nó ở một điểm. Cái nằm giữa hai chuyện ấy là một con số: có bao nhiêu ô.

## Vẫn quy tắc ấy, một tấm lớn hơn {#sec:nei-larger-grids}

Hãy để một chương trình chơi theo quy tắc của @def:nei-die trên 10 000 ô.

::: figure fig:nei-three-grids {fig=p6-13-three-grids-three-temperatures width=1}
Một lưới 100 nhân 100 ô ở $kT = 2{,}0$; 2,27 và $3{,}5\,\varepsilon_\mathrm{n}$. Ván thứ nhất bắt đầu với mọi ô đều sẫm, hai ván kia bắt đầu ngẫu nhiên. Các số ngẫu nhiên có điểm khởi đầu cố định.
:::

Ở 2,0, tấm có màu sẫm với những hòn đảo nhạt, và điểm trung bình là 0,91. Ở 3,5, sẫm không nhiều hơn nhạt, chỉ còn những đám vài ô. Trong hình ở giữa có những hòn đảo đủ mọi cỡ: đảo nhỏ, đảo lớn, và đảo nằm trong đảo.

Bây giờ hãy đếm xem điểm trung bình phụ thuộc vào cỡ của lưới thế nào. Với những lưới đến 8 nhân 8, một chương trình đếm được trọn vẹn, còn với một tấm vô tận thì có một công thức, sẽ đến ở phía dưới.

::: figure fig:nei-size-sharp {fig=p6-13-size-makes-it-sharp width=1}
Điểm trung bình của các lưới có cạnh 2, 3, 4, 6 và 8 ô, đếm trọn vẹn. Đường đậm là công thức cho một tấm vô tận.
:::

Hãy đọc @fig:nei-size-sharp ở cả hai phía. Ở 2,0, mọi lưới có cạnh từ 4 ô trở lên có điểm gần như nhau, khoảng 0,91. Ở 3,0, điểm giảm theo cỡ: 0,70; 0,60; 0,45 và 0,35 cho cạnh 3, 4, 6 và 8 ô. Với tấm vô tận thì nó bằng không. Vậy một tấm lớn hơn giữ được sự đồng màu ở phía dưới, và mất nó ở phía trên. Đoạn dốc ở giữa ngày càng đứng, và ở giới hạn nó thành một góc nhọn tại 2,269.

Một con số bằng không ở phía này của một bước chuyển và khác không ở phía kia được gọi là **tham số trật tự**. Ở đây, đó là điểm trung bình của một tấm vô tận. Nó nói hai điều cùng lúc: có sự đồng màu hay không, và nhiều đến đâu.

::: figure fig:nei-heat {fig=p6-13-heat-at-the-change width=1}
Nhiệt dung tính trên mỗi ô, cho những tấm có cạnh 4, 8, 16 và 32 ô. Các điểm cao nhất là 0,82; 1,19; 1,55 và 1,90 $k$.
:::

Nhiệt kể cùng câu chuyện ấy. Gần 2,3, chỉ cần ấm thêm một chút là nhiều cặp bị đứt, và nhiệt dung có một cái đỉnh. Mỗi lần cạnh dài gấp đôi, đỉnh cao thêm gần như cùng một bậc, từ 0,35 đến 0,38. Vậy trong một tấm vô tận, nó không có giới hạn trên, nhưng nó lớn lên rất chậm. Một góc nhọn thật sự cần vô số ô. Trong một giọt nước có $10^{21}$ phân tử, và với mọi dụng cụ đo thì thế là đủ.

## Không ai ra lệnh {#sec:nei-nobody}

Một ô riêng lẻ nhận thấy gì ở bước chuyển? Hãy lấy hai nhiệt độ, một ở ngay dưới và một ở ngay trên nó, 2,20 và 2,34. Một lần lật tốn 4 được thực hiện 16 lần trong 100 ở nhiệt độ thấp hơn, và 18 lần trong 100 ở nhiệt độ cao hơn. Ở cả hai phía, một ô theo cùng một quy tắc, với những con số gần như nhau. Thế mà một tấm lớn có điểm 0,785 ở phía này và không ở phía kia.

::: figure fig:nei-nobody-orders {fig=p6-13-nobody-gives-an-order width=1}
Hai mảnh cắt từ những lưới lớn ở 2,0 và 3,5, và trong mỗi mảnh là một ô cùng bốn láng giềng của nó. Quy tắc ở ô ấy vẫn thế. Chỉ có cả tấm là khác.
:::

Vì vậy, đừng tìm nguyên nhân trong một ô riêng lẻ. Không ô nào thay đổi, và không ô nào ra lệnh. Bước chuyển là của đám đông. Đó là điều chính của chương này. Các phân tử carbon dioxide ở 30 °C và ở 32 °C vẫn là những phân tử ấy, với cùng hình dạng và cùng lực hút.

## Vì sao một tấm giữ được {#sec:nei-island}

Một hàng đứt ở mọi nhiệt độ. Vì sao một tấm thì không? Hãy xem lật cả một hòn đảo thì tốn bao nhiêu.

::: figure fig:nei-island {fig=p6-13-island-in-a-sheet width=1}
Những hòn đảo bị lật có cạnh 2, 4 và 6 ô trong một tấm, và những đoạn bị lật dài 2, 4 và 6 ô trong một hàng. Trong tấm, bờ đảo dài ra. Trong hàng thì lúc nào cũng là hai chỗ đứt.
:::

Trong một hàng, một đoạn bị lật có hai đầu. Nó tốn $4\varepsilon_\mathrm{n}$, dù là mười ô hay một triệu ô. Trong một tấm, hòn đảo có bờ ở khắp xung quanh. Một đảo 10 nhân 10 ô có 40 cặp khác màu, và tốn $80\,\varepsilon_\mathrm{n}$. Một đảo 100 nhân 100 tốn 800. Vì vậy, khi lạnh, đảo lớn rất hiếm, và phần lớn các ô vẫn như cũ.

Nhưng đó mới là một nửa của phép đếm. Một bờ dài có thể mang nhiều hình dạng, và mỗi hình dạng là một cách. Khi bờ dài thêm một bước, thừa số bị nhân thêm với $\mathrm{e}^{-2K}$, còn số hình dạng tăng theo một thừa số giữa 2 và 3. Khi lạnh, cái giá thắng. Khi ấm, các hình dạng thắng, đảo đủ mọi cỡ xuất hiện, và sự đồng màu mất đi. Giữa hai phía ấy phải có một nhiệt độ. @exr:nei-island cho bạn ước đoán đầu tiên về nó.

## Điều đã được chứng minh {#sec:nei-proved}

::: law law:nei-critical (Bước chuyển của tấm phẳng) {lean="none: trích dẫn, vì phép chứng minh vượt xa cuốn sách này; các phép đếm của chúng tôi trên những tấm hữu hạn khớp với nó"}
Trong một tấm phẳng gồm các ô vuông và vô tận, sự đồng màu chấm dứt ở
$$ kT_\mathrm{c} = \frac{2\,\varepsilon_\mathrm{n}}{\ln(1+\sqrt2)} = \qty{2.269}{}\,\varepsilon_\mathrm{n}. $$ {#eq:nei-critical}
Dưới nhiệt độ này, điểm trung bình là
$$ m = \left[1 - \frac{1}{(\sinh 2K)^4}\right]^{1/8}, $$ {#eq:nei-onsager}
và ở trên nó thì $m = 0$. Cả hai công thức đều chính xác [@duminilcopin2022; @baxter2011].
:::

Chúng tôi trích dẫn định luật này và không dẫn ra nó. Nhưng bạn thử nó được. Ở $kT = 2\varepsilon_\mathrm{n}$, nó cho $m = 0{,}911$, còn lưới lớn của chúng tôi có 0,909. Vị trí của bước chuyển còn tìm được bằng một mẹo khéo chỉ dài vài dòng (@exr:nei-partner). Cái mẹo ấy cần một chữ "nếu", còn phép chứng minh đầy đủ thì không.

::: figure fig:nei-who-proved {fig=p6-13-who-proved-what width=1}
Ai tìm ra điều gì. Câu hỏi có từ năm 1920. Câu trả lời chính xác cho tấm phải mất hơn ba mươi năm. Cho không gian thì đến nay vẫn chưa có công thức chính xác nào. Các năm lấy từ [@deoliveira2025; @acharyya2026].
:::

Số mũ 1/8 rất nhỏ. Vì thế đường cong rơi rất dốc ở cuối: ở 2,20, tức là thấp hơn bước chuyển 3 %, điểm vẫn còn 0,785. Trong không gian, với sáu láng giềng, số mũ lớn hơn. Ở đó không ai biết công thức nào, nhưng những phép tính dài cho 0,3265, và chỉ chữ số cuối là còn chưa chắc [@pelissetto2002]. Bạn sẽ gặp lại con số này trong một ống thuỷ tinh.

Bây giờ hãy làm xong dự đoán ở trang đầu. Những người trên quảng trường có thể cùng màu. Dưới bước chuyển, phần lớn họ mặc cùng một màu, dù đám đông lớn đến đâu. Nhưng không phải *tất cả*. Ở 2,0, cứ 100 người thì có khoảng 4 người mặc màu kia.

::: check chk:nei-row-or-sheet
@fig:nei-check-row vẽ điểm trung bình của 16 ô trong ba trường hợp: trong một vòng, trong một tấm có các mép nối với nhau, và tự do, tức là không có cái giá nào giữa các láng giềng.

1. Đường cong nào thuộc về trường hợp nào?
2. Bây giờ mỗi trường hợp lấy 64 ô. Ở $kT = 1{,}5\,\varepsilon_\mathrm{n}$, đường nào trong ba đường gần như ở nguyên chỗ cũ?
:::

::: figure fig:nei-check-row {fig=p6-13-check-row-or-sheet width=0.9}
Dành cho @chk:nei-row-or-sheet. Điểm trung bình của mười sáu ô, đếm trọn vẹn.
:::

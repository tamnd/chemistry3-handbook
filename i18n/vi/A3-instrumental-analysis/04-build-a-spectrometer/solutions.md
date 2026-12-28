---
title: Lời giải
source: content/A3-instrumental-analysis/04-build-a-spectrometer/solutions.md
source_hash: 26c68c3c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:grt-orders
Khoảng cách khe là $1\,000\,000/600 = 1667$ nm, và $1667/550 = 3{,}03$. Vậy có ba bậc. Các sin của chúng là 0,33; 0,66 và 0,99, và các góc là 19,3°; 41,3° và 81,9°. Các tia A, B và D là đúng. Tia C nằm giữa bậc hai và bậc ba, nơi ánh sáng này tối.
:::

::: answer chk:grt-half-the-film
Hướng giữ nguyên, vì nó chỉ phụ thuộc vào khoảng cách khe. Hiệu nhỏ nhất tăng gấp đôi, vì chỉ còn một nửa số khe được chiếu sáng. Và chỉ một nửa ánh sáng đi qua, nên ảnh tối hơn. Trong cái hộp, bạn chỉ thấy điều cuối cùng này, vì khe hở giữa hai miếng bìa mới là thứ giới hạn chi tiết.
:::

::: answer chk:grt-longer-box
Tam giác giữ nguyên hình dạng, vì góc vẫn thế. Mọi cạnh của nó dài ra $450/300 = 1{,}5$ lần. Vậy 600 nm nằm ở $94{,}3 \times 1{,}5 = 141$ mm.
:::

::: answer chk:grt-read-the-place
Các vạch nằm ở 67, 85 và 90,5 mm. Từ đó được 436, 545 và 578 nm. Nếu bạn biết vị trí đến 0,5 mm, chiều dài đến 2 mm và tấm phim đến 1 phần trăm, thì các độ không đảm bảo là 6, 7 và 7 nm. Hai vạch cuối cách nhau 33 nm, nên bạn có thể chắc rằng đó là hai vạch. Nếu bạn đọc một vị trí lệch 0,5 mm so với chúng tôi, bạn đã đọc tốt hết mức mà thang đo cho phép.
:::

::: answer chk:grt-which-slit
Các bề rộng dải phổ ở gần cặp vạch vàng là 0,9; 2,9 và 5,8 nm. Vậy đường cong có hai vạch tách hẳn là của khe 0,15 mm. Đường cong có một bậc ở giữa là của khe 0,5 mm: hai tấm ảnh chồng lên nhau một phần, và mẩu ở giữa có ánh sáng của cả hai. Đường rộng nhất là của khe 1 mm. Ở đó gần như ai cũng sẽ nói "một vạch". Với 0,5 mm, một con mắt cẩn thận vẫn thấy được rằng có gì đó đang nấp.
:::

::: answer chk:grt-choose-a-slit
Một phần mười của 60 nm là 6 nm, vậy hãy lấy 5 nm. Đo độ hấp thụ ở đỉnh. Rồi đo lại với 2 nm. Nếu hai giá trị khớp nhau trong phạm vi độ phân tán của các số đọc, hãy ở lại với 5 nm, vì nó cho nhiều ánh sáng gấp sáu lần so với 2 nm. Đỉnh chỉ mất 0,3 phần trăm.
:::

::: answer chk:grt-guest
Ánh sáng 380 nm đến ở bậc hai, vì $2 \times 380 = 760$. Đèn có thứ ánh sáng ấy. Mẫu lấy nó đi, nên số đọc ở 760 nm giảm, dù mẫu không làm gì ánh sáng 760 nm. Máy cho thấy một dải không hề có. Một tấm lọc cam hoặc đỏ đặt trước đầu dò loại được vị khách.
:::

::: answer chk:grt-dark-or-stray
Cốc B. Trong khoảng từ 485 đến 525 nm, đường cong của nó nằm phẳng ở 2 phần trăm. Không dải nào của một chất có đáy phẳng. Ánh sáng còn lại ở đó là ánh sáng lạc, 2 phần trăm của ánh sáng đầy đủ, và không thể đọc được độ hấp thụ cao hơn 1,7. Muốn tìm giá trị thật, hãy lấy ít chất lỏng hơn. Pha loãng nó còn một phần tư bằng nước, đo lại, rồi nhân độ hấp thụ với bốn.
:::

::: answer chk:grt-page
1. Bề rộng dải phổ 5 nm. Với một dải rộng 20 nm, bạn muốn có 2 nm. Với 5 nm, đỉnh bị đọc thấp hơn 3 phần trăm.
2. Ánh sáng lạc 0,5 phần trăm. Nó đặt trần ở $-\log_{10} 0{,}005 = 2{,}3$. Độ hấp thụ 2,3 sẽ hiện ra thành 2,0.

Màn hình đi đến 3,0, nhưng cao hơn 2,3 thì nó không bao giờ cho thấy được gì. Số điểm và khoảng đo thì tốt, và chúng không giúp được gì.
:::

## Những bước đầu tiên

::: solution exr:grt-orders-of-a-film
1. $1\,000\,000/300 = 3333$ nm.
2. $\sin\theta = 550/3333 = 0{,}165$, nên $\theta = 9{,}5°$.
3. Lục: $3333/550 = 6{,}06$, vậy sáu bậc. Đỏ: $3333/700 = 4{,}8$, vậy bốn bậc.
4. Bậc một đi từ 6,9° đến 12,1°, bậc hai từ 13,9° đến 24,8°. Chúng không chạm nhau. Bậc ba bắt đầu với màu tím ở 21,1°, và ở đó bậc hai vẫn còn màu đỏ của nó. Nói chung hơn, màu tím của bậc $m+1$ nằm ở tích $400(m+1)$ và màu đỏ của bậc $m$ nằm ở $700m$. Với $m=1$, hai số ấy là 800 và 700. Với $m=2$, chúng là 1200 và 1400.
:::

::: solution exr:grt-longer-box
1. $92{,}5 \times 500/300 = 154$ mm.
2. Ở 155,2 mm, quy tắc cho 592,8 nm, vậy một milimét ứng với 3,5 nm.
3. $0{,}5 \times 3{,}5 = 1{,}7$ nm. Trong cái hộp 300 mm, nó là 2,9 nm.
4. Ánh sáng đi qua khe toả rộng ra trên đường đi. Ở cuối một cái hộp dài hơn, phần ánh sáng rơi vào máy ảnh nhỏ hơn. Ngoài ra các màu cũng trải ra trên một dải dài hơn.
:::

::: solution exr:grt-band-through-a-slit
1. *Trái:* trước đó là một dải màu đầy đủ, và sau khi giọt màu rơi vào thì có một chỗ tối. *Giữa:* cái khe, và nhiều ảnh của nó nằm cạnh nhau, mỗi ảnh một màu, mỗi ảnh chồng một phần lên các ảnh bên cạnh. Một trong số đó tối. *Phải:* một ngọn đồi, rộng 12 nm ở nửa chiều cao.
2. Bề rộng dải phổ lớn bằng bề rộng của dải. Bảng ở @sec:grt-band-through-slit có tỉ số này trong con số cuối cùng của dòng 20 nm: từ độ hấp thụ 1 chỉ còn lại 0,61. Ngọn đồi thấp hơn và rộng hơn.
3. Một phần mười của 12 nm, tức khoảng 1 nm.
:::

::: solution exr:grt-which-is-a-guest
1. $872 = 2 \times 436$ và $1092 = 2 \times 546$. Vị khách của 578 sẽ nằm ở 1156 nm, ngoài khoảng đo.
2. 812 nm. Một nửa của nó là 406 nm, và ở đó không tìm thấy vạch nào. Vậy đó là ánh sáng 812 nm ở bậc một.
3. 578 và 812 nm. Các vạch ở 436 và 546 nm bị lấy đi, và khách của chúng cũng đi theo.
4. Không. Tấm lọc chặn ánh sáng theo bước sóng của nó, và việc đó xảy ra trước hay sau cách tử thì cũng thế. Trong một cái máy thật, chỗ đặt có ảnh hưởng một chút đến ánh sáng lạc.
:::

## Hai ý cùng lúc

::: solution exr:grt-two-films
1. Với 500 khe: 69, 86 và 103 mm. Với 1000 khe: 151, 198 và 257 mm (@fig:grt-answer-films).
2. Với 500 khe là 3,0 nm. Với 1000 khe, một milimét ứng với 1,9 nm, vậy là 0,97 nm.
3. Với màu thực phẩm, hãy lấy tấm phim 500 khe. Bề rộng dải phổ 3 nm nhỏ hơn nhiều so với một phần mười của 150 nm, và mọi màu nằm gọn trên vách. Với cặp vạch ở 578 nm, tấm phim 1000 khe có 0,9 nm và tách được hai vạch. Tấm kia, với 2,9 nm, thì không. Nhưng khi ấy các vạch nằm ở 212 mm, mà vách chỉ đến 170.
4. Làm cái hộp ngắn lại. Với $L = 190$ mm, màu đỏ 650 nm nằm ở 163 mm. Khi ấy bề rộng dải phổ ở 550 nm là 1,5 nm, vẫn tốt hơn so với tấm phim thứ nhất. Hoặc xoay tấm phim và máy ảnh rồi nhìn các màu từ một phía khác; khi ấy bạn cần một thang đo mới.

::: figure fig:grt-answer-films {fig=a3-04-answer-two-films width=1}
Vách của cái hộp với cả hai thang đo. Với 1000 khe trong một milimét, chỉ màu lam và một phần màu lục rơi vào một cái vách rộng 170 mm. Tính từ @eq:grt-scale.
:::
:::

::: solution exr:grt-flat-bottom
1. Bộ chọn. Có ánh sáng màu khác đến, hoặc có ánh sáng đi vòng qua mẫu. Các điểm dừng lại dưới một cái trần, và nhiễu không làm như thế.
2. Trần ở gần 1,70, nên $s = 10^{-1{,}7} = 0{,}02$, tức 2 phần trăm.
3. $T_\text{đọc} = 10^{-1{,}30} = 0{,}0501$. Phần ánh sáng thật là $(0{,}0501-0{,}02)/0{,}98 = 0{,}0307$, và $A = 1{,}51$. Năm giọt có độ hấp thụ thật 0,25, như phép sửa cho 0,243 cho thấy. Vậy một giọt có 0,05, và có 30 giọt trong một lít.
4. Không. Với 1,67, giá trị thật là 2,85, còn với 1,69 thì là 3,37. Số đọc đổi 0,02, ít hơn độ phân tán của nhiều máy, mà kết quả dời đi nửa đơn vị. Ở gần trần, một phép sửa biến nhiễu thành những con số.
5. Không, cảm ơn. Thêm một chữ số thì chỉ thấy cái trần chính xác hơn. Hãy đòi một cái hộp tối hơn, hoặc pha loãng mẫu.
:::

::: solution exr:grt-straight-correction
1. Một điểm ở −0,04, hai điểm gần −0,1 và một điểm ở +0,03.
2. Đường thẳng tốt nhất nằm ngang, ở −0,06 nm. Độ dốc của nó nhỏ hơn 0,00003 nm cho mỗi nanômét.
3. Khi ấy các sai lệch là +0,02; −0,07; −0,03 và +0,09 nm. Kết quả giống như một phép dời chung. Một đường thẳng sửa được một thang đo bị dời hoặc giãn đều, mà thang đo này không thuộc loại nào trong hai loại ấy.
4. Một đường cong có bốn con số tự do đi qua cả bốn điểm. Bạn không nên tin nó trong khoảng từ 440 đến 540 nm, vì ở đó không có điểm nào. Nó đi qua bốn điểm và muốn làm gì ở giữa thì làm. Bạn cần thêm những vạch đã biết, và tốt nhất là ở khoảng còn trống.
:::

::: solution exr:grt-red-cup
1. *Trái:* đỏ và cam còn lại, lục và lam tối đi. *Giữa:* các mũi tên của ánh sáng đỏ đi qua nước, còn các mũi tên của lam và lục dừng lại trong nước. *Phải:* một đường cong gần bằng 0 cho đến khoảng 570 nm và cao ở vùng đỏ.
2. Không thấy gì, hoặc gần như không. Nước lấy ánh sáng lam đi, và trong đèn không có ánh sáng đỏ nào để đi qua. Cái cốc trông màu đen.
3. "Nước đỏ lấy màu lục và màu lam ra khỏi ánh sáng trắng. Màu đỏ đã có sẵn trong ánh sáng từ trước."
4. Một đường nằm ngang ở 2 phần trăm trong vùng lục. Đó là ánh sáng lạc, hoặc là ánh sáng mà nước không lấy đi được. Bạn nhận ra nó vì thêm màu không làm nó thay đổi.
:::

## Cho một buổi tối

::: hint exr:grt-derive-scale
Với câu 2, hãy lấy đạo hàm của $x\,(x^2+L^2)^{-1/2}$ theo quy tắc cho tích. Rồi dùng $L/\sqrt{x^2+L^2} = \cos\theta$.
:::

::: solution exr:grt-derive-scale
1. Cái khe, vị trí trên thang đo và tấm phim tạo thành một tam giác vuông tại cái khe. $x$ nằm đối diện $\theta$, và cạnh dài nhất là $\sqrt{x^2+L^2}$.
2. $\lambda = d\,x\,(x^2+L^2)^{-1/2}$. Vậy

$$ \frac{\mathrm{d}\lambda}{\mathrm{d}x} = d\left[(x^2+L^2)^{-1/2} - x^2 (x^2+L^2)^{-3/2}\right] = \frac{d\,L^2}{(x^2+L^2)^{3/2}} = \frac{d}{L}\cos^3\theta . $$

3. $d/L = 6{,}67$ nm cho một milimét. Ở 450 nm, $\cos\theta = 0{,}974$, và kết quả là 6,2. Ở 650 nm, $\cos\theta = 0{,}946$, và kết quả là 5,6. Cả hai đều có trong bảng.
4. Từ 400 đến 700 nm, $\cos\theta$ chỉ đi từ 0,980 đến 0,937. Luỹ thừa ba của nó đi từ 0,94 đến 0,82. Vậy độ dốc thay đổi một phần tám, và đường cong gần như là một đường thẳng.
5. $x = L\,\lambda/\sqrt{d^2-\lambda^2}$.
:::

::: hint exr:grt-derive-smallest
Hãy ghép khe 1 với khe $N/2+1$, khe 2 với khe $N/2+2$, và cứ thế tiếp tục. Trên cả dãy khe, đoạn đi thêm phải tăng đúng một bước sóng.
:::

::: solution exr:grt-derive-smallest
1. Khe 1 và khe $N/2+1$ bây giờ lệch nhịp nửa bước sóng và triệt tiêu nhau. Khe 2 và khe $N/2+2$ cũng thế, vì mỗi cặp như vậy cách nhau cùng một khoảng. Vậy khe nào cũng có bạn ghép đôi, và không còn lại gì.
2. Từ khe 1 đến khe $N/2+1$ có $N/2$ bước. Cộng lại, chúng phải cho nhiều hơn trước $\lambda/2$, nên mỗi bước cho nhiều hơn $\lambda/N$. Một bước là $d\sin\theta$. Vậy $d\sin\theta' = m\lambda + \lambda/N$.
3. $d\sin\theta' = m(\lambda+\Delta\lambda)$. So với câu 2: $m\,\Delta\lambda = \lambda/N$, và $\Delta\lambda = \lambda/(mN)$.
4. Trong bậc một, cả hai tách vạch tốt như nhau. Cái có 500 vạch rộng 10 mm, cái kia rộng 5 mm. Cái có 1000 vạch trải các màu ra những góc lớn hơn.
5. Vì ở đó cái khe quyết định, chứ không phải số vạch. Khe có bề rộng tính bằng milimét. Cách tử nào trải màu rộng hơn thì từ bề rộng ấy cho ra ít nanômét hơn.
:::

::: hint exr:grt-too-dark
Trước hết, trong mỗi ảnh, hãy chia dải dưới cho dải trên. Rồi chia cho cùng tỉ số ấy của nước thường. Vì mọi dải trên đều bằng nhau nên chúng triệt tiêu.
:::

::: solution exr:grt-too-dark
1. $0{,}0194/0{,}546 = 0{,}0355$. Nhiều nhất 3,6 phần trăm ánh sáng là ánh sáng lạc. Sẽ ít hơn một chút nếu nước vẫn cho lọt một ít màu lục.
2. $-\log_{10} 0{,}0355 = 1{,}45$.
3. Cốc thứ nhất cho $0{,}0212/0{,}546 = 0{,}0388$. Nếu đó là ánh sáng thật, thì gấp đôi lượng màu sẽ để lại $0{,}0388^2 = 0{,}0015$. Chương trình cho 0,0355. Vậy gần như toàn bộ ánh sáng ở cốc thứ nhất đã là ánh sáng lạc, và đúng, nó đủ tối cho phép thử này.
4. Giá trị 37 có phần ánh sáng 0,0185, và 39 có 0,0203. Vậy một bước của giá trị làm kết quả dời đi 0,0017, từ 3,6 xuống 3,4 hoặc lên 3,7 phần trăm. Trong vùng tối, điện thoại đếm bằng những bước thô.
5. Bạn ấy được $38/195 = 0{,}19$, tức 19 phần trăm, và một cái trần ở 0,7. Giá trị không phải là phần ánh sáng. Vì thế đường cong của điện thoại phải đến trước.
:::

::: hint exr:grt-yellow-pair
Trong câu 4, khoảng cách giữa hai mốc sai 0,2 nm trên 3 nm.
:::

::: solution exr:grt-yellow-pair
1. $0{,}124/0{,}012 = 10$ điểm ảnh.
2. $0{,}124/2{,}106 = 0{,}059$, khoảng 6 phần trăm.
3. Khi ấy ở cuối, bức ảnh sẽ dài thừa $37 \times 0{,}059 = 2{,}2$ nm. Nhưng cả bốn vạch đều nằm trong vòng 0,13 nm quanh chỗ của chúng. Vậy độ giãn không thể có trên cả bức ảnh. Nó chỉ ở một chỗ.
4. $0{,}2/3 = 0{,}067$, khoảng 7 phần trăm. Hai mốc nằm gần nhau, mỗi mốc sai một ít, làm đoạn ở giữa chúng giãn ra rất nhiều. Điều này giải thích được cái ta thấy.
5. Chẳng hạn: "Giữa hai mốc gần nhau, một lỗi nhỏ của bàn tay thành một độ giãn lớn. Hãy dùng ít mốc hơn, hoặc vẽ một đường cong trơn qua tất cả. Hai vạch vàng của ngọn đèn sẽ là những mốc tốt." Từ cái tệp, ta không biết được các mốc đã nằm ở đâu. Vậy lí do này hợp, nhưng chưa được chứng minh.
:::

::: hint exr:grt-box-for-the-pair
Bề rộng dải phổ bằng bề rộng khe nhân với $(d/L)\cos^3\theta$. Với 578 nm, $\cos\theta = 0{,}957$.
:::

::: solution exr:grt-box-for-the-pair
1. Đây là dự đoán của bạn. Cuối bài hãy so lại.
2. $L = d\cos^3\theta \times \text{khe}/2{,}106$, và $d\cos^3\theta = 1755$ nm. Với 0,2 mm, chiều dài là 167 mm, và với 0,5 mm là 417 mm.
3. Dài gấp đôi: 333 và 833 mm. Vậy một cái hộp giày với khe 0,2 mm là đủ.
4. $d\cos^3\theta = 1745$ nm, và $1745 \times 0{,}2/0{,}597 = 585$ mm. Một cái hộp dài bằng cánh tay tách được hai vạch của natri.
5. Có ít ánh sáng, vì nó toả rộng ra trên đường đi. Màu vàng nằm cách khe 300 mm, nên hộp phải rộng. Và máy ảnh phải giữ cho cả thang đo lẫn các vạch đều nét ở khoảng cách một mét. Một cái hộp dài như thế còn bị cong.
:::

::: hint exr:grt-derive-roof
$10^{-A}$ không bao giờ nhỏ hơn 0. Với câu 3, hãy viết ánh sáng thành $10^{-A}\left(1 + s(10^{A}-1)\right)$.
:::

::: solution exr:grt-derive-roof
1. $(1-s)10^{-A}$ không bao giờ nhỏ hơn 0, nên ánh sáng không bao giờ nhỏ hơn $s$, và số đọc không bao giờ lớn hơn $-\log_{10}s$.
2. $A = -\log_{10}\dfrac{10^{-A_\text{đọc}} - s}{1-s}$.
3. $(1-s)10^{-A}+s = 10^{-A}\left(1 + s(10^{A}-1)\right)$. Vậy $A_\text{đọc} = A - \log_{10}\left(1+s(10^A-1)\right) \approx A - s(10^A-1)/\ln 10$.
4. $0{,}01 \times 9/2{,}303 = 0{,}039$, vậy là 0,961. Giá trị chính xác là 0,963.
5. Phần hụt được phép là 0,02. Vậy $s = 0{,}02 \times 2{,}303/99 = 0{,}00047$, khoảng 0,05 phần trăm. Đó là một cái máy tốt, và thường là loại có hai cách tử, cái này sau cái kia.
:::

::: hint exr:grt-advert
Dùng quy tắc cho độ dốc với $d = 1000$ nm và $L = 60$ mm. Sin ở 550 nm là 0,55.
:::

::: solution exr:grt-advert
1. $\cos\theta = 0{,}835$, và $(1000/60) \times 0{,}835^3 = 9{,}7$ nm cho một milimét.
2. $0{,}1 \times 9{,}7 = 0{,}97$ nm, khoảng 1 nm.
3. Có. Nó nhỏ hơn từ năm đến mười lần, nếu khe hẹp đúng như dòng chữ nhỏ viết. Một món đồ tốt vẫn có thể có một quảng cáo dở.
4. Trên mỗi vạch có năm điểm. Hai vạch cách nhau 0,4 nm thì cách nhau hai điểm ảnh, vậy mà trong ảnh chúng vẫn là một vạch.
5. Một phổ trong vùng nhìn thấy chỉ có vài dải rộng. Nếu hai chất có các dải bằng nhau, không bề rộng dải phổ nào tách được chúng. Phải tách hai chất ra trước, hoặc hỏi phân tử một câu hỏi khác.
6. Chẳng hạn: Bề rộng dải phổ là bao nhiêu, đo bằng một vạch sắc nét? Ánh sáng lạc là bao nhiêu, và ở bước sóng nào? Thang đo đã được kiểm tra bằng ngọn đèn nào?
:::

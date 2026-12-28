---
title: Bài tập
source: content/A3-instrumental-analysis/04-build-a-spectrometer/exercises.md
source_hash: 33a4f3cf
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Bạn cần bút chì, giấy kẻ ô vuông và máy tính bỏ túi có sin và tang. Mọi bài đều làm trên giấy. Các con số do chúng tôi đặt ra, trừ khi bài có nêu nguồn.

Hãy đoán độ lớn của mỗi câu trả lời trước khi tính.

## Những bước đầu tiên

::: exercise exr:grt-orders-of-a-film {level=1 kind=computation}
Trên bao của một tấm phim, bạn đọc thấy "300 vạch trong 1 mm". Ánh sáng chiếu vuông góc vào nó.

1. Khoảng cách khe là bao nhiêu nanômét?
2. Ánh sáng lục 550 nm rời tấm phim ở góc nào trong bậc một?
3. Mỗi bên có bao nhiêu bậc của ánh sáng lục? Còn của ánh sáng đỏ 700 nm?
4. Ánh sáng trắng đi từ 400 đến 700 nm. Hãy cho thấy bậc một và bậc hai không chồng lên nhau, nhưng bậc hai và bậc ba thì có.
:::

::: exercise exr:grt-longer-box {level=1 kind=computation}
Bạn của bạn dựng một cái hộp có $L = 500$ mm, khe 0,5 mm và tấm phim có 500 khe trong một milimét.

1. Ánh sáng vàng của natri, 589,3 nm, nằm ở vị trí nào?
2. Ở đó một milimét ứng với bao nhiêu nanômét? Hãy đọc vị trí xa thêm 1 mm rồi lấy hiệu.
3. Bề rộng dải phổ là bao nhiêu? So với một cái hộp 300 mm.
4. Ảnh trong cái hộp dài hơn thì tối hơn. Hãy nêu một lí do.
:::

::: exercise exr:grt-band-through-a-slit {level=1 kind=context views=true}
Một cốc nước trong đứng trước một ngọn đèn trắng. Rồi một giọt chất màu rơi vào, và dải của nó chỉ rộng 12 nm.

1. Vẽ ba cách nhìn điều xảy ra. Trái: phổ mà bạn thấy trong hộp, trước và sau. Giữa: cái khe, và các ảnh của khe nằm cạnh nhau trên thang đo. Phải: độ hấp thụ theo bước sóng.
2. Trong hình bên phải, vẽ dải thật và dải mà một bề rộng dải phổ 12 nm cho thấy.
3. Theo quy tắc một phần mười, bạn sẽ yêu cầu bề rộng dải phổ nào?
:::

::: exercise exr:grt-which-is-a-guest {level=1 kind=data}
Một máy không có tấm lọc đọc ngọn đèn của một phòng thí nghiệm từ 400 đến 1100 nm. Nó tìm thấy các vạch ở 436, 546, 578, 812, 872 và 1092 nm.

1. Những vạch nào trong đó có thể là khách từ bậc hai? Hãy tìm vạch gốc của mỗi vị khách.
2. Vạch nào trên 700 nm không phải là khách? Làm sao bạn biết?
3. Một tấm lọc cam chặn mọi ánh sáng dưới 550 nm được đặt vào chùm sáng. Những vạch nào vẫn còn?
4. Bây giờ có người đặt tấm lọc ấy *sau* cách tử, ngay trước đầu dò. Câu trả lời cho câu 3 có khác đi không?
:::

## Hai ý cùng lúc

::: exercise exr:grt-two-films {level=2 kind=context}
**Bạn sẽ trả tiền cho cái gì?** Một cửa hàng có hai tấm phim cùng giá, một tấm có 500 khe trong một milimét và một tấm có 1000. Hộp của bạn dài 300 mm. Thang đo có thể rộng bằng cái hộp, nhiều nhất là 170 mm (@fig:grt-problem-films).

::: figure fig:grt-problem-films {fig=a3-04-problem-two-films width=0.9}
Dùng cho @exr:grt-two-films. Cái hộp với vách dành cho thang đo. Với mỗi tấm phim, các màu rơi xuống đâu?
:::

1. Tính các vị trí của 450, 550 và 650 nm cho cả hai tấm phim.
2. Tính bề rộng dải phổ ở 550 nm với khe 0,5 mm, cho cả hai.
3. Bạn mua tấm phim nào cho một loại màu thực phẩm đỏ có dải từ 450 đến 600 nm? Và tấm nào để thấy cặp vạch vàng của thuỷ ngân trong một phổ vẽ trên giấy, cách nhau 2,1 nm?
4. Thay đổi một thứ khác trong cái hộp, để tấm phim 1000 khe cũng cho thấy ánh sáng đỏ.
:::

::: exercise exr:grt-flat-bottom {level=2 kind=data}
**Cái hộp nào?** Có người đo một chất màu trong nước ở năm độ đậm, luôn ở cùng một bước sóng, và được các điểm của @fig:grt-problem-flat.

::: figure fig:grt-problem-flat {fig=a3-04-problem-flat-bottom width=0.9}
Dùng cho @exr:grt-flat-bottom. Độ hấp thụ mà máy cho thấy, theo số giọt trong một lít.
:::

| Số giọt trong một lít | 5 | 10 | 20 | 40 | 80 |
| --- | --: | --: | --: | --: | --: |
| Độ hấp thụ máy cho thấy | 0,243 | 0,482 | 0,928 | 1,526 | 1,697 |

1. Đó là cái hộp nào trong năm cái hộp: nguồn, mẫu, bộ chọn, đầu dò hay con số?
2. Tỉ phần ánh sáng lạc là bao nhiêu?
3. Một cốc khác có cùng chất màu cho 1,30. Độ hấp thụ thật của nó là bao nhiêu, và có bao nhiêu giọt trong một lít?
4. Bạn có tin một phép sửa như thế với một cốc cho 1,68 không? Trước hết hãy tính giá trị thật ứng với 1,67 và 1,69.
5. Một người bán hàng mời bạn mua một đầu dò có thêm một chữ số. Bạn nói gì?
:::

::: exercise exr:grt-straight-correction {level=2 kind=data}
Lấy bốn sai lệch của @ex:grt-hanoi: −0,04; −0,13; −0,09 và +0,03 nm ở 436, 546, 577 và 579 nm.

1. Vẽ chúng theo bước sóng. Dùng bước lớn cho các sai lệch.
2. Đặt đường thẳng tốt nhất qua bốn điểm, bằng mắt hoặc bằng một chương trình.
3. Sau khi trừ đường thẳng này, các sai lệch còn lớn bao nhiêu? Có tốt hơn một phép dời chung không?
4. Bạn cần bao nhiêu mốc cho một thang đo đi qua cả bốn điểm? Bạn có tin nó trong khoảng từ 440 đến 540 nm không?
:::

::: exercise exr:grt-red-cup {level=2 kind=context views=true}
Một cốc nước đỏ đứng trước một ngọn đèn trắng, và bạn nhìn nó qua cái hộp của mình.

1. Vẽ ba cách nhìn: phổ mà bạn thấy, ánh sáng của ba màu trên đường đi qua nước, và phần ánh sáng theo bước sóng.
2. Bây giờ đèn không trắng mà có màu lam, chỉ phát ánh sáng từ 440 đến 480 nm. Bạn thấy gì? Vẽ lại hình thứ nhất.
3. Một người bạn nói: "Nước đỏ làm cho ánh sáng thành đỏ." Hãy sửa câu ấy.
4. Nước đỏ cho 2 phần trăm đi qua ở màu lục, dù bạn thêm bao nhiêu màu. Vẽ điều này vào hình thứ ba và gọi đúng tên nó.
:::

## Cho một buổi tối

::: exercise exr:grt-derive-scale {level=3 kind=derivation}
Hãy tự tìm quy tắc của thang đo và độ dốc của nó.

1. Vẽ cái hộp và cho thấy $\sin\theta = x/\sqrt{x^2+L^2}$.
2. Cho thấy một milimét của thang đo ứng với

$$ \frac{\mathrm{d}\lambda}{\mathrm{d}x} = \frac{d}{L}\cos^3\theta . $$

3. Tính giá trị ấy cho 450 và cho 650 nm trong một cái hộp 300 mm, rồi so với bảng ở @sec:grt-the-box.
4. Các góc đều nhỏ. Từ đó suy ra gì về $\cos\theta$, và vì sao thang đo gần như thẳng?
5. Giải quy tắc ấy theo $x$. Bạn cần nó khi muốn vẽ thang đo.
:::

::: exercise exr:grt-derive-smallest {level=3 kind=derivation}
Hãy cho thấy $N$ khe được chiếu sáng có thể tách hai bước sóng chênh nhau $\lambda/(mN)$.

1. Với bước sóng $\lambda$, hướng sáng của bậc $m$ có $d\sin\theta = m\lambda$. Hãy đi lệch sang bên một chút, cho đến khi sóng từ khe $N/2+1$ chậm hơn sóng từ khe 1 thêm nửa bước sóng so với trước. Vì sao ở đó tối?
2. Cho thấy hướng tối đầu tiên này có $d\sin\theta' = m\lambda + \lambda/N$.
3. Bước sóng thứ hai $\lambda + \Delta\lambda$ có hướng sáng nằm đúng ở đó. Viết quy tắc cho nó và tìm $\Delta\lambda$.
4. Hai cách tử, mỗi cái có 5000 khe được chiếu sáng. Một cái có 500 vạch trong một milimét, cái kia có 1000. Trong bậc một, cái nào tách vạch tốt hơn? Cái nào rộng hơn? Cái nào trải các màu ra những góc lớn hơn?
5. Trong một cái hộp có khe rộng, hai cách tử ấy *không* tốt như nhau. Vì sao?
:::

::: exercise exr:grt-too-dark {level=3 kind=estimation}
Bạn đặt một cốc có nhiều màu thực phẩm đỏ vào ánh sáng của cái hộp, rồi đặt một cốc có gấp đôi chừng ấy. Trong màu lục, ở 520 nm, chương trình cho các giá trị sau. Bảng có cả các phần ánh sáng, lấy từ đường cong của một chiếc điện thoại.

| Cốc | Dải dưới, giá trị | Dải dưới, phần | Dải trên, giá trị | Dải trên, phần |
| --- | --: | --: | --: | --: |
| nước thường | 195 | 0,546 | 200 | 0,578 |
| nhiều màu | 40 | 0,0212 | 200 | 0,578 |
| gấp đôi chừng ấy | 38 | 0,0194 | 200 | 0,578 |

1. Ước lượng tỉ phần ánh sáng lạc từ dòng cuối.
2. Trần cao bao nhiêu?
3. Cốc đậm thứ nhất đã "đủ tối" chưa? Hãy tính xem cốc thứ hai sẽ cho thấy gì nếu không có ánh sáng lạc và cốc thứ nhất đã nói thật.
4. Điện thoại của bạn chỉ cho các số nguyên. Một bước của giá trị có ý nghĩa gì với câu trả lời cho câu 1?
5. Một bạn chia các giá trị chứ không chia các phần ánh sáng, 38 cho 195. Bạn ấy tìm được ánh sáng lạc bao nhiêu?
:::

::: exercise exr:grt-yellow-pair {level=3 kind=data}
Trong tệp mở, hai vạch vàng của thuỷ ngân cách nhau 2,23 nm, còn giá trị đúng là 2,106 nm (@fig:grt-by-eye). Như thế là thừa 0,12 nm. Hãy tìm lí do. Những người dựng máy viết rằng một bức ảnh phủ khoảng 37 nm, rằng một điểm ảnh là 0,012 nm, và rằng họ đặt các mốc bằng tay, dựa vào các vạch của mặt trời [@phanthanh2025].

1. Hai vạch xa nhau thừa bao nhiêu điểm ảnh?
2. Giữa hai vạch, thang đo bị giãn bao nhiêu phần trăm?
3. Giả sử cả bức ảnh 37 nm bị giãn chừng ấy. Ở cuối bức ảnh, sai lệch sẽ lớn bao nhiêu? So với bốn sai lệch ở @ex:grt-hanoi. Có thể như thế không?
4. Bây giờ giả sử hai mốc cạnh nhau cách nhau 3 nm, và mỗi mốc bị đặt sai 0,1 nm, theo hai phía ngược nhau. Thang đo giữa chúng bị giãn bao nhiêu phần trăm?
5. Bạn sẽ nói gì với những người dựng máy, và điều gì bạn *không* thể biết từ cái tệp?
:::

::: exercise exr:grt-box-for-the-pair {level=3 kind=estimation}
Một cái hộp phải dài bao nhiêu để cho thấy cặp vạch vàng của thuỷ ngân thành hai vạch? Tấm phim có 500 khe trong một milimét.

1. Hãy đoán trước: dài bằng một chiếc giày, một cái bàn hay một căn phòng?
2. Hai ảnh của khe vừa chạm nhau khi bề rộng dải phổ bằng khoảng cách giữa hai vạch, 2,106 nm. Tìm chiều dài cho khe 0,2 mm và cho khe 0,5 mm.
3. Muốn thấy một khoảng tối rộng bằng chính các vạch, bề rộng dải phổ phải bằng một nửa khoảng cách ấy. Bây giờ các hộp dài bao nhiêu?
4. Hai vạch vàng của natri chỉ cách nhau 0,597 nm. Tìm chiều dài cho khe 0,2 mm, khi hai ảnh vừa chạm nhau.
5. Điện thoại của bạn nhìn cả thang đo từ chỗ tấm phim. Điều gì trở nên khó trong một cái hộp dài một mét?
:::

::: exercise exr:grt-derive-roof {level=3 kind=derivation}
Bắt đầu từ @eq:grt-stray.

1. Cho thấy số đọc không bao giờ vượt quá $-\log_{10} s$.
2. Biến đổi phương trình để độ hấp thụ thật đứng riêng một vế.
3. Với tỉ phần $s$ nhỏ, cho thấy số đọc thấp hơn giá trị thật khoảng $s\,(10^{A}-1)/\ln 10$. Dùng $\log_{10}(1+u) \approx u/\ln 10$ với $u$ nhỏ.
4. Tính phần hụt theo cách này cho $s = 0{,}01$ và $A = 1$, rồi so với giá trị chính xác 0,963.
5. $s$ phải nhỏ đến đâu để độ hấp thụ 2 được đọc thấp hơn không quá 1 phần trăm?
:::

::: exercise exr:grt-advert {level=3 kind=context}
Một quảng cáo viết: "Biến điện thoại của bạn thành phòng thí nghiệm! 0,2 nm mỗi điểm ảnh, 48 triệu điểm ảnh. Nhận ra mọi chất." Trong dòng chữ nhỏ bạn đọc thấy: khe 0,1 mm, tấm phim có 1000 vạch trong một milimét, ống dài 60 mm.

1. Tính xem trong cái ống này một milimét ở 550 nm ứng với bao nhiêu nanômét.
2. Bề rộng dải phổ thật ở 550 nm là bao nhiêu?
3. Máy đo phổ đầu tiên trên một chiếc điện thoại cũng có tấm phim 1000 vạch trong một milimét, và nó đạt 5 đến 10 nm [@mcgonigle2018]. Đặt bên cạnh đó, bề rộng dải phổ ở câu 2 có phải là một giá trị tốt không?
4. "0,2 nm mỗi điểm ảnh" có thể là đúng. Vì sao nó vẫn làm người ta hiểu lầm?
5. Hai loại màu thực phẩm đỏ khác nhau có thể có những dải gần như bằng nhau. Bạn nói gì về câu "nhận ra mọi chất"?
6. Viết ba câu hỏi mà bạn sẽ gửi cho người bán.
:::

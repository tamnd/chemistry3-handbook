---
title: Bài tập
source: content/P9-photochemistry/03-the-glow/exercises.md
source_hash: ec70007e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý, hoặc một hình, hoặc những con số của người khác. Ba sao có thể mất một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Mọi ánh sáng ở đây đều ở trên giấy, và không bài nào yêu cầu bạn chiếu sáng thứ gì. Chỗ nào bài không nêu nguồn thì các con số là tự nghĩ ra.

Những con số có ích: một số sóng tính bằng cm⁻¹ là $10^7$ chia cho bước sóng tính bằng nm. Một mol photon có $119\,627\ \mathrm{kJ\,nm/mol}$ chia cho bước sóng, hay 0,011963 kJ/mol cho mỗi cm⁻¹.

## Những bước đầu tiên

::: exercise exr:glo-shift-of-a-dye {level=1 kind=computation}
Một chất màu đỏ nhận ánh sáng tốt nhất ở 550 nm và phát sáng ở 580 nm. Một chất màu cho vùng tử ngoại nhận ánh sáng ở 350 nm và phát sáng ở 380 nm.

1. Tính cả hai độ dịch chuyển Stokes bằng cm⁻¹.
2. Mỗi lần nguội của chất màu đỏ lớn đến đâu, nếu hai lần bằng nhau?
3. Một chất màu thứ ba cũng nhận ánh sáng ở 350 nm, và độ dịch chuyển của nó lớn bằng của chất màu đỏ. Nó phát sáng ở đâu?
:::

::: exercise exr:glo-heat-in-a-mole {level=1 kind=computation}
Chất màu đỏ của bài trước có hiệu suất lượng tử 0,80. Nó nhận một mol photon 550 nm.

1. Bao nhiêu năng lượng đi vào?
2. Bao nhiêu đi ra dưới dạng ánh sáng 580 nm?
3. Bao nhiêu ở lại dưới dạng nhiệt? Hãy chia số ấy thành hai phần: nhiệt của những phân tử phát sáng, và nhiệt của những phân tử không phát sáng.
4. Bao nhiêu nhiệt sẽ ở lại nếu hiệu suất là 1?
:::

::: exercise exr:glo-which-is-the-glow {level=1 kind=context views=true}
**Ba đường vào, ba đường ra.** Hàng trên của @fig:glo-problem-which cho thấy sự hấp thụ của các chất màu A, B và C. Hàng dưới cho thấy ba sự phát sáng theo một thứ tự khác.

1. Sự phát sáng nào thuộc về chất màu nào? Với mỗi cặp, hãy nêu một điều đã quyết định.
2. Đọc $E_{00}$ của mỗi chất màu.
3. Lấy chất màu B và nói về nó theo ba góc nhìn: bạn sẽ *thấy* gì, *phân tử* làm gì, và *các đường cong* cho thấy gì.
:::

::: figure fig:glo-problem-which {fig=p9-03-problem-which-glow width=1}
Cho @exr:glo-which-is-the-glow. Sự hấp thụ và sự phát sáng của ba chất màu tự nghĩ ra, trên cùng một trục số sóng.
:::

::: exercise exr:glo-bright-pen {level=1 kind=context}
**Vệt bút sáng hơn tờ giấy.** Trong một lúc, giấy trắng nhận 100 photon xanh lam và 100 photon lục. Nó hất trả 90 photon mỗi loại. Một vệt bút dạ quang vàng lục bên cạnh nhận 95 trong số các photon xanh lam và biến chúng thành photon lục với hiệu suất 0,80. Trong số photon lục, nó hất trả 90, và trong số photon xanh lam thì không hất trả photon nào.

1. Bao nhiêu photon lục rời vệt bút, và bao nhiêu rời tờ giấy?
2. Vì sao vệt bút trông sáng hơn tờ giấy?
3. Tính tổng cộng, bên nào gửi ra nhiều photon hơn?
4. Trong ánh sáng đỏ, vệt bút trông không sáng hơn tờ giấy. Vì sao?
:::

## Hai ý cùng một lúc

::: exercise exr:glo-find-e00 {level=2 kind=data}
**Nếp gấp của protein màu lục.** @fig:glo-problem-e00 cho thấy cả hai đường cong của EGFP. Chúng là đo được [@fpbasespectra2026].

1. Đọc số sóng của chỗ cắt nhau. $E_{00}$ cho một mol là bao nhiêu?
2. Đọc hai đỉnh. Điểm giữa của chúng ở đâu? Nó cách chỗ cắt nhau bao xa?
3. Bao nhiêu nhiệt ở lại trong lần nguội thứ nhất và bao nhiêu trong lần thứ hai, nếu một phân tử nhận ánh sáng ở đỉnh này và phát sáng ở đỉnh kia?
4. Bạn có gọi đây là một ảnh gương tốt không? Hãy nêu một chỗ khớp và một chỗ không khớp.
:::

::: figure fig:glo-problem-e00 {fig=p9-03-problem-mirror-e00 width=1}
Cho @exr:glo-find-e00. Đường vào và đường ra của EGFP. Mỗi đường cong có điểm cao nhất ở 1.
:::

::: exercise exr:glo-two-dyes-one-yield {level=2 kind=derivation}
**Hiệu suất bằng nhau, vội vã khác nhau.** Chất màu A có $k_\mathrm{f} = 2{,}0\times10^{8}\ \mathrm{s^{-1}}$ và chất màu B có $5{,}0\times10^{7}\ \mathrm{s^{-1}}$. Cả hai có hiệu suất 0,50.

1. Mỗi chất màu kích thích sống bao lâu?
2. Chất nào hấp thụ mạnh hơn, nếu cả hai phát sáng ở cùng một màu? Mạnh hơn khoảng mấy lần?
3. Người ta thêm một thứ vào cả hai bình. Nó mở ra một lối ra mới với $1{,}0\times10^{8}\ \mathrm{s^{-1}}$. Hãy đếm lại các số phận. Bây giờ hai hiệu suất là bao nhiêu?
4. Tìm một công thức cho hiệu suất mới từ hiệu suất cũ $\Phi$, thời gian sống cũ $\tau$ và hằng số tốc độ $k$ của lối mới. Những chất màu nào khó bị quấy rầy?
:::

::: exercise exr:glo-three-lamps {level=2 kind=context views=true}
**Một chất màu, ba cái đèn.** @fig:glo-problem-lamps cho thấy sự hấp thụ của một chất màu. Nó phát sáng ở 500 nm và giữ cả hai quy tắc của @sec:glo-two-ways. Ba cái đèn gửi cùng một số photon vào ba dung dịch loãng, bằng nhau.

1. Vẽ ba sự phát sáng trên một tờ giấy.
2. Mỗi cái đèn để lại bao nhiêu nhiệt cho một mol photon *được nhận* rồi lại đi ra?
3. Bây giờ các đèn có cùng một *công suất* chứ không phải cùng một số photon. Độ cao của ba sự phát sáng là bao nhiêu, nếu cái mạnh nhất là 1?
4. Hãy nói theo ba góc nhìn điều gì giống nhau và điều gì khác nhau với hai cái đèn 300 và 450 nm.
:::

::: figure fig:glo-problem-lamps {fig=p9-03-problem-three-lamps width=1}
Cho @exr:glo-three-lamps. Sự hấp thụ của một chất màu tự nghĩ ra. Ba vạch là ba cái đèn.
:::

::: exercise exr:glo-triangle-band {level=2 kind=computation}
**Một dải làm bằng đường thẳng.** @fig:glo-problem-triangle cho thấy một dải có dạng tam giác. Điểm giữa của nó ở 22 000 cm⁻¹. Chất màu phát sáng ở 19 000 cm⁻¹, và dung dịch của nó có $n = 1{,}33$.

1. Tìm diện tích của tam giác và từ đó tìm tích phân của $\varepsilon/\tilde\nu$. Lấy chỗ của điểm giữa cho cả dải.
2. Tính $k_\mathrm{f}$ và thời gian sống tự nhiên.
3. Người ta đo sự phát sáng, và nó tắt dần với thời gian sống 3,2 ns. Hiệu suất lượng tử là bao nhiêu?
4. Một chất màu thứ hai có cùng tam giác ấy, thấp bằng một nửa và rộng gấp đôi. Kết quả của bạn thay đổi điều gì?
:::

::: figure fig:glo-problem-triangle {fig=p9-03-problem-triangle-band width=0.9}
Cho @exr:glo-triangle-band. Một dải tự nghĩ ra.
:::

::: exercise exr:glo-filter {level=2 kind=estimation}
**Một độ dịch chuyển quan trọng đến đâu?** Một cái máy chiếu một màu vào một protein. Kính lọc trước đầu dò phải chặn ánh sáng này, nên nó chỉ cho qua những gì ở xa hơn về phía đỏ ít nhất 15 nm. Bảng được lập từ các đường cong mở [@fpbasespectra2026].

| Protein | Ánh sáng vào, nm | Độ cao của đường vào | Kính lọc bắt đầu ở, nm | Phần của sự phát sáng đi qua |
| :--- | ---: | ---: | ---: | ---: |
| mVenus | 515 | 1,00 | 530 | 0,70 |
| mVenus | 505 | 0,63 | 520 | 0,91 |
| mVenus | 490 | 0,36 | 505 | 1,00 |
| EGFP | 489 | 1,00 | 504 | 0,81 |
| EGFP | 470 | 0,78 | 485 | 0,99 |
| mTurquoise2 | 435 | 1,00 | 450 | 1,00 |

: Ba protein sau một kính lọc.

1. Bạn sẽ chọn màu nào cho mỗi protein?
2. Độ dịch chuyển nhỏ của mVenus làm mất bao nhiêu, so với mTurquoise2?
3. Một kính lọc kém hơn cần 30 nm. Với mVenus ở 515 nm, nó cho 0,41 của sự phát sáng đi qua. Bây giờ một ánh sáng xanh hơn có đáng không? Bạn cần biết điều gì?
4. Trong một dung dịch đậm đặc, một độ dịch chuyển nhỏ còn có một bất lợi khác. Đó là gì? (@fig:glo-three-proteins giúp bạn.)
:::

::: exercise exr:glo-paint {level=2 kind=context}
**Kiểm tra một câu.** Trên một hộp sơn có ghi: "Sơn này trả lại nhiều ánh sáng hơn ánh sáng rơi vào nó." Trên một bức tường có 100 photon khả kiến và 20 photon tử ngoại rơi vào. Lớp sơn hất trả 92 photon khả kiến. Nó nhận 18 photon tử ngoại và biến chúng thành ánh sáng xanh lam với hiệu suất 0,60.

1. Bao nhiêu photon khả kiến rời bức tường? Câu ấy có đúng với chúng không?
2. Nó có đúng với mọi photon không? Với năng lượng thì sao?
3. Sửa câu ấy bằng một từ.
4. Sơn có còn trắng như thế trong một căn phòng mà đèn không có ánh sáng tử ngoại không?
:::

## Những bài dài hơn

::: exercise exr:glo-twice-one-cooling {level=3 kind=derivation}
**Vì sao là hai lần.** Hai thung lũng là hai parabol với cùng một lò xo. Thung lũng trên cao hơn $E_0$ và dời sang một bên.

1. Gọi $\lambda$ là năng lượng mà phân tử có ở phía trên điểm thấp nhất của thung lũng trên, ngay sau mũi tên đi lên. Chứng tỏ rằng lần nguội thứ hai cũng là $\lambda$.
2. Viết hai mũi tên theo $E_0$ và $\lambda$, và chứng tỏ rằng độ dịch chuyển Stokes là $2\lambda$. (Ở đây mọi năng lượng tính bằng cm⁻¹, và các bậc được bỏ qua.)
3. EGFP có độ dịch chuyển 768 cm⁻¹. Một lần nguội lớn đến đâu, tính bằng cm⁻¹ và bằng kJ/mol?
4. Bây giờ lò xo trên yếu hơn, sao cho hằng số lực chỉ bằng 0,8 lần của lò xo dưới. Hai lần nguội và độ dịch chuyển là bao nhiêu? Điểm giữa của hai mũi tên nằm ở đâu?
5. Hãy nói trong một câu một bảng các độ dịch chuyển Stokes *không* cho bạn biết điều gì.
:::

::: exercise exr:glo-moving-glow {level=3 kind=data}
**Một sự phát sáng biết dời chỗ.** Một chất màu có mũi tên điện tích dài được chiếu bằng một ánh chớp ngắn trong một chất lỏng quay chậm. @fig:glo-problem-moving cho thấy đỉnh của sự phát sáng đứng ở đâu.

| Thời gian sau ánh chớp, ps | 0 | 25 | 50 | 100 | 200 | 400 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Đỉnh của sự phát sáng, cm⁻¹ | 20 500 | 19 123 | 18 288 | 17 474 | 17 064 | 17 001 |

: Các số đo tự nghĩ ra.

1. Sự phát sáng có màu gì lúc đầu và lúc cuối, tính bằng nm?
2. Trong thời gian này, cái gì dời chỗ và cái gì không?
3. Khoảng cách đến giá trị cuối giảm theo cùng một hệ số trong những khoảng thời gian bằng nhau. Tìm thời gian để nó giảm còn 37 phần trăm.
4. Đầu dò chỉ nhìn ánh sáng gần 490 nm. Nó thấy gì? Một đầu dò khác nhìn ở 588 nm thì thấy gì?
5. Chất màu sống 3 ns. Đỉnh của sự phát sáng ở đâu, nếu một cái máy chậm cộng tất cả các photon? Và ở đâu, nếu chất màu chỉ sống 20 ps?
:::

::: figure fig:glo-problem-moving {fig=p9-03-problem-moving-glow width=1}
Cho @exr:glo-moving-glow. Các vòng tròn rỗng là những số đo tự nghĩ ra của bảng.
:::

::: exercise exr:glo-shadow-does-not-fit {level=3 kind=data}
**Cái bóng không khớp với người.** Một dung dịch nhận ánh sáng ở 450, 380 và 300 nm. Sự hấp thụ của nó có các độ cao 1,00; 0,60 và 0,30. Phổ kích thích của nó có các độ cao 1,00; 0,15 và 0,30. Lần nào sự phát sáng cũng có cùng một hình dạng.

1. Với mỗi màu, hãy tính xem một photon được nhận dẫn đến một sự phát sáng tốt đến đâu, so với 450 nm.
2. Đưa ra hai lời giải thích cho giá trị ở 380 nm. Một lời giải thích nói về một loại phân tử, lời kia nói về hai loại.
3. Một trong các lời giải thích của bạn gặp rắc rối với giá trị ở 300 nm. Lời nào, và vì sao?
4. Theo lời giải thích kia: phần nào của sự hấp thụ ở 380 nm thuộc về chất nào?
5. Nêu một thí nghiệm phân xử giữa hai lời ấy.
:::

::: exercise exr:glo-frozen-glass {level=3 kind=context}
**Chỉ sáng khi đông cứng.** Một chất màu có hai vòng phẳng với một liên kết ở giữa. Trong ethanol ở nhiệt độ phòng, hiệu suất của nó là 0,002. Trong ethanol đã đông thành một khối thuỷ tinh trong ở 77 K, hiệu suất là 0,70. $k_\mathrm{f}$ của nó là $2{,}0\times10^{8}\ \mathrm{s^{-1}}$ trong cả hai trường hợp.

1. Trong mỗi trường hợp, chất màu kích thích sống bao lâu?
2. Tổng của mọi lối không có ánh sáng nhanh đến đâu trong mỗi trường hợp?
3. Hãy kể trong năm câu khối thuỷ tinh làm gì. Dùng các từ "xoắn" và "hàng xóm".
4. Đỉnh của sự phát sáng đứng ở 560 nm trong chất lỏng và ở 480 nm trong khối thuỷ tinh. Sự hấp thụ hầu như không dời. Hãy giải thích cả điều này. Có phải cùng một nguyên nhân không?
5. Một người bạn nói: "Trong cái lạnh, mọi thứ đều chậm hơn, nên sự phát sáng cũng chậm hơn, và vì thế nó mạnh hơn." Trong câu này điều gì đúng và điều gì sai?
:::

::: exercise exr:glo-yield-from-lifetime {level=3 kind=estimation}
**Một hiệu suất không cần chất so sánh.** Bạn có sự hấp thụ của một chất màu và một thời gian sống, mà không có chất so sánh và không có máy đếm photon. Dải có $\varepsilon = 80\,000$ L/(mol cm) ở đỉnh tại 20 000 cm⁻¹, và nó rộng 1500 cm⁻¹ ở nửa độ cao. Sự phát sáng ở 19 000 cm⁻¹, dung môi có $n = 1{,}36$, và thời gian sống là 1,2 ns.

1. Ước lượng tích phân của $\varepsilon/\tilde\nu$ bằng một cái hộp.
2. Tính $k_\mathrm{f}$, thời gian sống tự nhiên và hiệu suất.
3. Nói bạn tin mỗi con số đã thay vào đến đâu. Cho một khoảng cho hiệu suất.
4. Với một chất màu khác, chính con đường ấy cho hiệu suất 1,4. Nêu ba lí do có thể có, và nói bạn sẽ thử lí do nào trước.
:::

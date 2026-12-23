---
title: Khi vách đứng thấp xuống
source: content/A1-quantitative-analysis/05-acid-base-titration/03-when-the-cliff-gets-low.md
source_hash: 4715d831
translator: agent:vi-2026-12
reviewed_by: ""
---

Boric acid, $\ce{H3BO3}$, là một acid yếu, và nó dễ tan. Trong bình có 25,00 mL boric acid 0,100 mol/L, phenolphthalein đã có trong đó, và base đang chảy. Đến 2 mL chất lỏng hơi hồng. Đến 5 mL nó hồng thêm một chút. Đến 20 mL nó hồng đến hết mức, và chẳng có gì nhảy vọt cả. Người đứng bên burette không làm gì sai. Phép chuẩn độ này không thể làm được, và bạn đã có thể biết điều đó trước khi rót đầy bình.

## Hai thứ làm vách đứng thấp {#sec:abt-two-things}

@fig:abt-five-strengths có năm acid cùng nồng độ, còn @fig:abt-three-dilutions có một acid mạnh ở ba nồng độ. Hãy so độ cao của các đoạn dốc đứng.

::: figure fig:abt-five-strengths {fig=a1-05-five-strengths width=1}
Năm acid 0,100 mol/L với base 0,100 mol/L: một acid mạnh và bốn acid yếu. Đoạn sau 25 mL giống nhau ở cả năm. Đoạn trước đó cao dần lên theo hằng số của acid. Tính bằng @eq:abt-volume.
:::

Sau chỗ kết thúc, cả năm đường cong chạy chung, vì khi ấy chỉ có phần base thừa là đáng kể. Trước chỗ kết thúc, acid nào cũng giữ pH gần $\mathrm{p}K_\mathrm{a}$ của chính nó. Acid yếu có $\mathrm{p}K_\mathrm{a}$ lớn, nên nó bắt đầu ở trên cao, và còn lại ít chỗ cho một bước nhảy. Vách đứng bị ép từ bên dưới.

::: figure fig:abt-three-dilutions {fig=a1-05-three-dilutions width=1}
Một acid mạnh ở 0,1; 0,01 và 0,001 mol/L, mỗi lần với base cùng nồng độ. Vách đứng mất độ cao ở cả hai đầu.
:::

Khi mọi thứ loãng đi, vách đứng bị ép từ cả hai phía. Phần acid trước chỗ kết thúc làm nước kém acid hơn trước, và phần base thừa sau chỗ kết thúc cũng làm nước kém tính base hơn. Ở giữa là pH 7, và nó không nhúc nhích.

Một vách đứng cao bao nhiêu? Ta cần thống nhất nó bắt đầu và kết thúc ở đâu. Một phép chuẩn độ tốt nên đúng đến một phần nghìn. Vậy ta hãy xem pH khi đã cho 99,9 phần trăm base, rồi xem lại ở 100,1 phần trăm. Khoảng thay đổi giữa hai chỗ ấy là cái mà con mắt hay cái máy nhìn thấy được.

::: example ex:abt-strong-and-thin (Cùng một acid, loãng hơn một trăm lần)
Một acid mạnh, 25,00 mL, với base cùng nồng độ. pH bằng bao nhiêu khi còn 0,1 mL nữa mới đến điểm tương đương, và khi đã quá 0,1 mL?

*Với 0,1 mol/L:* trước điểm ấy, 0,010 mmol $\ce{H3O+}$ còn lại trong 49,9 mL. Đó là $2{,}0 \times 10^{-4}$ mol/L, nên pH là 3,70. Sau điểm ấy, thừa 0,010 mmol $\ce{OH-}$ trong 50,1 mL, và pH là 10,30. Bước nhảy là 6,6 đơn vị.

*Với 0,001 mol/L:* mọi thứ ít đi một trăm lần. pH đi từ 5,70 đến 8,30, tức là 2,6 đơn vị.

Cứ mỗi lần nồng độ giảm mười lần thì mất một đơn vị ở dưới và một đơn vị ở trên. Ở $10^{-4}$ mol/L, cũng hai thể tích ấy cho 6,62 và 7,38, và không chất màu nào thấy được chỗ kết thúc.
:::

## Một con số cho độ cao {#sec:abt-height}

Với một acid yếu, bạn viết được độ cao trong một dòng. Hãy gọi $f$ là phần nhỏ của base còn thiếu, hoặc thừa. Ở đây $f = 0{,}001$.

::: derivation der:abt-height (Độ cao của vách đứng) {lean="none: một ước lượng bằng các quy tắc ngắn, được kiểm tra trong bài bằng đường cong chính xác"}
*Trước chỗ kết thúc*, phần $f$ của acid vẫn còn đó và phần kia là ion. Tỉ số của ion với acid gần bằng $1/f$, nên
$$ \mathrm{pH}_1 = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{1}{f} = \mathrm{p}K_\mathrm{a} + 3 . $$
*Sau chỗ kết thúc*, gọi $c'$ là nồng độ mà chất phân tích sẽ có trong cái bình đã đầy. Khi đó hydroxide thừa có nồng độ $f c'$, và
$$ \mathrm{pH}_2 = 14 + \log_{10}(fc') = 14 + \log_{10}c' - 3 . $$
Hãy lấy hiệu và viết 14 thành $-\log_{10}K_\mathrm{w}$:
$$ \mathrm{pH}_2 - \mathrm{pH}_1 = \log_{10}\frac{K_\mathrm{a}c'}{K_\mathrm{w}} - 6 . $$ {#eq:abt-height}
:::

Với acetic acid trong cái bình của ta, $c' = 0{,}050$ mol/L, vì thể tích đã tăng gấp đôi. Vậy $K_\mathrm{a}c' = 8{,}7 \times 10^{-7}$, logarit là 7,94, và vách đứng cao 1,9 đơn vị. Đường cong chính xác cho 1,95.

Trong phương trình chỉ có một đại lượng: tích $K_\mathrm{a}c'$, đem so với $K_\mathrm{w}$. Một acid yếu hơn mười lần làm mất một đơn vị. Một dung dịch loãng hơn mười lần cũng làm mất một đơn vị. Và ở đây bạn thấy đối thủ là ai. Base phải lấy những proton cuối cùng khỏi chất phân tích, trong khi nước cũng có proton để cho. Nếu acid giữ proton của nó chặt gần bằng nước, thì base không phân biệt được hai bên.

| $\mathrm{p}K_\mathrm{a}$ | Độ cao chính xác trong khoảng ± 0,1 % | @eq:abt-height | Con mắt thấy gì |
| --- | --- | --- | --- |
| 3 | 3,69 | 3,70 | thay đổi đột ngột |
| 5 | 1,72 | 1,70 | thay đổi rõ, nếu đúng chất màu |
| 7 | 0,30 | −0,30 | thay đổi chậm |
| 9 | 0,03 | −2,30 | không gì cả |
| 11 | 0,00 | −4,30 | không gì cả |

Với những acid yếu nhất, ước lượng là số âm, còn độ cao chính xác thì không. Các quy tắc ngắn đã rời khỏi đường cong. Nhưng lời nhắn vẫn thế: khi @eq:abt-height cho một số nhỏ hoặc một số âm thì không có vách đứng nào.

Hãy tự dịch hai đại lượng ấy trong @fig:abt-cliff-builder.

::: figure fig:abt-cliff-builder {fig=a1-05-cliff-builder interactive=cliff-builder width=1}
Vách đứng của một acid do bạn chọn. Trên giấy bạn thấy ba cặp độ mạnh và nồng độ. Trong bản web bạn chọn cả hai, và độ cao trong khoảng ± 0,1 % được ghi bên cạnh đường cong.
:::

## Có làm được không? {#sec:abt-will-it-work}

Bao nhiêu độ cao thì đủ? Điều đó tuỳ vào ai nhìn. Một máy đo pH được đọc cẩn thận dùng được một bước nhảy 0,2 hay 0,3. Một con mắt với chất màu cần nhiều hơn, vì màu của một chất màu phải mất gần hai đơn vị để đi từ bên này sang bên kia (@sec:buf-which-dye). Nhiều sách dùng một ranh giới đơn giản: $K_\mathrm{a}c'$ nên ít nhất là $10^{-8}$. Với tích ấy ta được gì? Đường cong chính xác cho 0,42 đơn vị trong khoảng ± 0,1 phần trăm, dù bạn đạt đến nó bằng một acid yếu với nồng độ lớn hay bằng một acid mạnh hơn với nồng độ nhỏ. Vậy đó là ranh giới cho một cái máy, hoặc cho người bằng lòng với ± 0,3 phần trăm. @fig:abt-will-it-work có cả tấm bản đồ.

::: figure fig:abt-will-it-work {fig=a1-05-will-it-work width=1}
Hằng số và nồng độ trên một bản đồ, với độ cao của vách đứng trong khoảng ± 0,1 % vẽ thành các đường. Góc trên bên trái dùng được chất màu. Giữa đường 2 và đường 0,4 bạn cần một cái máy. Đường 2 không phải là bức tường: giấm nằm gần như ngay trên nó, và một chất màu vẫn dùng được. Trong phần xám, không phép chuẩn độ nào trong nước làm được.
:::

Bây giờ hãy tìm boric acid trên bản đồ của @fig:abt-will-it-work. $\mathrm{p}K_\mathrm{a}$ của nó là 9,24 [@harveyacpka2026], nên $K_\mathrm{a}c' = 2{,}9 \times 10^{-11}$. Nó nằm sâu trong phần xám. Trong khoảng ± 0,1 phần trăm, pH đổi 0,02. Một người đọc pH đến 0,2 đơn vị, mà với một con mắt thế là giỏi, sẽ sai khoảng 2 phần trăm thể tích. Các muối ammonium, có trong nhiều loại phân bón, cũng gặp rắc rối ấy, với $\mathrm{p}K_\mathrm{a} = 9{,}25$.

Vậy mà ngày nào các phòng thí nghiệm cũng chuẩn độ boric acid và ammonium. Bằng cách nào? Không ai dời được vách đứng, nên họ thay đám đông. Có ba mẹo, và Harvey tả cả ba [@harveyac92].

*Làm cho acid mạnh lên.* Mannitol, một sugar alcohol có trong kẹo, gắn vào ion borate. Việc đó kéo proton ra khỏi boric acid, và bây giờ nó cư xử như một acid có $K_\mathrm{a} = 1{,}5 \times 10^{-4}$. Vách đứng của hỗn hợp cao 2,9 đơn vị.

*Xoay ngược câu hỏi.* Ion ammonium là một acid vô vọng, nhưng ammonia, bạn cặp của nó, là một base khá tốt. Một base mạnh đuổi ammonia ra, hơi được hứng vào một bình khác, và ở đó một acid chuẩn độ nó. Lượng protein trong bánh mì và phô mai được tìm ra theo cách này, từ nitrogen của nó.

*Rời khỏi nước.* Đối thủ là nước, vậy hãy lấy một dung môi khó cho proton hơn. Khi đó cái thang dài hơn, và các acid yếu có chỗ để nhảy.

Cả ba đều thuộc về một phòng thí nghiệm với các quy tắc của nó, còn bạn chỉ cần ý tưởng. Trước khi nói một phương pháp là không thể, hãy hỏi mình có thể thay đổi con số nào trong hai con số của nó.

## Đường cong trồng cây chuối {#sec:abt-mirror}

Còn các base thì sao? Một acid mạnh chảy vào ammonia, 25,00 mL với 0,100 mol/L. @fig:abt-mirror cho thấy đường cong này bên cạnh đường cong của acetic acid.

::: figure fig:abt-mirror {fig=a1-05-base-into-acid-acid-into-base width=1}
Acetic acid với một base mạnh, và ammonia với một acid mạnh. Hai hằng số gần bằng nhau, nên đường này gần như là ảnh trong gương của đường kia.
:::

Ion ammonium có $\mathrm{p}K_\mathrm{a} = 9{,}25$, nên hằng số của ammonia khi nó là base là $14{,}00 - 9{,}25 = 4{,}75$. Của acetic acid là 4,76. Nếu bạn lộn ngược hình thì khó mà nói được đâu là đường nào. Điểm tương đương của ammonia ở pH 5,28, về phía acid, vì cùng một lí do như trước: khi ấy bình đầy ion ammonium, và chúng là một acid.

Mọi điều bạn đã học về độ cao đều đúng cho base, với $K_\mathrm{b}$ thay cho $K_\mathrm{a}$. Và có một thứ không bao giờ làm được: một acid yếu với một base yếu. Khi ấy vách đứng bị ép từ dưới lên và từ trên xuống. Vì thế trong mọi phương pháp của chương này, chất chuẩn độ là một acid mạnh hoặc một base mạnh.

::: check chk:abt-will-it-work
@fig:abt-check-will có ba điểm trên bản đồ, A, B và C. Chúng là giấm ở 0,1 mol/L, một muối ammonium ở 0,1 mol/L, và giấm đã pha loãng đến 0,001 mol/L.

1. Điểm nào là chất nào?
2. Với chất nào trong ba chất, bạn sẽ để người ta bắt đầu? Với chất màu hay với máy đo?
3. Một acid có $\mathrm{p}K_\mathrm{a} = 6{,}0$. Cái bình đầy sẽ có $c' = 0{,}02$ mol/L. Hãy tính độ cao của vách đứng bằng @eq:abt-height.
:::

::: figure fig:abt-check-will {fig=a1-05-check-will-it-work width=1}
Cho phần tự kiểm tra. Ba điểm trên bản đồ của @fig:abt-will-it-work.
:::

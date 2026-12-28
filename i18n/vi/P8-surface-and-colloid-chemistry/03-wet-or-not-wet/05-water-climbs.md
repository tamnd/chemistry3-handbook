---
title: Nước leo lên
source: content/P8-surface-and-colloid-chemistry/03-wet-or-not-wet/05-water-climbs.md
source_hash: 234add55
translator: agent:vi-2026-12
reviewed_by: ""
---

Thả một đầu của chiếc khăn khô vào bát nước, và để đầu kia thõng ra ngoài thành bát. Sau một giờ, khăn nhỏ giọt, và bát vơi đi. Nước đã trèo qua thành bát. Không ai bơm nó. Cái gì nâng nước lên, và nước lên cao được bao nhiêu?

## Một mặt cong biết kéo {#sec:wtn-a-curve-that-pulls}

::: figure fig:wtn-tubes-in-water {fig=p8-03-tubes-in-water width=1}
Ba ống thuỷ tinh rộng hẹp khác nhau trong nước. Ống càng hẹp, nước leo càng cao. Bên phải là một ống trong thuỷ ngân, chỉ có trên hình vẽ: chất lỏng này tụt xuống.
:::

Hãy lấy chiếc khăn đơn giản nhất có thể có, một ống thuỷ tinh hẹp cắm trong nước. Nước thấm ướt thuỷ tinh. Vậy mặt nước trong ống không thể phẳng. Ở thành ống nó phải có góc $\theta_\mathrm{c}$, và điều đó uốn nó thành một cái bát lõm. Phía sau một mặt lõm, áp suất thấp hơn trong không khí. (Đó là điều cuối cùng trong phần "Bạn đã sẵn sàng chưa?".) Ở cùng độ cao bên ngoài ống, mặt nước phẳng, và áp suất của nó bằng áp suất của không khí. Vì thế nước bị đẩy vào ống, cho đến khi cột nước bên trong đủ nặng.

::: theorem thm:wtn-rise (Jurin: độ cao trong ống) {lean="none: dựa trên áp suất sau một mặt cong và trên sự cân bằng ở mép"}
Trong một ống tròn hẹp bán kính $r$, **sự dâng mao dẫn** của một chất lỏng là
$$ h = \frac{2\gamma\cos\theta_\mathrm{c}}{\rho g r}. $$ {#eq:wtn-rise}
Nếu $\theta_\mathrm{c}$ lớn hơn 90° thì $h$ âm, và chất lỏng bên trong thấp hơn bên ngoài.
:::

::: proof
Trong ống hẹp, mặt chất lỏng là một phần của quả cầu. Nó gặp thành ống với góc $\theta_\mathrm{c}$, nên quả cầu có bán kính $R = r/\cos\theta_\mathrm{c}$. Áp suất dưới mặt thấp hơn trong không khí (@thm:crv-laplace) một lượng $2\gamma/R = 2\gamma\cos\theta_\mathrm{c}/r$. Cột chất lỏng tạo áp suất $\rho g h$ do trọng lượng. Khi nằm yên, hai số này bằng nhau.
:::

::: figure fig:wtn-why-it-stops {fig=p8-03-why-it-stops width=1}
Vì sao cột nước dừng lại. Ở ngang mặt nước bên ngoài, áp suất trong ống phải bằng áp suất của không khí. Mặt cong bớt đi bao nhiêu thì cột nước thêm vào bấy nhiêu.
:::

"Hẹp" nghĩa là hẹp hơn độ dài mao dẫn của Chương 1, với nước là 2,7 mm. Trong một ống rộng hơn, chỉ vành ngoài của mặt nước bị uốn, còn ở giữa thì phẳng.

::: example ex:wtn-tubes (Bốn cái ống)
Ở 20 °C, nước leo cao bao nhiêu trong những ống thuỷ tinh sạch bán kính 0,5 mm, 50 µm, 10 µm và 0,1 µm? Lấy $\theta_\mathrm{c}=0$.

*Trước hết là một quy tắc.* $h\,r = 2\times0{,}07274/(998{,}2\times9{,}807) = \qty{1.49e-5}{m^2}$. Đó là 14,9 mm nhân 1 mm.

*Các độ cao.* 30 mm, 30 cm, 1,5 m và 149 m.

*Nhìn lại.* Ống còn một phần mười bề rộng thì nước lên cao gấp mười lần. Công thức không biết giới hạn trên nào. Cái ống hẹp nhất ở đây sẽ nâng nước vượt qua một toà tháp.
:::

Cũng chuyện này có thể kể bằng cái giá, và khi đó bạn thấy năng lượng từ đâu ra. Nước leo lên không phải vì nó thích ở trên cao. Mỗi milimét nước leo được biến thuỷ tinh khô thành thuỷ tinh ướt. Phần được là $\gamma\cos\theta_\mathrm{c}$ cho mỗi mét vuông. Cột nước trả tiền cho độ cao của mình bằng phần được này. Trong ống hẹp có nhiều thành ống cho ít nước, nên phần được nâng nước lên xa.

::: figure fig:wtn-rise-against-radius {fig=p8-03-rise-against-radius width=0.95}
Độ cao của nước trong những ống được thấm ướt hoàn toàn, theo bán kính. Cả hai trục đi theo từng bước gấp mười. Các dấu cho biết vài cái lỗ trong tự nhiên nằm ở đâu. Tính từ @eq:wtn-rise ở 20 °C.
:::

::: pitfall pit:wtn-short-tube (Ống ngắn không phải là vòi phun)
Một cái ống có thể nâng nước lên 30 cm, nhưng nó bị cắt còn 10 cm. Nước có trào ra ở đầu trên không? Không. Ở đầu ống, mặt nước bẹt dần cho đến khi nó mang vừa đủ 10 cm. Có một cái máy chạy mãi thì thích thật, nhưng cạnh của ống giữ mép nước lại, như vết xước trong @sec:wtn-what-holds-the-rim. Chiếc khăn nhỏ giọt chỉ vì đầu ngoài của nó thõng xuống *thấp hơn* mặt nước trong bát.
:::

## Cái cây không phải ống hút {#sec:wtn-a-tree-is-no-straw}

Cây linh sam Douglas cao nhất còn sống mà người ta tìm được cao 100 m, và những báo cáo cũ hơn nói đến 127 m [@domec2008]. Nước có tự leo lên đến đó được không?

Trước hết hãy nhìn các ống dẫn. Ở 139 cây cùng một loài, cây chùm ngây, các ống dẫn nước ở gốc thân rộng trung bình 108 µm, còn các ống ở ngọn rộng 64 µm [@echeverria2019]. Hãy đặt bán kính của chúng vào @eq:wtn-rise. Ống rộng nâng nước lên 28 cm, ống hẹp 46 cm. Một cái cây làm việc như ống hút sẽ chỉ cao tới đầu gối bạn.

::: figure fig:wtn-tree-is-no-straw {fig=p8-03-tree-is-no-straw width=1}
Chỗ hẹp nằm ở đâu. Các ống dẫn trong thân cây rộng và đầy nước. Mặt nước chỉ cong ở vách các tế bào của lá, nơi các khe hẹp đi một nghìn lần.
:::

Sai lầm là nhìn vào thân cây. @eq:wtn-rise hỏi bán kính *ở nơi có mặt nước*. Trong một cái cây sống, các ống dẫn đầy nước, và không có mặt nước nào nằm trong đó. Nước kết thúc ở lá, trong vách các tế bào. Những vách này là một tấm nỉ cellulose với những khe mịn đến mức phải đo bằng nanômét. Để giữ một cột nước 100 m, các khe phải hẹp hơn 0,15 µm. Với một vách tế bào thì điều đó dễ.

Vậy chỗ hẹp mang trọng lượng, còn ống rộng mang dòng chảy. Muốn thế thì ống phải rộng, vì dòng chảy trong một ống tăng theo luỹ thừa bốn của bán kính (@eq:vsc-pipe-flow). Tự nhiên đã tách hai công việc ra.

Có một cái giá, và đó là một cái giá lạ. Một cột nước 100 m tạo áp suất 0,98 MPa, gần gấp mười lần áp suất của không khí. Không khí chỉ đẩy nước lên được 10 m. Vậy phần nước ở cao hơn không phải bị đẩy lên. Nó treo. Nó chịu một lực *kéo*, như một sợi dây thừng. Nước chịu được lực kéo, vì các phân tử của nó giữ lấy nhau. Nhưng một bọt không khí nhỏ trong ống sẽ làm cột nước đứt. Với linh sam Douglas, người ta ước lượng rằng ở một độ cao nào đó giữa 99 và 145 m, nước sẽ không lên tới ngọn được nữa [@domec2008].

::: remark
**Làm sao chúng ta biết?** Phần lớn các nhà khoa học về thực vật cho rằng nước trong cây được treo bởi lực kéo từ lá. Ý này có từ những năm 1890. Nó đã bị nghi ngờ, và một phần đến nay vẫn vậy. Một vài phép đo trong cây sống tìm thấy lực kéo nhỏ hơn mức mà độ cao đòi hỏi, và vài tác giả đi tìm những thứ trợ giúp dọc đường [@bentrup2017]. Cả hai phía đều đồng ý về điều mà mục này cần: *các ống dẫn trong thân cây rộng hơn rất nhiều so với mức cần để tự mình nâng nước lên.*
:::

::: check chk:water-climbs
1. Một cái ống nâng nước lên 6 cm. Nó nâng được bao cao một chất lỏng có sức căng bằng một phần ba và khối lượng riêng bằng bốn phần năm của nước, nếu cả hai đều thấm ướt thuỷ tinh hoàn toàn?
2. Nước ở trong một ống bằng chất dẻo có góc tiếp xúc đúng 90°. Nó leo cao bao nhiêu?
3. Trong chiếc khăn có khe rộng và khe hẹp. Ở độ cao 20 cm phía trên bát, khe nào vẫn còn đầy nước?
4. Vì sao cây không chảy nước ra từ mọi lỗ thủng trên vỏ, nếu các ống dẫn của nó đầy nước? Hãy dùng từ "lực kéo".
:::

Bây giờ ta đã biết nước lên cao bao nhiêu. Một cái ống 0,1 µm sẽ nâng nó lên 149 m. Nhưng nếu có một cái ống như thế, bạn sẽ phải đợi rất lâu mới thấy được.

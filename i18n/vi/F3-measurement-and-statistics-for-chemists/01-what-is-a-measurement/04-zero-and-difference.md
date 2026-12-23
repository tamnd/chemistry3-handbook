---
title: Số không và hiệu
source: content/F3-measurement-and-statistics-for-chemists/01-what-is-a-measurement/04-zero-and-difference.md
source_hash: 731e474e
translator: agent:vi-2026-12
reviewed_by: ""
---

Bột không thể nằm ngay trên đĩa cân. Nó cần một cái đựng. Vì thế ai cân bột cũng cân ra số quá lớn, và phải cân lần thứ hai để biết dư bao nhiêu. Nghe thật phiền. Thật ra đó là một trong những mẹo hay nhất của người làm hoá học, vì lần cân thứ hai lấy đi nhiều thứ hơn là chỉ cái đựng.

Một cái cân có thể sai ở đâu? Trước hết là hai điều. Nó có thể hiện một số nào đó khi trên đĩa không có gì. Đó là số không bị sai. Và cứ mỗi gam nó có thể hiện dư một chút, chẳng hạn 1,01 g cho mỗi 1 g. Đó là hệ số bị sai. Cả hai cùng với nhau tạo thành một đường thẳng, như trong @fig:val-offset-and-factor.

::: figure fig:val-offset-and-factor {fig=f3-01-offset-and-factor width=1 interactive=offset-and-factor}
Số hiện của cân theo khối lượng trên đĩa cân. Đường đứt nét là một cái cân không có lỗi. (a) Số không bị sai làm cả đường dời đi, và mọi số hiện đều sai cùng một lượng. (b) Hệ số bị sai làm đường nghiêng đi, và khối lượng lớn sai nhiều hơn khối lượng nhỏ. Cả hai lỗi được vẽ lớn hơn nhiều so với ở một cái cân thật.
:::

::: derivation der:val-offset (Một phép lấy hiệu bỏ đi những gì) {lean="none: chỉ là một phép trừ"}
Gọi $c$ là hệ số và $z$ là số không, tức số hiện khi đĩa cân trống. Khối lượng $m$ cho số hiện $R$
<!-- chb:allow U003 R is the display in grams and z the zero in grams, and the check reads other meanings of the letters -->
$$ R = c\,m + z. $$ {#eq:val-display}

1. Trước hết đặt cái đựng có khối lượng $m_\mathrm{c}$ lên đĩa, và cân hiện $R_1$. Cho bột có khối lượng $m$ vào đó, và cân hiện $R_2$.
2. Viết @eq:val-display cho mỗi lần:
<!-- chb:allow U003 R is the display in grams and z the zero in grams, and the check reads other meanings of the letters -->
$$ R_1 = c\,m_\mathrm{c} + z, \qquad R_2 = c\,(m_\mathrm{c} + m) + z. $$
3. Lấy số hiện thứ hai trừ số hiện thứ nhất. Cái đựng có mặt trong cả hai, và số không cũng vậy:
<!-- chb:allow U003 R is the display in grams and z the zero in grams, and the check reads other meanings of the letters -->
$$ R_2 - R_1 = c\,m. $$ {#eq:val-difference}
:::

Số không đã biến mất, mà bạn chẳng cần biết nó là bao nhiêu. @fig:val-difference-removes-the-zero cho thấy vì sao. Số không nằm trong cả hai số hiện như một đoạn cao bằng nhau, và hiệu chỉ nhìn phần được thêm vào.

::: figure fig:val-difference-removes-the-zero {fig=f3-01-difference-removes-the-zero width=0.85}
Hai số hiện có cùng một số không bị sai 3 g. Nó có trong cả hai, và không có trong hiệu của chúng.
:::

Nút "zero" hay "tare" (trừ bì) trên cân nhà bếp cũng làm đúng như thế. Nó nhớ số hiện của lúc này rồi trừ số ấy khỏi mọi số hiện về sau. Cái tô biến mất, và số không bị sai cũng biến mất theo.

Cây thước mòn cũng cứu được bằng cách này. Đừng bắt đầu ở đầu thước đã mòn. Hãy đặt xấp giấy giữa vạch 10 mm và vạch 22,4 mm rồi trừ. Khi đó số không của thước nằm ở đâu cũng chẳng sao.

## Điều còn ở lại {#sec:val-what-stays}

Hệ số $c$ vẫn còn trong @eq:val-difference. Không phép trừ nào bỏ được nó.

::: example ex:val-factor (Một cái cân hiện dư 1 phần trăm)
Một cái cân có hệ số 1,01 và số không là 3 g. Trên cân có một cái tô 400 g, và bạn thêm 250 g bột mì. Các số hiện là
$$ \qty{1.01}{} \times \qty{400}{g} + \qty{3}{g} = \qty{407}{g}, \qquad \qty{1.01}{} \times \qty{650}{g} + \qty{3}{g} = \qty{659.5}{g}. $$
Hiệu là 252,5 g. Phần 3 g đã biến mất. Bột mì vẫn nặng dư 1 phần trăm, vì $1{,}01 \times \qty{250}{g} = \qty{252.5}{g}$.
:::

Cũng có cách tránh được hệ số, và đó không phải là phép trừ. Nhiều khi bạn không cần chính khối lượng mà cần một phần: trong muối này nước chiếm bao nhiêu? Phòng thí nghiệm cân muối trước và sau khi nung, rồi chia khối lượng này cho khối lượng kia. Cả hai đều có hệ số $c$, và trong thương nó bị triệt tiêu. Một cái cân hiện dư 1 phần trăm vẫn cho đúng phần nước. Vậy trước khi lo về một lỗi của dụng cụ, hãy viết ra bạn sẽ làm gì với số đọc. Tổng và hiệu, tích và thương để lọt qua những lỗi khác nhau. @fig:val-what-stays theo dõi hai lỗi của cái cân trong @ex:val-factor qua cả ba bước.

::: figure fig:val-what-stays {fig=f3-01-what-stays width=1}
Bên trong các con số của @ex:val-factor có gì. Hiệu làm mất số không. Ở bước cuối, ta lấy bớt 100 g trong 250 g bột ra, và số hiện giảm 101 g. Trong thương, 1 phần trăm kia cũng mất. Hai lỗi được vẽ to hơn thật nhiều lần.
:::

| Bạn tính gì | Số không $z$ bị sai | Hệ số $c$ bị sai |
| ---------------------- | ------------------------ | ------------------------ |
| một số hiện | còn lại | còn lại |
| hiệu của hai số hiện | biến mất | còn lại |
| thương của hai hiệu | biến mất | biến mất |

Tất cả những điều này có một điều kiện. Số không và hệ số phải như nhau trong cả hai lần cân.

## Số không biết đi {#sec:val-a-zero-that-walks}

Chúng có như nhau không? Cân nóng dần lên, một luồng gió chạm vào đĩa cân, ai đó mở cửa sổ. Khi đó số không dịch chuyển trong lúc bạn làm việc. Hiện tượng này gọi là [độ trôi]{.idx}. Con số bạn cần là số không ở hai thời điểm khác nhau, và bạn không thấy được số nào khi trên đĩa đang có vật.

Bạn có thể canh chừng nó. Lấy một cái đựng thứ hai mà bạn không bao giờ động đến, gọi là vật đối chứng. Cân nó trước, rồi làm hai lần cân của bạn, rồi cân lại nó. Bản thân nó không thay đổi, nên nếu số hiện của nó thay đổi thì cân đã trôi.

Một tài liệu hướng dẫn của NIST, viện đo lường của Hoa Kì, có một ví dụ như thế [@possolo2015, example E1]. Theo thứ tự các lần cân, các số hiện là:

| Lần cân | 1 | 2 | 3 | 4 |
| ----------- | ----------- | ----------- | ----------- | ----------- |
| Trên đĩa cân | vật đối chứng | cái đựng không | cái đựng có bột | lại vật đối chứng |
| Số hiện, g | 3,428 | 3,436 | 53,768 | 3,476 |

Các con số này được đặt ra cho ví dụ. Có một chỗ chúng không khớp với lời văn của tài liệu, vì ở đó nói trong vật đối chứng có một quả cân 25 g. Thứ ta muốn học ở chúng là cách suy nghĩ.

::: example ex:val-powder (Có bao nhiêu bột?)
Hiệu của hai lần cân ở giữa là
$$ \qty{53.768}{g} - \qty{3.436}{g} = \qty{50.332}{g}. $$
Từ lần cân đầu đến lần cân cuối, vật đối chứng tăng $\qty{3.476}{g} - \qty{3.428}{g} = \qty{0.048}{g}$. Ta làm gì với 48 mg này?

Chỉ phần xuất hiện *giữa lần cân thứ hai và lần cân thứ ba* mới nằm trong hiệu của ta. Phần ấy lớn bao nhiêu? Không ai thấy. @fig:val-three-drifts vẽ ba diễn biến có thể có.

- Cân trôi trước lần cân thứ hai hoặc sau lần cân thứ ba. Khi đó trong hiệu của ta không có gì, và bột có 50,332 g.
- Cân trôi đều, và các lần cân cách đều nhau. Khi đó trong hiệu có một phần ba, tức 16 mg, và bột có 50,316 g.
- Cân chỉ trôi giữa lần thứ hai và lần thứ ba. Khi đó cả 48 mg nằm trong hiệu, và bột có 50,284 g.

Nếu độ trôi chỉ đi lên thì khối lượng nằm giữa 50,284 và 50,332 g. Đó là một khoảng giống như khoảng nằm sau một số hiện, với $d = \qty{0.048}{g}$. Vậy ta lấy chỗ giữa và dùng @eq:val-step:
$$ m = \qty{50.308}{g}, \qquad u = \frac{\qty{0.048}{g}}{\sqrt{12}} = \qty{0.014}{g}. $$
:::

::: figure fig:val-three-drifts {fig=f3-01-three-drifts width=1}
Ba diễn biến của số không, cả ba đều hợp với hai lần cân vật đối chứng. Mũi tên tím là phần độ trôi lọt vào hiệu của lần cân 2 và 3: không có gì, một phần ba, hoặc tất cả.
:::

Tài liệu hướng dẫn trừ đi cả 48 mg và cho 50,284 g. Ví dụ ấy có mặt ở đó để dạy các độ không đảm bảo cộng lại thế nào, và với việc đó thì không sao. Với một thứ bột thật, đó sẽ là hiệu chính lớn nhất có thể có, và ta không thấy lí do nào cho nó trong bốn số hiện. Đừng tin một con số chỉ vì nó được in ở một nơi có uy tín, và điều này đúng cho cả các con số của chúng tôi.

Trong ví dụ còn một điều chưa chắc thứ hai. Bột không nằm trong cái đựng đã được cân lúc chưa có gì, mà trong một cái khác cùng kiểu. Tài liệu nói rằng những cái đựng như thế giống nhau đến 0,005 g mỗi cái. Như vậy là gấp năm lần chữ số cuối của số hiện. Nếu chỉ dùng một cái đựng thì đã không có điều chưa chắc này.

## Kế hoạch cho một hiệu tốt {#sec:val-a-plan-for-a-difference}

Bây giờ hãy đảo ngược câu hỏi. Bạn cân thế nào để số không chẳng còn quan trọng?

- Cân chính cái đựng ấy, lúc chưa có gì rồi lúc có bột.
- Làm hai lần cân liền nhau, để số không có ít thời gian mà trôi.
- Chờ cho đến khi cân đã bật được một lúc, và đóng cửa buồng cân.
- Cân đĩa trống hoặc một vật đối chứng trước và sau. Nếu hai số hiện khớp nhau, bạn có thể ngủ ngon. Nếu không, bạn biết chuyện rắc rối có thể lớn đến đâu.

@fig:val-tare-and-drift cho thấy vì sao thời gian lại quan trọng.

::: figure fig:val-tare-and-drift {fig=f3-01-tare-and-drift width=0.85}
Số hiện mô phỏng của một đĩa cân trống trong mười phút. Nút "tare" được bấm lúc bắt đầu và bấm lại sau sáu phút. Nó bỏ số không của lúc bấm, chứ không bỏ những gì đến sau.
:::

Nút ấy chỉ lấy đi số không của lúc bạn bấm. Trong @sec:the-order-of-the-work, thứ tự các lần cân lấy đi được cả một độ trôi đều.

::: check chk:zero-and-difference
1. Một cái cân hiện 2 g khi trên đĩa không có gì, và một quả táo cho 152 g. Nếu hệ số đúng thì khối lượng của quả táo là bao nhiêu? Bạn sẽ làm gì để chắc về hệ số?
2. Một tinh thể có khối lượng 5,00 g trước khi nung và 3,20 g sau khi nung, trên một cái cân hiện dư 2 phần trăm. Bao nhiêu phần của tinh thể đã bay đi dưới dạng nước? Lỗi của cân có làm thay đổi phần ấy không?
3. Bạn đo nhiệt độ của nước trước và sau một phản ứng bằng cùng một nhiệt kế. Ở đâu nó cũng hiện dư 0,8 °C. Độ tăng nhiệt độ có bị sai không?
4. Một vật đối chứng hiện 12,004 g trước và 12,004 g sau các lần cân của bạn. Bạn có chắc rằng ở giữa số không đã không dịch chuyển?
:::

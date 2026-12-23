---
title: Phần lực hút còn lại
source: content/P1-general-chemistry-the-structure-of-matter/08-pull-and-shield/01-the-pull-that-is-left.md
source_hash: 4815ef7f
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy một nguyên tử natri và tìm electron được giữ lỏng nhất. Chương 7 cho ta địa chỉ của nó: một electron ở 3s, còn mười electron kia nằm sâu hơn, ở 1s, 2s và 2p. Kéo electron ở 3s ra ngoài thì tốn bao nhiêu?

Bạn có thể tính ra hai đáp số trước khi có ai đo. Với nguyên tử chỉ có một electron, Chương 5 có sẵn một công thức. Một hạt nhân có $Z$ proton giữ một electron ở mức $n$ với năng lượng
$$ E = \qty{13.6}{eV} \times \frac{Z^2}{n^2}. $$ {#eq:pul-one-electron}

Đáp số thứ nhất bỏ qua mười electron kia. Khi ấy 11 proton hút một electron có $n = 3$, và cái giá là $13{,}6 \times 121/9 = 183$ eV. Đáp số thứ hai thì nấp sau chúng. Mười electron ở gần hạt nhân có thể triệt tiêu mười proton, nên electron ngoài cùng chỉ thấy một điện tích bằng 1. Ta được $13{,}6 \times 1/9 = 1{,}5$ eV.

Cái giá đo được là 5,14 eV [@kramida2024]. Nó nằm giữa hai đáp số, và gần đáp số thứ hai hơn nhiều. Vậy mười electron kia có che hạt nhân, che khá kĩ nhưng không kín hẳn. @fig:pul-pull-minus-shield cho thấy bản tính sổ của electron này. Có một lực hút lớn và một lực đẩy lớn, và nguyên tử giữ được electron nhờ phần nhỏ còn lại.

::: figure fig:pul-pull-minus-shield {fig=p1-08-pull-minus-shield width=1}
Electron ngoài cùng của natri. Mười một proton hút nó vào, mười electron đẩy nó ra. Các mũi tên được vẽ đúng tỉ lệ, và phần còn lại, 1,8, là con số khớp với cái giá đo được. Các đám mây không vẽ theo tỉ lệ.
:::

## Electron che hạt nhân bằng cách nào? {#sec:pul-how-to-hide}

Electron không chặn lực hút như bức tường chặn gió. Lực hút của các proton đi xuyên qua mọi thứ. Các electron ở trong chỉ góp thêm một lực đẩy của chính chúng, và lực đẩy này làm mất đi một phần lực hút.

Phần bị mất lớn hay nhỏ là tuỳ electron đẩy nằm ở đâu. Hãy hình dung đám mây của nó là một quả cầu gồm nhiều lớp vỏ mỏng lồng vào nhau, giống như củ hành. Với định luật về lực ở Chương 4, ta có hai quy tắc mà Newton đã tìm ra khi nghiên cứu lực hấp dẫn:

- Lớp vỏ nào nằm gần hạt nhân hơn bạn thì đẩy bạn như thể toàn bộ điện tích của nó nằm ở tâm. Nó triệt tiêu trọn phần lực hút ứng với điện tích của nó.
- Lớp vỏ nào nằm xa hơn bạn thì không gây ra gì cả. Phía gần của nó ở sát bạn và đẩy bạn về một bên, phía xa của nó lớn hơn và đẩy bạn về bên kia. Hai lực này bằng nhau chính xác.

Quy tắc thứ hai mới là điều lạ. Hãy đứng bên trong lớp vỏ của @fig:pul-onion-shells, cách một phía xa gấp đôi phía kia, và nhìn về hai phía qua cùng một hình nón hẹp. Ở phía xa, hình nón cắt ra một mảnh rộng gấp đôi và cao gấp đôi. Mảnh ấy có điện tích gấp bốn. Nhưng ở khoảng cách gấp đôi, mỗi phần điện tích chỉ đẩy mạnh bằng một phần tư. Hai mảnh triệt tiêu nhau, và mọi cặp mảnh khác cũng vậy.

::: figure fig:pul-onion-shells {fig=p1-08-onion-shells width=1}
Hai lớp vỏ mang điện âm, vẽ cắt đôi. Ở bên ngoài, electron bị đẩy ra như thể lực đi từ tâm. Ở bên trong, mảnh gần và mảnh xa đẩy mạnh như nhau, ngược chiều nhau.
:::

Vậy một electron chỉ che cho bạn một proton khi nó ở gần hạt nhân hơn bạn. Electron nằm sâu hơn bạn nhiều thì che gần trọn một proton. Electron cùng lớp với bạn có lúc ở gần hơn, có lúc ở xa hơn, hai trường hợp gần như ngang nhau, nên nó che ít hơn nhiều. Electron nằm phía trên bạn không che gì cả.

Sự yếu đi của lực hút do các electron khác gây ra gọi là **hiệu ứng chắn**. Ta kí hiệu $\sigma$ là số proton bị che. Phần còn lại dành cho electron là **điện tích hạt nhân hiệu dụng** $Z_\mathrm{eff}$.

::: model mod:pul-effective-charge (Một electron và phần lực hút còn lại) {lean="none: một mô hình thô về nguyên tử, không phải định lí"}
Mỗi electron trong nguyên tử xử sự gần như thể nó có một hạt nhân cho riêng mình, với điện tích
$$ Z_\mathrm{eff} = Z - \sigma. $$ {#eq:pul-zeff}
Khi ấy năng lượng để kéo nó ra vào khoảng
$$ E_\mathrm{i} \approx \qty{13.6}{eV} \times \frac{Z_\mathrm{eff}^2}{n^2}. $$ {#eq:pul-price}
Các số $Z$ và $\sigma$ đếm proton và không có đơn vị.
:::

Chữ "gần như" là lời nói thật. Các electron luôn chuyển động, và electron nào di chuyển cũng làm thay đổi lực đẩy lên tất cả các electron khác. Mô hình thay cả đám đông ấy bằng một giá trị trung bình không đổi. Bạn sẽ thấy ta tin nó được đến đâu.

## Lực hút không phải là cái bánh {#sec:pul-not-a-cake}

Nhiều người học hình dung khác. Hạt nhân có một lượng lực hút nhất định, và các electron chia nhau lượng ấy. Khi một electron ra đi, những electron còn lại được miếng to hơn.

::: misconception mis:pul-shared-pull (Các electron chia nhau lực hút)
*"Trong $\ce{Na+}$, lực hút của 11 proton chia cho 10 electron, nên mỗi electron được nhiều hơn so với trong Na."* Trong một nghiên cứu với 979 học sinh 16 đến 19 tuổi ở Singapore, một nửa đồng ý với một câu như thế [@taber2007].

Hãy để helium phân xử. Nó có 2 proton và 2 electron. Nếu các electron chia nhau lực hút thì mỗi electron được một proton, giống như electron của hydrogen, và lấy electron thứ nhất tốn 13,6 eV. Nếu chúng không hề ảnh hưởng đến nhau thì mỗi electron chịu cả hai proton, và cái giá là $13{,}6 \times 2^2 = 54{,}4$ eV. Cái giá đo được là 24,6 eV [@kramida2024].

Con số này lớn hơn hẳn giá trị khi chia đều. Vậy mỗi electron chịu trọn lực hút của cả hai proton, và chịu thêm lực đẩy của electron kia. @fig:pul-sharing-is-wrong vẽ ba trường hợp, và @sec:pul-how-to-hide cho biết vì sao có lực đẩy ấy.
:::

::: figure fig:pul-sharing-is-wrong {fig=p1-08-sharing-is-wrong width=1}
Ba phỏng đoán về helium. Mũi tên xanh lam là lực hút của hạt nhân, mũi tên nâu là lực đẩy của electron kia. Chỉ hình ở giữa khớp với cái giá đo được. Các mũi tên của lực đẩy được vẽ dài hơn thực tế để bạn nhìn thấy.
:::

Cách nghĩ sai này có một phần đúng. Sau khi natri mất một electron, mười electron còn lại *đúng là* được giữ chặt hơn. Một electron ở 2p tốn 38,0 eV trong nguyên tử và 47,3 eV trong $\ce{Na+}$ [@kramida2024]. Nhưng không có miếng lực hút nào được đem chia lại. Ở sâu bên trong nguyên tử, lực lên electron ấy hầu như không đổi, vì electron ở 3s nằm bên ngoài và gần như không có tác dụng gì ở đó. Sự khác nhau nằm trên đường đi ra. Trong nguyên tử, electron ra đi phải vượt qua electron ở 3s, và từ đó trở đi electron 3s này cũng che một proton. Trong $\ce{Na+}$ thì không còn ai che proton ấy. Lực hút vẫn mạnh hơn trên đoạn đường còn lại, nên cả chuyến đi tốn hơn. @fig:pul-way-out đi theo electron từ hạt nhân ra ngoài.

::: figure fig:pul-way-out {fig=p1-08-way-out width=1 interactive=way-out}
Điện tích hút một electron 2p của natri trên đường nó đi ra: 11 proton trừ đi mọi electron ở gần hạt nhân hơn nó. Trong phần tô màu, nguyên tử hút yếu hơn ion. Tính từ các đám mây theo quy tắc Slater.
:::

## Con đường thứ nhất: từ cái giá {#sec:pul-first-road}

$Z_\mathrm{eff}$ lớn bao nhiêu? Bạn có thể biến đổi ngược @eq:pul-price để tính nó từ một cái giá đo được:
$$ Z_\mathrm{eff} \approx n\sqrt{\frac{E_\mathrm{i}}{\qty{13.6}{eV}}}. $$ {#eq:pul-road}

::: example ex:pul-sodium-potassium (Natri và kali)
Cái giá là 5,139 eV với electron 3s của natri và 4,341 eV với electron 4s của kali. Lấy 13,606 eV cho hydrogen, ta có
$$ \begin{aligned} \text{Na:}\quad Z_\mathrm{eff} &= 3 \times \sqrt{\frac{\qty{5.139}{}}{\qty{13.606}{}}} = \qty{1.84}{}, \\ \text{K:}\quad Z_\mathrm{eff} &= 4 \times \sqrt{\frac{\qty{4.341}{}}{\qty{13.606}{}}} = \qty{2.26}{}. \end{aligned} $$

Vậy ở kali lực hút còn lại nhiều hơn, đúng như ta nghĩ về một hạt nhân lớn hơn. Nhưng hãy xem phần thêm ấy ít thế nào. Tám proton đến thêm, và tám electron cùng đến theo. Trong tám proton mới, 7,6 proton bị che và chỉ còn lại 0,4.

Đổi lại phần được này là một phần mất. Electron bây giờ ở mức $n = 4$, xa hơn, và @eq:pul-price chia cho $n^2$. Bình phương của điện tích tăng từ 3,40 lên 5,10, tức là gấp 1,50 lần. Bình phương của $n$ tăng từ 9 lên 16, gấp 1,78 lần. Khoảng cách thắng.
:::

Bạn cũng làm được việc này bằng thước trên @fig:pul-price-to-charge. Từ cái giá, hãy đi ngang đến đường cong của đúng mức, rồi đi thẳng xuống điện tích. Hai đường cong còn cho thấy vai trò của mức. Với cùng một điện tích, electron có $n = 4$ luôn rẻ hơn.

::: figure fig:pul-price-to-charge {fig=p1-08-price-to-charge width=0.85}
Cái giá của một electron vẽ thành hai đường cong, mỗi mức một đường. Các đường đứt đi từ cái giá đo được của natri và kali đến phần điện tích còn lại.
:::

Đây là câu trả lời cho câu hỏi ở đầu chương. Hạt nhân kali mạnh hơn, nhưng gần như toàn bộ phần mạnh thêm đều bị che. Electron lại ở xa hơn, và điều đó làm mất nhiều hơn những gì phần lực hút tăng thêm còn sót lại đem đến.

## Vì sao s nằm sâu hơn p {#sec:pul-penetration}

Trong nguyên tử hydrogen, 2s và 2p có cùng năng lượng. Trong nguyên tử lithium thì không. Electron ngoài cùng của nó ở 2s và tốn 5,39 eV. Ánh sáng có thể nâng nó lên 2p, và từ đó chỉ tốn 3,54 eV [@kramida2024]. Ở hydrogen, cả hai đều tốn 3,40 eV. Hạt nhân của lithium không hề biết orbital tên là gì. Vậy sự khác nhau từ đâu ra?

Hãy nhớ lại hai quy tắc về các lớp vỏ. Điều đáng kể là electron ở *bên trong* các electron khác thường xuyên đến mức nào. @fig:pul-penetration so sánh hai đám mây. Phần lớn đám mây 2s nằm xa hơn đám mây 2p. Nhưng 2s có một cái đồi nhỏ thứ hai ở gần hạt nhân, bên trong lớp trong cùng. Ta gặp electron 2s ở đó trong 3,4 phần trăm số lần, còn electron 2p chỉ 0,3 phần trăm. Khi ở đó, nó chịu gần trọn lực hút của hạt nhân.

::: figure fig:pul-penetration {fig=p1-08-penetration width=1}
Khả năng tìm thấy một electron ở khoảng cách $r$ đến hạt nhân, ở 2s và ở 2p. Phần tô màu là lớp trong cùng của lithium, tính đến quả cầu chứa 90 phần trăm của lớp ấy. Tính từ các đám mây của nguyên tử hydrogen.
:::

Vài phần trăm nghe có vẻ ít. Nhưng ở sát hạt nhân, lực hút rất lớn, và những lần ghé vào hiếm hoi ấy đủ tạo ra toàn bộ sự khác nhau. Ta nói electron 2s [xâm nhập]{.idx} vào lớp trong.

Natri cho thấy hiệu ứng ấy qua ba bậc. Nâng electron ngoài cùng của nó lên 3p thì từ đó chỉ còn tốn 3,04 eV. Nâng lên 3d thì chỉ còn 1,52 eV. Một electron có $n = 3$ quay quanh một proton duy nhất thì tốn 1,51 eV. Vậy electron ở 3d thấy mười proton bị mười electron che gần như hoàn hảo. Nó hầu như không bao giờ vào được bên trong. Ở đây, đáp số thứ hai mà bạn tính ở đầu mục đã thành đúng. @fig:pul-sodium-lifted có ba mức ấy.

::: figure fig:pul-sodium-lifted {fig=p1-08-sodium-lifted width=1}
Electron ngoài cùng của natri ở ba orbital có $n = 3$ [@kramida2024]. Các độ cao được vẽ đúng tỉ lệ. Vạch xanh lam là năng lượng mà cả ba sẽ có khi chỉ có một proton.
:::

Bạn đã tận mắt thấy một trong các bậc này. Khi electron rơi từ 3p về 3s, nguyên tử phát ra ánh sáng 2,10 eV. Đó là màu vàng của ngọn lửa có muối, một trong những vạch của Chương 5.

## Con đường thứ hai: từ một quy tắc {#sec:pul-second-road}

Con đường thứ nhất cần một cái giá đã đo. Liệu bạn có ước lượng được $Z_\mathrm{eff}$ chỉ với bảng tuần hoàn trong tay không? Năm 1930, John Slater viết ra vài quy tắc ngắn để làm việc đó. Ông chọn chúng sao cho khớp với các nguyên tử, chứ không suy ra chúng từ một định luật nào. Với một electron trong orbital s hoặc p có số $n$, hãy cộng những phần mà các electron khác che [@newton2023]:

| Electron kia ở | Nó che |
| --- | --- |
| cùng lớp, s hoặc p | 0,35 proton |
| lớp $n - 1$ | 0,85 |
| một lớp sâu hơn nữa | 1,00 |

Giữa hai electron ở 1s, con số là 0,30. Bạn nhận ra hai quy tắc về lớp vỏ trong bảng này: electron kia càng nằm sâu thì che càng nhiều. (Với electron ở 4s, Slater còn thay $n = 4$ bằng 3,7. Ở đây ta bỏ qua điều đó.)

::: example ex:pul-slater (Bốn nguyên tử theo quy tắc Slater)
*Natri*, 2, 8 và 1 electron. Electron ngoài cùng chỉ có một mình trong lớp:
$$ \sigma = 8 \times \qty{0.85}{} + 2 \times \qty{1.00}{} = \qty{8.80}{}, \qquad Z_\mathrm{eff} = 11 - \qty{8.80}{} = \qty{2.20}{}. $$

*Magnesium*, 2, 8 và 2 electron. Có thêm một proton hút, và thêm một electron ở cùng lớp:
$$ \sigma = 1 \times \qty{0.35}{} + \qty{8.80}{} = \qty{9.15}{}, \qquad Z_\mathrm{eff} = 12 - \qty{9.15}{} = \qty{2.85}{}. $$

*Chlorine*, 2, 8 và 7 electron. Cầu thang ở @fig:pul-slater-steps vẽ tổng này:
$$ \sigma = 6 \times \qty{0.35}{} + \qty{8.80}{} = \qty{10.90}{}, \qquad Z_\mathrm{eff} = 17 - \qty{10.90}{} = \qty{6.10}{}. $$

*Kali*, 2, 8, 8 và 1 electron:
$$ \sigma = 8 \times \qty{0.85}{} + 10 \times \qty{1.00}{} = \qty{16.80}{}, \qquad Z_\mathrm{eff} = 19 - \qty{16.80}{} = \qty{2.20}{}. $$
:::

::: figure fig:pul-slater-steps {fig=p1-08-slater-steps width=1}
Phần còn lại cho một electron ngoài cùng của chlorine. Các thanh được vẽ đúng tỉ lệ. Phần lớn nhất bị tám electron ở lớp ngay bên dưới lấy mất, còn sáu electron cùng lớp chỉ lấy 2,10.
:::

Hãy đọc các kết quả như một câu chuyện. Trong một chu kì, từ nguyên tố này sang nguyên tố kế tiếp, có thêm một proton hút với 1, còn electron mới chỉ che 0,35. Vậy mỗi bước còn dư 0,65, và lực hút lên lớp ngoài cùng mạnh dần. Rồi chu kì đầy, và electron kế tiếp mở ra một lớp mới. Mọi electron khác bây giờ đều ở bên dưới nó, và lực hút tụt về 2,20. Hãy tự thử trong @fig:pul-shield-slider, từng bước một từ neon đến natri.

::: figure fig:pul-shield-slider {fig=p1-08-shield-slider width=1 interactive=shield-slider}
Natri và magnesium theo quy tắc Slater. Các số trong hình tròn đếm số electron ở mỗi lớp. Bên dưới, mỗi proton có một ô: ô nâu bị che khỏi electron ngoài cùng, ô xanh lục là phần còn lại. Dải nhạt ở magnesium là 0,35 mà electron thứ hai cùng lớp che mất. Các hình tròn không vẽ theo tỉ lệ.
:::

Bảng của Slater ngắn đến mức chỉ cần vài dòng lệnh. Đây là các dòng ấy trong ngôn ngữ Go:

```go file=examples/P1/slater/main.go region=charge
// charge gives the protons that an outer electron still feels.
func charge(protons int, shells []int) float64 {
    hidden := 0.0
    outer := len(shells) - 1
    for n, e := range shells {
        switch {
        case n == outer && n == 0:
            hidden += 0.30 * float64(e-1) // the two in 1s
        case n == outer:
            hidden += 0.35 * float64(e-1) // no electron hides itself
        case n == outer-1:
            hidden += 0.85 * float64(e)
        default:
            hidden += 1.00 * float64(e)
        }
    }
    return float64(protons) - hidden
}
```

Toàn bộ chương trình nằm trong thư mục `examples/P1/slater` của kho mã nguồn của cuốn sách này. Hãy dùng nó cho một câu hỏi mà tính tay thì hơi lâu. Từ manganese (mangan) sang sắt có thêm một proton, và electron mới vào 3d chứ không vào lớp ngoài cùng. Các lớp của manganese có 2, 8, 13 và 2 electron, của sắt là 2, 8, 14 và 2. Quy tắc cho 3,60 và 3,75. Bước này là 0,15 chứ không phải 0,65, vì một electron ở lớp ngay bên dưới che 0,85 của proton mới. Vậy các electron ngoài cùng của hai kim loại này được giữ chặt gần như nhau.

## Hai con đường, hai con số {#sec:pul-two-roads}

Bây giờ hãy so sánh. Với natri, con đường thứ nhất cho 1,84 và con đường thứ hai cho 2,20. Với chlorine, cái giá 12,97 eV cho 2,93, còn quy tắc cho 6,10. Khác nhau như thế không phải là ít. @fig:pul-two-roads-zeff có tất cả các nguyên tố đến calcium. Ở đầu mỗi chu kì, hai con đường khá khớp nhau, còn ở cuối thì chúng cách nhau xa. Có phải một trong hai con đường sai không?

::: figure fig:pul-two-roads-zeff {fig=p1-08-two-roads-zeff width=1}
Điện tích hiệu dụng của electron ngoài cùng theo hai cách: từ cái giá đo được của electron thứ nhất, và từ quy tắc Slater. Cả hai đều tăng dọc theo chu kì và tụt xuống ở đầu chu kì sau. Chỉ cách thứ nhất cho thấy hai bậc xuống nhỏ.
:::

Chúng trả lời hai câu hỏi khác nhau. Quy tắc cho biết hạt nhân hút electron mạnh đến đâu *khi nó còn sống trong nguyên tử*. Cái giá cho biết bạn phải trả bao nhiêu khi nó *ra đi*. Và khi nó ra đi, các electron khác không ngồi yên.

Hãy lần theo đồng tiền ở chlorine, cùng với @fig:pul-relaxation-bill. Bị một điện tích 6,10 giữ, một electron ngoài cùng sẽ tốn $13{,}6 \times 6{,}10^2/9 = 56$ eV. Nhưng sáu electron kia trong cùng lớp mất đi một người hàng xóm vẫn đẩy chúng. Với mỗi electron này, $Z_\mathrm{eff}$ tăng thêm 0,35, thành 6,45. Vì thế mỗi electron tụt sâu thêm $13{,}6 \times (6{,}45^2 - 6{,}10^2)/9 = 6{,}6$ eV, và nguyên tử nhận lại phần năng lượng này. Hoá đơn là
$$ 56 - 6 \times \qty{6.6}{} = 16\ \text{eV}. $$
Giá trị đo được là 13 eV. Một bộ quy tắc chỉ có ba con số mà lệch chưa đến một phần tư so với thực tế, và nó giải thích được vì sao hai con đường tách ra. Ở natri, lớp ngoài cùng không còn electron nào khác, nên không có electron nào tụt xuống, và hai con đường vẫn đi cùng nhau.

::: figure fig:pul-relaxation-bill {fig=p1-08-relaxation-bill width=1}
Hoá đơn cho electron thứ nhất của chlorine. Khi nó ra đi, sáu người hàng xóm tụt sâu hơn, và mỗi electron trả lại 6,6 eV.
:::

Hãy giữ cả hai, và nói rõ bạn đang dùng số nào. Về kích thước của nguyên tử, mục sau hỏi đám mây bị kéo vào mạnh đến đâu, và ở đó quy tắc Slater dẫn đường tốt hơn. Về năng lượng của electron thứ nhất, hãy dùng ngay cái giá. Sách khác còn in những bảng $Z_\mathrm{eff}$ khác, lấy từ các phép tính lớn hơn. Một con số $Z_\mathrm{eff}$ không kèm cách tính thì chẳng cho bạn biết mấy.

::: check chk:the-pull-that-is-left
1. Bạn của bạn nói: "Các electron ở trong chặn mất lực hút, nên electron ngoài cùng không chịu lực của các proton." Câu này sai ở đâu?
2. Lấy electron thứ nhất của lithium tốn 5,392 eV. Hãy tính $Z_\mathrm{eff}$ từ cái giá này.
3. Hãy tìm $Z_\mathrm{eff}$ cho một electron ngoài cùng của oxygen bằng quy tắc Slater.
4. Từ fluorine sang neon và từ neon sang natri đều thêm một proton. Vì sao phần lực hút còn lại tăng ở bước thứ nhất mà giảm ở bước thứ hai?
5. Trong các electron có $n = 4$ của một nguyên tử, bạn nghĩ electron nào nằm sâu nhất: ở 4s, 4p hay 4d? Hãy nêu lí do bằng một câu.
:::

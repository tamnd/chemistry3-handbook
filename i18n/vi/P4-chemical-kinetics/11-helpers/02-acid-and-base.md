---
title: Acid và base
source: content/P4-chemical-kinetics/11-helpers/02-acid-and-base.md
source_hash: 859a6e6d
translator: agent:vi-2026-12
reviewed_by: ""
---

Chất giúp việc nhỏ nhất là một proton. Nó không có electron nào của riêng mình, và nó đi đến bất kì chỗ nào mà một phân tử có một cặp electron tự do. Ngồi ở đâu thì nó kéo ở đó, và một liên kết gần đấy yếu đi (@sec:pro-pull trong P2). Đối cực của nó, ion hydroxide, lấy một proton đi và để lại một cặp electron biết đẩy. Cả hai đều có thể mở một lối mới. Cả hai đều trở về lúc cuối. Và trong nước, cả hai lúc nào cũng có mặt.

Vậy mỗi phản ứng trong nước có ba lối, không phải một. Và nếu bạn đổi pH, bạn vặn hai trong số các ống cùng một lúc, một cái mở ra và một cái khép lại. Khi đó tốc độ sẽ thế nào? Năm 1907, C. S. Hudson đã có những con số cho một câu trả lời tốt [@hudson1907].

## Thứ đường quay ánh sáng ngày càng ít {#sec:hel-mutarotation}

Hoà tan glucose trong nước. Dường như không có gì xảy ra. Nhưng hãy đặt dung dịch giữa hai kính phân cực, và bạn thấy nó làm quay mặt phẳng của ánh sáng. Dung dịch mới pha quay nhiều. Sau một giờ nó quay ít hơn, và sau vài giờ nó dừng ở khoảng một nửa. *Có cái gì trong thứ nước trong suốt ấy vẫn đang thay đổi.*

Phân tử là một cái vòng, và một trong các nhóm OH của nó có thể chỉ xuống hoặc chỉ lên. Trong tinh thể, nó chỉ xuống ở mọi phân tử. Trong nước, cái vòng mở ra trong chốc lát rồi khép lại, và khi đó nhóm này có thể chỉ về phía nào cũng được. Vậy đây là một phản ứng có điểm cuối ở lưng chừng, $\ce{A <=> B}$, và nó tiến đến điểm cuối với hằng số $k' = k_\mathrm{f} + k_\mathrm{b}$, cả hai chiều cộng lại. Acid làm nó nhanh hơn. Base làm nó nhanh hơn nhiều. Nhưng ánh sáng lúc cuối lần nào cũng như nhau, và @law:hel-same-equilibrium nói rằng phải như thế.

Hudson đo bảy dung dịch, một cái không có gì thêm và sáu cái có acid, rồi lấy sáu dung dịch có một base yếu từ bài báo của Osaka. @fig:hel-rate-against-ph có tất cả.

::: figure fig:hel-rate-against-ph {fig=p4-11-rate-against-ph width=1}
Hằng số tốc độ của sự thay đổi của glucose trong nước ở 25 °C, theo pH. Các điểm đặc: mười ba dung dịch đã đo, của Hudson và của Osaka. Đường liền: @eq:hel-ph-law với ba hằng số của Hudson. Bảng 2 của [@hudson1907], đổi sang logarit tự nhiên.
:::

Một cái thung lũng. Nó phẳng ở dưới, và đi lên ở cả hai bên. Và có một điều lạ: đáy không ở pH 7. Trước khi đọc tiếp, hãy nhìn @fig:hel-rate-against-ph và nói xem điều này có nghĩa gì. Trong hai chất giúp việc, chất nào mạnh hơn?

## Ba lối trong một định luật {#sec:hel-three-ways}

::: law law:hel-ph-law (Tốc độ và pH) {lean="none: một tổng của ba lối, thử ở đây với các điểm của năm 1907"}
Nếu một phản ứng trong nước chạy tự nó, chạy với $\ce{H+}$ và chạy với $\ce{OH-}$, và ba lối không làm phiền nhau, thì
$$ k' = k_0 + k_\mathrm{H}[\mathrm{H^+}] + k_\mathrm{OH}[\mathrm{OH^-}]. $$ {#eq:hel-ph-law}
Các hằng số $k_\mathrm{H}$ và $k_\mathrm{OH}$ thuộc về một phản ứng, một dung môi và một nhiệt độ.
:::

Đây là @eq:hel-ways-add với hai chất giúp việc. Với glucose ở 25 °C, ba hằng số là
$$ k_0 = \qty{0.0221}{min^{-1}}, \qquad k_\mathrm{H} = \qty{0.594}{L/(mol.min)}, \qquad k_\mathrm{OH} = \qty{2.25e4}{L/(mol.min)}. $$

Hãy so sánh hai số sau. *Ion hydroxide là chất giúp việc mạnh gấp gần bốn mươi nghìn lần proton.* Vì thế đáy ở về phía acid. Ở pH 7, số ít ion hydroxide đã làm được nhiều hơn các proton.

@fig:hel-three-constants tháo đường cong ra. Trục tốc độ của nó đi theo luỹ thừa của mười, và khi đó mỗi lối trong ba lối là một đường thẳng. Lối có acid giảm mười lần cho mỗi bước pH. Lối có base tăng mười lần. Lối không có gì thì phẳng. Đường cong đi theo đường cao nhất trong ba đường, và uốn tròn ở các góc.

::: figure fig:hel-three-constants {fig=p4-11-three-constants width=1}
Đường cong là tổng của ba đường. Cánh trái: $k_\mathrm{H}[\mathrm{H^+}]$. Cánh phải: $k_\mathrm{OH}[\mathrm{OH^-}]$. Sàn: $k_0$. Một cánh gặp sàn ở chỗ hai bên bằng nhau, tại pH 1,4 và tại pH 7,8.
:::

Vậy bạn có thể đọc một bức hình như thế trong mười giây. *Có cánh bên trái không?* Thế thì acid giúp. *Có cánh bên phải không?* Thế thì base giúp. *Có một cái sàn phẳng không?* Thế thì phản ứng có một lối không cần cả hai, chỉ với nước. Và một cánh có độ dốc bằng một nói rằng có *một* proton, hoặc một ion hydroxide, ở trong giai đoạn quyết định.

::: example ex:hel-ph-valley (Ba hằng số từ ba điểm)
Bạn có ba dung dịch, và bạn có thể làm bài này trên giấy.

| | $[\mathrm{H^+}]$ hoặc $[\mathrm{OH^-}]$, mol/L | $k'$, 1/min |
| --- | --- | --- |
| 1 | $[\mathrm{H^+}]$ = 0,10 | 0,0815 |
| 2 | $[\mathrm{H^+}]$ = 0,010 | 0,0279 |
| 3 | $[\mathrm{OH^-}] = 5{,}5 \times 10^{-6}$ | 0,147 |

*Lối của acid.* Trong 1 và 2 hầu như không có hydroxide, nên lối của nó bỏ đi được. Hiệu là $0{,}0815 - 0{,}0279 = 0{,}0536$ cho 0,090 mol/L, nên $k_\mathrm{H}$ = 0,0536/0,090 = 0,60 L/(mol min).

*Cái sàn.* Từ điểm 2: $k_0 = 0{,}0279 - 0{,}60 \times 0{,}010 = \qty{0.0219}{min^{-1}}$.

*Lối của base.* Trong 3 hầu như không có acid. Vậy $k_\mathrm{OH} = (0{,}147 - 0{,}0219)/(5{,}5 \times 10^{-6}) = \qty{2.3e4}{L/(mol.min)}$.

*Một phép thử.* Bạn chưa dùng nước tinh khiết. Ở đó $[\mathrm{OH^-}] = 1{,}2 \times 10^{-7}$ mol/L, và định luật nói $0{,}0219 + 2{,}3 \times 10^4 \times 1{,}2 \times 10^{-7} = 0{,}0247$. Giá trị đo được là 0,0244.
:::

Ba điểm cho ba hằng số, và như thế chưa chứng minh được gì. Điểm thứ tư là điểm đầu tiên có thể nói "không". Hudson có mười ba điểm, và công thức của ông lệch khỏi chúng trung bình khoảng 4 phần trăm. Trong @fig:hel-ph-valley, bạn có thể tự tay vặn ba hằng số cho đến khi đường cong gặp các điểm. Bạn sẽ nhận ra một điều có ích: mỗi hằng số có một đoạn riêng của đường cong, và ở các đoạn khác nó không làm gì.

::: figure fig:hel-ph-valley {fig=p4-11-ph-valley width=1 interactive=ph-valley}
Ba hằng số và mười ba điểm. Trên giấy: đường cong tốt nhất, và cũng đường cong ấy khi từng hằng số lớn gấp ba. Trên trang web, bạn đổi các hằng số, và xem các điểm ở cách đường cong bao xa.
:::

## Đáy ở đâu? {#sec:hel-bottom}

Tốc độ thấp nhất ở chỗ cánh đi xuống cao bằng cánh đi lên, tức là khi $k_\mathrm{H}[\mathrm{H^+}] = k_\mathrm{OH}[\mathrm{OH^-}]$. Trong nước, tích $K_\mathrm{w} = [\mathrm{H^+}][\mathrm{OH^-}]$ là cố định. Hãy thay $[\mathrm{OH^-}] = K_\mathrm{w}/[\mathrm{H^+}]$ vào, rồi giải:
$$ [\mathrm{H^+}]_\mathrm{slowest} = \sqrt{\frac{k_\mathrm{OH}K_\mathrm{w}}{k_\mathrm{H}}}. $$ {#eq:hel-bottom}
Chỉ số "slowest" chỉ nơi phản ứng chậm nhất.

Với các con số của Hudson, và với $K_\mathrm{w} = 1{,}4 \times 10^{-14}$ mà ông dùng, đó là $2{,}3 \times 10^{-5}$ mol/L, tức là pH 4,6. Nếu hai chất giúp việc mạnh như nhau thì đó sẽ là pH 7. Cứ một trăm lần chênh nhau giữa chúng thì đáy dời đi một bước.

Và bây giờ là một câu đố đã làm người thời ấy băn khoăn. Nước tinh khiết: 0,0244 mỗi phút. Thêm một chút acid, một phần nghìn mol trong một lít: 0,0226. *Acid đã làm nó chậm hơn!* Đây có phải là một chất phá việc không? Không. Trong nước tinh khiết, các ion hydroxide tuy ít mà vẫn gánh 11 phần trăm của phản ứng. Chút acid ấy lấy chúng đi. Lối mới có acid còn quá mảnh để bù lại. Bạn đã khép một ống và mở một ống khác, và ống thứ nhất rộng hơn.

Điều này có ích cho nhiều thứ khác ngoài đường. Nếu bạn muốn một chất *giữ được lâu* trong nước, bạn tìm cái đáy của thung lũng của nó (@exr:hel-longest-life).

## Proton làm gì ở đó {#sec:hel-proton-first}

Vì sao một proton lại giúp được? Hãy nhìn @fig:hel-proton-first. Trong một ester, nguyên tử carbon của một nhóm $\ce{C=O}$ còn giữ thêm một oxygen, và oxygen này dẫn sang một carbon khác. Nước có thể tách nó ra, nhưng nước là một đối tác yếu, và nguyên tử carbon không kéo nước mạnh lắm. Bây giờ một proton ngồi lên oxygen của $\ce{C=O}$. Oxygen này kéo cặp electron của mình mạnh hơn, carbon trở nên dương hơn, và nước đi vào dễ hơn. Cuối cùng proton rời đi. Nó chỉ là khách.

::: figure fig:hel-proton-first {fig=p4-11-proton-first width=1}
Hai giai đoạn đầu trên lối acid của một ester với nước. Trước hết proton đến, nhanh, và nó cũng có thể đi nhanh như thế. Rồi nước đi vào, và giai đoạn này chậm. Mỗi mũi tên là một cặp electron. Các giai đoạn sau đó nhanh và không được vẽ.
:::

Từ các giai đoạn ấy, bạn có được định luật. Ta viết S cho ester và $\ce{SH+}$ cho ester đã nhận proton. Proton đến rồi đi rất nhanh, nên S và $\ce{SH+}$ luôn ở cân bằng. Với $K_\mathrm{a}$ là hằng số của sự mất proton,
$$ [\mathrm{SH^+}] = \frac{[\mathrm{H^+}][\mathrm{S}]}{K_\mathrm{a}}, \qquad r = k_2[\mathrm{SH^+}] = \frac{k_2}{K_\mathrm{a}}[\mathrm{H^+}][\mathrm{S}]. $$ {#eq:hel-proton-first}
Vậy $k_\mathrm{H} = k_2/K_\mathrm{a}$. Nó có hai phần: bao nhiêu phân tử đang giữ một proton, và những phân tử ấy phản ứng nhanh đến đâu. Rất ít phân tử giữ một proton, chưa đến một phần triệu, nhưng mỗi phân tử ấy nhanh hơn rất nhiều.

Lối có base thì khác. $\ce{OH-}$ không chờ ở oxygen. Chính nó là một đối tác tốt hơn nước, và nó đi thẳng đến carbon.

## Không phải phản ứng nào cũng có hai cánh {#sec:hel-one-arm}

::: figure fig:hel-only-one-arm {fig=p4-11-only-one-arm width=1}
Ba phản ứng, ba dáng. Bên trái: chỉ có cánh của acid, như khi đường mía tách ra. Ở giữa: một cái sàn và một cánh. Bên phải: một ngọn đồi, như ở nhiều enzyme. Vẽ với các hằng số tự đặt ra.
:::

Đường mía trong nước tách ra khi có acid và không làm gì khi có base (@fig:hel-only-one-arm, bên trái). Năm 1889, Arrhenius đã dùng nó cùng với một acid, và bạn đã gặp các con số của ông ở Chương 5 (@fig:war-sugar-of-1889). Bức hình của nó có một cánh và không có cái sàn nào mà ta nhìn thấy được.

Bức hình bên phải lại đi *lên* ở giữa. Đó là một enzyme. Nó cần một trong các nhóm của mình có proton và một nhóm khác không có proton, và chỉ ở khoảng giữa thì cả hai mới đúng như thế. Một ngọn đồi như vậy không phải là tổng của các lối. Nó là một lối có hai cái công tắc.

Ở đây cũng có một cái bẫy. Proton có thể đến từ $\ce{H3O+}$, hoặc đến thẳng từ bất kì acid nào ở gần, chẳng hạn từ acid của dung dịch đệm. Nếu chất đệm cũng giúp thì hai dung dịch có cùng pH mà lượng chất đệm khác nhau sẽ có tốc độ khác nhau. Vậy trước khi đổ cho pH, hãy làm một lần chạy với một nửa chất đệm. Nếu $k'$ giữ nguyên thì mọi chuyện là do pH. Nếu $k'$ thay đổi thì có một lối thứ tư (@exr:hel-general-acid).

::: check chk:acid-and-base
1. Một phản ứng trong nước có $k_0 = \qty{1.0e-6}{s^{-1}}$, $k_\mathrm{H} = \qty{0.010}{L/(mol.s)}$ và $k_\mathrm{OH} = \qty{1.0}{L/(mol.s)}$. $k'$ bằng bao nhiêu ở pH 6, ở pH 4 và ở pH 2? Lấy $K_\mathrm{w} = 1{,}0 \times 10^{-14}$.
2. Cũng với phản ứng ấy: đáy của thung lũng ở đâu?
3. Có người thấy một phản ứng ở pH 5 chậm hơn trong nước tinh khiết và nói "acid là một chất ức chế". Câu chuyện nào khác cũng khớp, và một lần chạy nào nữa sẽ phân xử được?
4. Hãy đọc ba đường cong trong @fig:hel-check-ph-curve. Với mỗi đường: ở đó có những lối nào?
:::

::: figure fig:hel-check-ph-curve {fig=p4-11-check-ph-curve width=1}
Dành cho câu hỏi 4 của phần tự kiểm tra. Ba phản ứng tự đặt ra.
:::

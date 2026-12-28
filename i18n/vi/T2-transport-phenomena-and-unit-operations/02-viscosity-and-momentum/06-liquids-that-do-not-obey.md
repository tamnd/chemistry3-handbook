---
title: Những chất lỏng không nghe lời
source: content/T2-transport-phenomena-and-unit-operations/02-viscosity-and-momentum/06-liquids-that-do-not-obey.md
source_hash: 7b0f6a8e
translator: agent:vi-2026-12
reviewed_by: ""
---

Dốc ngược một chai tương cà. Chẳng có gì ra. Lắc chai, và ra quá nhiều. Chất lỏng này có một độ nhớt không? Là độ nhớt nào?

## Bốn đường cong {#sec:vsc-four-curves}

Hãy đặt từng chất lỏng vào giữa hai tấm phẳng và vẽ ứng suất theo tốc độ cắt. Với nước và si-rô thì đó là đường thẳng qua số không. Loại chất lỏng ấy gọi là chất lỏng *Newton*. Còn có những loại khác (@fig:vsc-four-curves).

::: figure fig:vsc-four-curves {fig=t2-02-four-curves width=1}
Bốn chất lỏng giữa hai tấm phẳng. A: đường thẳng của nước. B: chất lỏng loãng đi khi bị cắt nhanh hơn. C: chất lỏng đặc lại. D: chất lỏng cần một cái đẩy mới bắt đầu chảy. Các đường cong là bịa ra, điều đáng để ý là hình dạng của chúng.
:::

Với những chất lỏng như thế, ta vẫn giữ từ độ nhớt, và nói rõ nó được đo ở tốc độ cắt nào: $\eta = \tau_\mathrm{s}/\dot\gamma$, trong đó $\dot\gamma$ là tốc độ cắt. Trên đồ thị, đó là độ dốc của đường nối số không với điểm ấy, chứ không phải độ dốc của đường cong.

::: definition def:vsc-shear-thinning (Loãng khi trượt) {lean="none: một định nghĩa"}
Một chất lỏng **loãng khi trượt** nếu độ nhớt của nó giảm khi tốc độ cắt tăng. Nếu độ nhớt tăng thì gọi là đặc lại khi trượt.
:::

Đường cong B là loại hay gặp nhất. Sơn, tương cà, kem đánh bông, máu và nhiều dung dịch polymer thuộc loại này. Chất lỏng gồm các phân tử nhỏ thì không, và nước đường cũng không [@wikipediashearthinning2026]. Vì thế bài thực hành của chương này dùng si-rô.

::: figure fig:vsc-long-chains-line-up {fig=t2-02-long-chains-line-up width=1}
Các mạch dài trong chất lỏng. Khi nghỉ, chúng cuộn lại và móc vào nhau. Trong dòng chảy nhanh, chúng rời nhau ra và xếp thành hàng. Hình vẽ, không phải kết quả tính.
:::

Các phân tử làm gì? Những mạch dài nằm rối vào nhau. Dòng chảy chậm phải kéo cả đám rối đi theo. Trong dòng chảy nhanh, các mạch rời nhau ra và xếp hàng theo dòng, nên các lớp trượt qua nhau dễ hơn (@fig:vsc-long-chains-line-up). Khi dòng ngừng, đám rối trở lại.

> **Đọc một luỹ thừa như thế nào.** Nhiều đường cong loại B gần như thẳng khi trên cả hai trục mỗi nấc là gấp mười. Khi ấy $\tau_\mathrm{s} = K\,\dot\gamma^{\,n}$, với hai con số cho mỗi chất lỏng. Với $n = 1$, đó là định luật Newton có $K = \eta$. Với $n = 0{,}5$, tốc độ cắt gấp một trăm lần chỉ cho ứng suất gấp mười, nên độ nhớt nhỏ đi mười lần. Đây là một công thức khớp. Nó sai ở hai đầu, nơi độ nhớt không đổi nữa.

## Đám đông tự khoá lại {#sec:vsc-crowd}

Đường cong C hiếm gặp, nhưng có thể bạn đã từng cầm nó trong tay. Bột ngô trộn với một ít nước chảy từ từ qua kẽ tay. Đập vào nó thì nó cứng như tường.

::: figure fig:vsc-starch-crowd {fig=t2-02-starch-crowd width=1}
Các hạt tinh bột trong nước. Đẩy chậm thì chúng tìm được đường lách qua nhau, ở giữa vẫn có nước. Đẩy nhanh thì chúng kẹt lại thành chuỗi và khoá chặt. Hình vẽ, không phải kết quả tính.
:::

Có nhiều hạt đến mức quanh mỗi hạt hầu như không còn nước. Khi đẩy chậm, nước kịp chảy vào giữa các hạt, và chúng trượt qua nhau. Khi đẩy nhanh, các hạt dồn lại thành chuỗi, như gỗ trôi trên sông hay xe cộ trên phố, và các chuỗi ấy chống đỡ được trong chốc lát [@wikipediadilatant2026]. Rồi cái đẩy hết, và bột lại chảy.

## Chất lỏng cần một cái đẩy để bắt đầu {#sec:vsc-start-stress}

Đường cong D không bắt đầu từ số không. Dưới một ứng suất nào đó thì chẳng có gì chảy cả. Ta gọi nó là *ứng suất khởi đầu* $\tau_0$, còn các sách khác gọi là giới hạn chảy. Trên mức ấy thì chất lỏng chảy:
$$ \tau_\mathrm{s} = \tau_0 + \eta_\mathrm{p}\,\dot\gamma . $$ {#eq:vsc-bingham}
Eugene Bingham viết ra công thức này năm 1916. Kem đánh răng và sốt mayonnaise là như thế [@wikipediabingham2026]. Ông làm việc ở chính phòng thí nghiệm đã đo si-rô của chúng ta. Kem đánh răng nằm trên bàn chải mà không chảy vào trong, vì trọng lượng của nó tạo ra ứng suất nhỏ hơn ứng suất khởi đầu.

Lớp dày đến đâu thì còn bám được trên tường? Bạn đã có công thức rồi. Ở tường, màng có ứng suất $\rho g\delta$. Nếu số ấy nhỏ hơn $\tau_0$ thì màng không chảy chút nào.

::: example ex:vsc-start-stress (Sơn được phép dày đến đâu?)
*Câu hỏi.* Một loại sơn có 1300 kg/m³ và ứng suất khởi đầu 2,0 Pa. Cả hai là số của chúng tôi tự đặt. Dày đến đâu thì nó còn ở yên trên tường thẳng đứng? Màng bắt đầu trượt khi $\rho g\delta = \tau_0$, nên
$$ \delta = \frac{\qty{2.0}{}}{1300\times\qty{9.81}{}}\ \text{m} = \qty{0.16}{mm} . $$

*Nhìn lại.* Chuyện này không liên quan đến độ nhớt. Mỏng hơn mức ấy, sơn không phải là chảy chậm. Nó không chảy.
:::

Vậy sơn tường tốt có hai cái hay. Dưới chổi, tốc độ cắt lớn, và sơn loãng ra, dễ phết. Trên tường nó đặc lại và không chảy giọt [@wikipediashearthinning2026]. Nếu chỉ có @eq:vsc-film-mean thì người thợ sơn ở @fig:vsc-paint-and-runs chẳng bao giờ thắng được.

Hãy nhìn lại cái ống một lần nữa. Ở giữa ống, ứng suất bằng không (@eq:vsc-pipe-stress). Chất lỏng có ứng suất khởi đầu không thể chảy ở đó, nên cả cái lõi đi thành một khối, và chỉ có lớp sát thành bị cắt. Kem đánh răng ra khỏi ống theo cách ấy.

> **Trước khi dùng một độ nhớt, hãy hỏi ba câu.** Ở nhiệt độ nào? Ở tốc độ cắt nào? Và chất lỏng vừa mới bị khuấy xong hay không? Có chất lỏng cần vài phút thì đám rối của nó mới trở lại.

::: check chk:liquids-that-do-not-obey
1. Đường cong B đi qua hai điểm (10, tính bằng 1/s; 20 Pa) và (100, tính bằng 1/s; 60 Pa). Ở mỗi điểm, độ nhớt là bao nhiêu?
2. Với kem bôi tay, bạn muốn đường cong nào của @fig:vsc-four-curves? Còn với dầu nhớt cho ô tô?
3. Một màng kem đánh răng, ứng suất khởi đầu 100 Pa và 1300 kg/m³, bám trên gương. Nó được phép dày bao nhiêu?
4. Có người chỉ đo tương cà trong một dòng chảy duy nhất và được 5 Pa s. Con số này cho bạn biết gì?
:::

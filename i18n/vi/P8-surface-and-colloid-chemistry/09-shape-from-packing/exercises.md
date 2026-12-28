---
title: Bài tập
source: content/P8-surface-and-colloid-chemistry/09-shape-from-packing/exercises.md
source_hash: 292dec8e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Nếu không nói gì khác thì nước ở 25 °C, $k_\mathrm{B}T = 4{,}1\times10^{-21}$ J, một mạch dày 0,21 nm², một cái đuôi mười hai carbon có $v = 0{,}350$ nm³ và $l = 1{,}67$ nm, một lớp kép lipid dày 4 nm và mỗi lipid chiếm 0,65 nm². *Người dẫn đường của chúng ta* là natri dodecyl sulfate. Con số nào không ghi nguồn là số tròn do chúng tôi đặt ra. Mọi chất lỏng ở đây chỉ có trên giấy.

## Những bước đầu

::: exercise exr:pck-three-molecules {level=1 kind=computation views=true}
Trong @fig:pck-problem-three có ba phân tử, cùng các đuôi và diện tích của đầu.

::: figure fig:pck-problem-three {fig=p8-09-problem-three-molecules width=1}
Dùng cho @exr:pck-three-molecules. P có một đuôi 10 carbon, Q có một đuôi 16 carbon, còn R có hai đuôi, mỗi đuôi 14 carbon.
:::

- *(a)* Tính $p$ cho từng phân tử, bằng @eq:pck-tail hoặc bằng @eq:pck-short.
- *(b)* Bạn nghĩ mỗi phân tử cho hình dạng nào?
- *(c)* Bao nhiêu phân tử P lấp đầy một quả cầu tròn?
- *(d)* Diện tích đầu của Q phải tăng đến bao nhiêu thì Q mới tạo thành quả cầu? Cái gì có thể làm nó tăng?
:::

::: exercise exr:pck-smallest-head {level=1 kind=context}
Bạn phải chọn một chất hoạt động bề mặt để có quả cầu, và chỉ có quả cầu.

- *(a)* Cái đầu phải lớn bao nhiêu khi có một đuôi, và lớn bao nhiêu khi có hai đuôi?
- *(b)* Trong hai loại, loại nào dễ tìm hơn? Hãy nghĩ đến cỡ của một nhóm sulfate, một nhóm phosphate hay một phân tử đường.
- *(c)* Một lipid của tường tế bào mất một trong hai đuôi. Phần còn lại thích tạo thành gì, và vì sao nó làm tế bào gặp nguy hiểm?
- *(d)* Vì sao chiều dài của đuôi không có mặt ở đâu trong các câu trả lời của bạn?
:::

::: exercise exr:pck-count-a-bag {level=1 kind=computation}
Một cái túi lipid có bán kính ngoài 100 nm.

- *(a)* Lớp ngoài có bao nhiêu lipid, và lớp trong có bao nhiêu?
- *(b)* Hai lớp chênh nhau bao nhiêu phần trăm? Hãy so với cái túi 50 nm trong @ex:pck-lipids.
- *(c)* Việc uốn cong đã tốn bao nhiêu năng lượng, với $\kappa_\mathrm{b} = 20\,k_\mathrm{B}T$? Bạn có cần bán kính để tính không?
- *(d)* Một lipid nặng 760 g/mol. Một miligam lipid làm được bao nhiêu cái túi như thế?
:::

::: exercise exr:pck-warm-worms {level=1 kind=estimation}
Trong một chất lỏng chứa sợi xà phòng, hai cái chỏm tốn $25\,k_\mathrm{B}T$ ở 25 °C. Hãy coi chính năng lượng ấy là cố định.

- *(a)* Ở 45 °C, cũng năng lượng ấy bằng bao nhiêu $k_\mathrm{B}T$?
- *(b)* Từ 25 đến 45 °C, các sợi ngắn đi, chỉ còn một phần mấy? Còn đến 65 °C?
- *(c)* Một chai dầu gội đứng trong phòng tắm nóng. Chủ của nó nhận thấy điều gì?
- *(d)* Cũng mô hình này nói gì nếu bạn giữ nguyên nhiệt độ và cho thêm nước cho đến khi xà phòng chỉ còn một phần tư?
:::

## Hai ý cùng lúc

::: exercise exr:pck-cone-to-number {level=2 kind=derivation views=true}
Sách thường vẽ một quả cầu thành một vòng khoảng mười hai hình nón. Một hình vẽ như thế ứng với bao nhiêu phân tử?

::: figure fig:pck-problem-ring {fig=p8-09-problem-ring-of-cones width=0.95}
Dùng cho @exr:pck-cone-to-number. Hai vòng hình nón, vẽ như trong sách.
:::

- *(a)* Trong một vòng có $n$ hình nón, mỗi hình nón có góc bao nhiêu?
- *(b)* Một hình nón có góc ở đỉnh $\alpha$ cắt từ quả cầu bán kính $r$ ra một cái chỏm, và cái chỏm có diện tích $2\pi r^2\,(1-\cos\tfrac{\alpha}{2})$. Bao nhiêu cái chỏm như thế phủ kín quả cầu, nếu bạn bỏ qua các khe?
- *(c)* Cho biết con số ấy với hai cái vòng trong hình.
- *(d)* Mọi hình nón này đều với tới giữa quả cầu. Số xếp của chúng là bao nhiêu? Nó có phụ thuộc vào góc không?
- *(e)* Bạn nói gì với một học sinh nghĩ rằng hình nón nhọn nghĩa là $p$ nhỏ?
:::

::: exercise exr:pck-tablet {level=2 kind=data views=true}
Một hạt chất dẫn đường của chúng ta, có 93 phần trăm xà phòng, rơi vào thật nhiều nước ở 70 °C. Sau một phút, nó có nhiều lớp.

::: figure fig:pck-problem-tablet {fig=p8-09-problem-detergent-tablet width=1}
Dùng cho @exr:pck-tablet. Một hạt trong nước, cắt ra. Các lớp chỉ được đánh số.
:::

- *(a)* Lấy bảng ở @sec:pck-map và gọi tên các lớp 1 đến 5 của @fig:pck-problem-tablet, từ trong ra ngoài.
- *(b)* Một trong các lớp cứng hơn hẳn những lớp kia, và nước đi qua nó rất chậm. Hãy đoán xem lớp nào. Vì sao bột giặt vón cục khi đổ vào nước lặng, và vì sao khuấy thì đỡ?
- *(c)* Vẫn hạt ấy rơi vào nước ở 24 °C. Bây giờ thiếu những lớp nào?
- *(d)* Hạt nặng 2,0 g. Phải có bao nhiêu nước đi vào thì cả hạt mới thành một chất lỏng trong?
:::

::: exercise exr:pck-rods-or-sheets {level=2 kind=data}
Hai khối đặc như thạch M và N được pha loãng dần bằng nước, và mỗi lần tia X đo khoảng cách từ que này đến que kia hoặc từ tấm này đến tấm kia. Các con số do chúng tôi đặt ra.

| Phần thể tích | 0,60 | 0,48 | 0,30 | 0,20 |
| ------------------- | ---: | ---: | ---: | ---: |
| M, khoảng cách tính bằng nm | 5,0 | 5,6 | 7,1 | 8,7 |
| N, khoảng cách tính bằng nm | 5,0 | 6,3 | 9,9 | 15,1 |

::: figure fig:pck-problem-spacing {fig=p8-09-problem-rods-or-sheets width=0.95}
Dùng cho @exr:pck-rods-or-sheets. Tám điểm của bảng, trên các trục mà mỗi bước bằng nhau ứng với một số lần như nhau.
:::

- *(a)* Khối nào có tấm phẳng, khối nào có que? Hãy nêu một lí do chỉ cần đến hai cột.
- *(b)* Một tấm dày bao nhiêu?
- *(c)* Một que dày bao nhiêu? Với các que xếp thành tổ ong, khoảng cách từ tâm đến tâm là $d$, phần thể tích là $\varphi = 2\pi r^2/(\sqrt3\,d^2)$.
- *(d)* Vì sao bạn không phân biệt được hai khối chỉ bằng một phép đo ở 0,60?
:::

::: exercise exr:pck-drops-by-weight {level=2 kind=computation}
Một vi nhũ tương dầu trong nước có 10 phần trăm thể tích là dầu và 0,20 mol chất hoạt động bề mặt trong một lít. Mỗi phân tử chất hoạt động bề mặt chiếm 0,60 nm² ở màng. Tất cả đều ngồi ở đó.

- *(a)* Bán kính của các giọt là bao nhiêu?
- *(b)* Trong một lít có bao nhiêu giọt?
- *(c)* Diện tích của màng trong một lít là bao nhiêu? Hãy so với một sân bóng đá, 7100 m².
- *(d)* Diện tích này tốn bao nhiêu ở 0,01 mN/m, và bao nhiêu ở 5 mN/m?
- *(e)* Bạn cần những giọt to gấp đôi. Hãy nêu hai cách.
:::

::: exercise exr:pck-two-heads {level=2 kind=context}
Một chất hoạt động bề mặt có đầu mang dấu trừ và một đuôi, và trong nước $p = 0{,}30$. Một chất khác có đầu mang dấu cộng và một đuôi, và $p = 0{,}32$. Mỗi chất tạo thành những quả cầu nhỏ. Trộn với lượng bằng nhau, trong dung dịch loãng, chúng có thể tạo thành tấm phẳng và túi.

- *(a)* Điều này có mâu thuẫn với câu "hỗn hợp nằm giữa các phần của nó" không? Đại lượng nào không nằm ở giữa?
- *(b)* Diện tích trung bình của một cái đầu phải giảm xuống bao nhiêu để có $p = 0{,}60$?
- *(c)* Khi dấu cộng và dấu trừ gặp nhau, có thứ rời khỏi màng và đi vào nước. Đó là gì, và vì sao nó giúp được việc này?
- *(d)* Khi có nhiều hơn nữa cả hai chất, thường có một chất rắn lắng xuống. Quy tắc nào của Chương 8 đã cho bạn đoán trước điều này?
:::

::: exercise exr:pck-five-hundred-percent {level=2 kind=context}
Một quảng cáo viết: "Túi nanô bằng lipid. Vitamin của chúng tôi đến nơi tốt hơn 500 phần trăm."

- *(a)* Trước hết bạn phải hỏi câu gì về chữ *tốt hơn*?
- *(b)* "Tốt hơn 500 phần trăm" so với cái gì? Hãy viết ra hai phép tính khác nhau, một của người viết trung thực và một của người viết kém trung thực hơn.
- *(c)* Một bức ảnh cho thấy một cái túi tròn cỡ 100 nm. Bức ảnh như thế chứng minh điều gì, và không chứng minh điều gì?
- *(d)* Thí nghiệm nào sẽ thuyết phục được bạn? Hãy mô tả các nhóm mà bạn sẽ so sánh, không mô tả sản phẩm.
- *(e)* Trong chương này, bạn dùng được điều gì để xét lời quảng cáo, và điều gì nằm ngoài chương?
:::

## Một buổi tối dài

::: exercise exr:pck-worm-length {level=3 kind=derivation}
Một sợi dài bao nhiêu? Gọi $X_N$ là phần của các *que có $N$ phân tử xà phòng* trong tất cả các phân tử của dung dịch, vậy số xà phòng trong đó là $N X_N$. Một que có $N$ thành viên có năng lượng $N\varepsilon + E$, với $\varepsilon$ cho mỗi chỗ ở phần giữa và $E$ cho hai cái chỏm của nó.

- *(a)* Định luật tác dụng khối lượng cho $X_N = X_1^N\,\mathrm{e}^{-(\ldots)}$. Hãy chứng tỏ rằng có thể viết $X_N = \mathrm{e}^{-E/k_\mathrm{B}T}\,s^N$ với cùng một số $s$ cho mọi $N$. Trong $s$ có gì?
- *(b)* Vì sao $s$ phải nhỏ hơn một?
- *(c)* Cộng tất cả xà phòng lại, với $\sum N s^N = s/(1-s)^2$. $1-s$ thành gì khi có nhiều xà phòng trong những que dài?
- *(d)* Hãy chứng tỏ rằng số trung bình, $\sum N X_N/\sum X_N$, là $1/(1-s)$. Bây giờ bạn có @eq:pck-worm.
- *(e)* Tính theo số que, chiều dài nào hay gặp nhất? Có một chiều dài được ưa thích, như con số sáu mươi của quả cầu, không?
:::

::: exercise exr:pck-worm-bites-tail {level=3 kind=derivation}
Một sợi có thể bỏ cả hai đầu của mình bằng cách khép lại thành một cái vòng.

::: figure fig:pck-problem-ring-of-a-worm {fig=p8-09-problem-worm-closes width=1}
Dùng cho @exr:pck-worm-bites-tail. Một que dài $L$ có hai cái chỏm, và cũng que ấy khép lại thành vòng.
:::

Một cái que chống lại việc bị uốn. Một đoạn dài $\mathrm{d}L$ có độ cong $1/r$ tốn $\tfrac12\,k_\mathrm{B}T\,(P/r^2)\,\mathrm{d}L$. Chiều dài $P$ cho biết một sợi chạy thẳng được bao xa.

- *(a)* Uốn cả cái que thành một cái vòng thì tốn bao nhiêu? Hãy chứng tỏ rằng đó là $2\pi^2 k_\mathrm{B}T\,P/L$.
- *(b)* Hai cái chỏm tốn $E$. Từ chiều dài nào trở đi thì cái vòng có ít năng lượng hơn?
- *(c)* Hãy thay $P = 20$ nm và $E = 20\,k_\mathrm{B}T$. Kết quả có còn là một cái que mà bạn được phép gọi là mảnh không?
- *(d)* Hãy so với cái túi. Giá của việc khép lại phụ thuộc vào kích thước thế nào ở đây, và thế nào ở đó?
- *(e)* Theo phép đếm của bạn, gần như mọi sợi dài phải là vòng. Trong một chất lỏng có nhiều xà phòng thì ít có vòng. Phép tính năng lượng đã bỏ quên điều gì?
:::

::: exercise exr:pck-water-inside {level=3 kind=derivation}
$p > 1$ nghĩa là gì? Hãy lấy một quả cầu *nước* bán kính $r$ ở trong dầu. Các đầu nhìn vào trong, còn các đuôi dài $l$ vươn ra ngoài vào dầu.

::: figure fig:pck-problem-water-inside {fig=p8-09-problem-water-inside width=0.95}
Dùng cho @exr:pck-water-inside. Một giọt nước cùng lớp áo của nó, cắt ra.
:::

- *(a)* Tính thể tích của lớp áo gồm các đuôi và diện tích mặt ngoài của quả cầu nước, rồi từ hai thứ ấy chứng tỏ
$$ p = 1 + \frac{l}{r} + \frac{l^2}{3r^2} . $$
- *(b)* Còn lại gì khi quả cầu cứ to mãi ra?
- *(c)* Một chất hoạt động bề mặt có $p = 1{,}30$ và $l = 1{,}67$ nm. Giọt nước của nó to bao nhiêu?
- *(d)* Đổi một dấu, bạn có lớp ngoài của một cái túi, với $r$ tính đến các đầu ở ngoài. Hãy tính $p$ cho cả hai lớp của một cái túi có bán kính ngoài 50 nm và mỗi lớp dày 2 nm.
- *(e)* Điều này nói gì về một hỗn hợp hai lipid trong một cái túi nhỏ?
:::

::: exercise exr:pck-room-in-a-honeycomb {level=3 kind=derivation}
Những cái que tròn bằng nhau nằm cạnh nhau.

::: figure fig:pck-problem-honeycomb {fig=p8-09-problem-honeycomb-cell width=0.9}
Dùng cho @exr:pck-room-in-a-honeycomb. Các que nhìn từ đầu que, và cái ô thuộc về một que.
:::

- *(a)* Hãy chứng tỏ rằng cái ô có diện tích $\tfrac{\sqrt3}{2}d^2$ nếu các que cách nhau $d$.
- *(b)* Bao nhiêu phần được lấp đầy khi các que chạm nhau? Còn khi chúng nằm theo hình vuông mà không theo tổ ong?
- *(c)* Người dẫn đường của chúng ta có các que 1,67 nm với một lớp đầu bên ngoài, tổng cộng 2,0 nm. Chúng cách nhau bao xa khi chiếm phần 0,50? Ở chỗ hẹp nhất, giữa hai que có bao nhiêu nước?
- *(d)* Trên bản đồ, ở 70 °C tổ ong kết thúc ở 63 phần trăm khối lượng chứ không phải ở 91. Hãy nêu hai lí do.
:::

::: exercise exr:pck-time-to-forget {level=3 kind=data}
Một cú giật kéo giãn một chất lỏng chứa sợi xà phòng rồi giữ nó ở đó. Một cái máy theo dõi sức kéo mất dần thế nào. Các điểm do chúng tôi đặt ra.

| Thời gian, s | 0,05 | 0,2 | 0,4 | 0,6 | 0,8 | 1,2 |
| ------- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sức kéo chia cho độ giãn, Pa | 71 | 49 | 29 | 18 | 11 | 4,0 |

::: figure fig:pck-problem-forget {fig=p8-09-problem-time-to-forget width=0.95}
Dùng cho @exr:pck-time-to-forget. Các điểm, trên trục đứng mà mỗi bước bằng nhau ứng với một số lần như nhau.
:::

- *(a)* Các điểm trong hình có nằm trên một đường thẳng không? Điều này nói gì về số các khoảng thời gian có trong chất lỏng?
- *(b)* Hãy đọc $G$ và $\tau$.
- *(c)* Chất lỏng nhớt đến đâu khi nó chảy chậm?
- *(d)* Mắt lưới rộng khoảng $\xi = (k_\mathrm{B}T/G)^{1/3}$. Ở đây nó rộng bao nhiêu? Hãy so với bề dày của một sợi.
- *(e)* Khi có nhiều muối hơn, $G$ giữ nguyên còn $\tau$ giảm xuống một phần năm. Trong tấm lưới, cái gì đã thay đổi và cái gì thì không?
:::

::: exercise exr:pck-whose-map {level=3 kind=data views=true}
Ba tấm bản đồ đã mất tên (@fig:pck-problem-whose-map). Chúng thuộc về ba loại xà phòng trong bảng ở @sec:pck-two-tails-map: một đuôi 12 carbon, một đuôi 16 carbon, và hai đuôi 12 carbon.

::: figure fig:pck-problem-whose-map {fig=p8-09-problem-whose-map width=1}
Dùng cho @exr:pck-whose-map. Vẽ lại từ một tệp mở [@phdat2025]. Chỉ có bốn loại vùng được đánh dấu.
:::

- *(a)* Bản đồ nào thuộc về loại xà phòng nào? Hãy nêu hai lí do cho mỗi bản đồ.
- *(b)* Trên bản đồ nào không có tổ ong ở bất cứ nhiệt độ nào? Phân tử có liên quan gì đến điều đó?
- *(c)* Dưới nhiệt độ nào thì mỗi loại trong hai loại kia không dùng để giặt rửa được?
- *(d)* Tổ ong của loại đuôi dài hơn bắt đầu ở phần xà phòng nhỏ hơn. Số xếp không biết đến chiều dài của đuôi. Vậy điều gì khác có thể đứng sau chuyện này?
:::

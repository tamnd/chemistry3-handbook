---
title: Nhiều hạt nhỏ hay ít hạt lớn
source: content/T2-transport-phenomena-and-unit-operations/11-crystals-filters-and-dryers/01-many-small-or-few-large.md
source_hash: e41421f0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một viên đường phèn và một thìa đường bột có thể nặng như nhau. Bên này là một tinh thể duy nhất, to bằng ngón tay cái. Bên kia là vài triệu tinh thể. Nhà máy phải giao đúng thứ khách đặt, mà cho mọi tinh thể nó chỉ có một nguồn đường. Vậy nó đặt cỡ hạt bằng cách nào?

## Một nguồn, hai cách tiêu {#sec:scd-one-supply}

Hãy lấy một dung dịch trong suốt đang giữ quá nhiều. Mỗi phân tử rời khỏi nó có hai ngả để đi. Nó có thể nhập vào một tinh thể đã có. Đó là *lớn lên*. Hoặc nó góp phần mở đầu một tinh thể mới. Đó là *ra đời*, và A1 đã kể việc ấy khó thế nào (@sec:grv-seeds).

::: figure fig:scd-birth-and-growth {fig=t2-11-birth-and-growth width=1}
Cùng 60 hạt nhỏ của chất rắn, vẽ hai lần. Bên trái, ba tinh thể khởi đầu và chia nhau nguồn ấy. Bên phải, mười lăm tinh thể khởi đầu. Các con số được chọn cho hình vẽ.
:::

Hai ngả cùng ăn từ một mâm cơm (@fig:scd-birth-and-growth). Tinh thể mới lấy phần nào thì tinh thể cũ mất phần ấy. Vì thế, cỡ hạt lúc cuối phụ thuộc vào chuyện *có bao nhiêu tinh thể khởi đầu*.

Còn bao nhiêu tinh thể khởi đầu thì lại tuỳ dung dịch vượt giới hạn của nó bao xa. Sự lớn lên đáp lại từ tốn. Dung dịch vượt giới hạn xa gấp đôi thì tinh thể lớn nhanh khoảng gấp đôi. Sự ra đời thì đáp lại bằng một cú nhảy: rất lâu chẳng có gì, rồi bỗng có cả một đám đông.

::: figure fig:scd-growth-and-birth-curves {fig=t2-11-growth-and-birth-curves width=1}
Một mô hình của hai tốc độ. Bên trái đường nét gạch, tinh thể đã có thì lớn lên, và hầu như không có tinh thể mới. Bên phải, sự ra đời thắng. Mỗi đường cong có thang đo riêng.
:::

Hãy đọc @fig:scd-growth-and-birth-curves từ trái sang phải. Giữa 0 và đường nét gạch có một dải, ở đó tinh thể cũ lớn lên mà tinh thể mới không đến. Ai muốn có tinh thể lớn thì ở lại trong dải này, từ đầu đến cuối.

Nhưng trong dải này, không có gì tự khởi đầu. Vì thế những tinh thể đầu tiên phải đến từ bên ngoài. Đó là những tinh thể nhỏ của chính chất rắn ấy, làm sẵn từ trước, và gọi là *mầm*. Nhà máy đường cho mầm vào nồi nấu đúng lúc si-rô vừa vượt giới hạn một chút [@epasugarcane1997].

## Hãy đếm mầm {#sec:scd-count-seeds}

Bây giờ là tin vui. Nếu không có tinh thể nào ra đời và không có tinh thể nào mất đi thì số tinh thể giữ nguyên. Khi ấy, bạn biết trước được cỡ hạt chỉ bằng một công thức ở trường.

::: theorem thm:scd-seed-size (Cỡ hạt từ mầm) {lean="none: hai dòng đại số với một số hạt cố định và một hình dạng cố định"}
Những mầm có tổng khối lượng $m_\mathrm{seed}$ và bề ngang $L_\mathrm{seed}$ lớn lên trong một dung dịch. Không có tinh thể nào ra đời, không có tinh thể nào mất đi, và tinh thể nào cũng giữ hình dạng của mình. Khi tất cả các tinh thể có khối lượng tổng cộng $m$ thì bề ngang của chúng là
$$ L = L_\mathrm{seed}\left(\frac{m}{m_\mathrm{seed}}\right)^{1/3} . $$ {#eq:scd-seed-size}
:::

::: proof
Lấy một tinh thể có bề ngang $L$. Thể tích của nó là $fL^3$, trong đó $f$ là do hình dạng: 1 với hình lập phương, $\pi/6$ với hình cầu. Với $n$ tinh thể có khối lượng riêng $\rho$, khối lượng là
$$ m = n\rho f L^3 . $$
Lúc đầu, nó là $m_\mathrm{seed} = n\rho f L_\mathrm{seed}^3$. Hãy chia dòng trên cho dòng dưới. Số hạt, khối lượng riêng và hình dạng đều mất đi:
$$ \frac{m}{m_\mathrm{seed}} = \left(\frac{L}{L_\mathrm{seed}}\right)^3 . $$
Lấy căn bậc ba.
:::

Đây là một mô hình, và ba điều kiện của nó nằm ngay trong hai câu đầu. Công thức nói về *tỉ số* của hai khối lượng. Nó không hỏi thời gian, không hỏi nhiệt độ, cũng không hỏi đó là chất rắn nào.

::: example ex:scd-seeds (Cần bao nhiêu mầm cho một bao đường?)
*Câu hỏi.* Một nồi phải cho ra đường có tinh thể 0,5 mm. Mầm rộng 0,05 mm. Mỗi kilôgam đường cần cho vào bao nhiêu mầm?

*Đồng hồ hay đếm?* Không ai hỏi về thời gian. Vậy ta đếm.

Bề ngang phải tăng 10 lần. Khi ấy khối lượng tăng $10^3 = 1000$ lần. Một gam mầm là đủ cho một kilôgam đường.

*Lật ngược lại.* Mầm bằng 1 phần trăm khối lượng cuối thì rộng ra $100^{1/3} = 4{,}6$ lần. Với 5 phần trăm thì $20^{1/3} = 2{,}7$ lần, và với 0,1 phần trăm thì 10 lần.

*Như thế là bao nhiêu hạt?* Lấy những tinh thể tròn như quả bóng, rộng 0,1 mm, mỗi xentimét khối nặng 1,59 g [@pubchemsucrose2026]. Một tinh thể có khối lượng
$$ \qty{1590}{kg/m^3}\times\frac{\pi}{6}\times(\qty{1.0e-4}{m})^3 = \qty{8.3e-10}{kg} . $$
Vậy một gam có 1,2 triệu tinh thể.

*Nhìn lại.* Một chút mầm đi được rất xa, vì khối lượng tỉ lệ với luỹ thừa ba của bề ngang. Cũng vì thế, không cần cân mầm chính xác đến từng hạt: lượng mầm gấp đôi chỉ làm tinh thể hẹp đi một phần năm.
:::

::: figure fig:scd-seeds-and-size {fig=t2-11-seeds-and-size width=1 interactive=scd-seeds-and-size}
Bề ngang lúc cuối theo phần mầm cho vào. Trên những trục chia theo từng nấc mười lần, nó là một đường thẳng: mầm ít đi một nghìn lần thì bề ngang lớn gấp mười. Trên màn hình, bạn chọn phần mầm và bề ngang của mầm.
:::

## Lúc đầu phải chậm {#sec:scd-slow-at-first}

Công thức chỉ đúng nếu dọc đường không có tinh thể nào ra đời. Vì thế, dung dịch phải ở trong dải cho đến phút cuối. Làm thế nào đây?

Nhiều chất rắn tan trong nước nóng nhiều hơn trong nước lạnh. Người ta làm nguội một dung dịch như thế, và chất rắn hiện ra. Nếu bạn đặt một nồi nóng vào một căn phòng lạnh thì lúc đầu nó nguội nhanh, về sau nó nguội chậm. Như thế là ngược hẳn với điều cần làm.

Hãy nghĩ đến các mầm. Lúc đầu chúng bé xíu, và tất cả gộp lại cũng chỉ có một bề mặt bé xíu. Chúng chỉ nhận được một ít. Nếu lúc này nhiệt độ hạ nhanh thì dung dịch chạy ra khỏi dải, và cả một đám đông ra đời. Về sau, tinh thể đã lớn. Khi ấy chúng có bề mặt rộng, và nguội nhanh cho chúng bao nhiêu, chúng nuốt hết bấy nhiêu.

::: figure fig:scd-inside-the-band {fig=t2-11-inside-the-band width=1}
Hai đường đi từ nóng đến lạnh trong một mô hình. Đường liền là giới hạn của độ tan. Phía trên đường nét gạch, tinh thể mới bắt đầu ra đời. Đường khởi đầu chậm ở lại trong dải, còn đường khởi đầu nhanh thì nhảy ra ngoài.
:::

::: example ex:scd-cooling (Cách làm nguội giữ lời hứa)
*Câu hỏi.* Mầm phải lớn với một tốc độ không đổi, để dung dịch luôn đứng ở đúng một chỗ trong dải. Nhiệt độ phải hạ ra sao?

Gọi $\theta$ là phần thời gian đã trôi qua, từ 0 đến 1. Những mầm khởi đầu bé xíu và lớn với một tốc độ thì có bề ngang $\theta L$ sau phần thời gian $\theta$, trong đó $L$ là bề ngang lúc cuối. Khối lượng của chúng tỉ lệ với luỹ thừa ba của bề ngang. Vậy lượng chất rắn đã hiện ra là phần $\theta^3$ của cả lượng.

Nếu độ tan giảm đều theo nhiệt độ thì nhiệt độ phải hạ cùng một phần như thế:
$$ \frac{T_0 - T}{T_0 - T_\mathrm{end}} = \theta^3 . $$

Ở đây *end* là lúc cuối. Sau một phần tư thời gian, nhiệt độ mới hạ 1,6 phần trăm quãng đường của nó. Sau một nửa là 12,5 phần trăm, và sau ba phần tư là 42 phần trăm.

*Nhìn lại.* Hơn một nửa phần làm nguội thuộc về một phần tư cuối. Trong nửa đầu, có vẻ như chẳng có gì xảy ra, và như thế mới đúng.
:::

::: figure fig:scd-three-ways-to-cool {fig=t2-11-three-ways-to-cool width=1}
Ba cách làm nguội từ nóng đến lạnh trong cùng một thời gian. Cái nồi trong căn phòng lạnh đi theo đường thấp nhất. Đường trên cùng là đường của @ex:scd-cooling.
:::

Trong một nồi thật, dù làm gì thì vẫn có tinh thể nhỏ ra đời. Tinh thể va vào nhau và va vào cánh khuấy, và những mảnh vụn văng ra. Mầm cũng không bao giờ rộng như nhau cả. Vì thế, thứ đi ra có nhiều cỡ: tản hẹp khi mầm tốt, tản rộng khi không có mầm (@fig:scd-size-spread).

::: figure fig:scd-size-spread {fig=t2-11-size-spread width=1}
Độ tản của cỡ hạt khi có mầm và khi không có mầm. Các đường cong là bịa ra, nhưng khối lượng ở dưới hai đường bằng nhau.
:::

Bạn có thể thử ý này bằng bút chì: @lab:scd-size-of-seeds có bảng của một trăm cái mầm đang lớn.

## Cái nồi sôi mà mát {#sec:scd-vacuum-pan}

Còn một cách thứ hai để vượt giới hạn: lấy *nước* đi. Với đường thì đó là cách thường dùng, và máy là một cái nồi không có không khí.

::: figure fig:scd-vacuum-pan {fig=t2-11-vacuum-pan width=1}
Mô hình một cái nồi nấu đường, cắt đôi, có một người đứng cạnh. Hơi nước đun từ dưới. Một cái bơm và một bình ngưng giữ cho áp suất thấp, nhờ thế si-rô sôi ở nhiệt độ thấp hơn.
:::

Vì sao phải bỏ không khí đi? Nước sôi khi áp suất hơi của nó bằng áp suất ở phía trên (@sec:vap-boiling). Với một phần năm áp suất của không khí, nước sôi ở 60 °C. Si-rô cần thêm vài độ. Đường nóng quá thì ngả nâu, còn đường mát hơn thì vẫn trắng.

::: figure fig:scd-history-vacuum-pan {fig=t2-11-history-vacuum-pan width=1}
Hai trăm năm đường trắng trong bốn hình: cái chảo hở trên lửa, cái nồi kín, nhiều nồi thành một hàng, và cái thùng quay.
:::

Ý này là của Edward Charles Howard ở nước Anh. Ông thấy si-rô sôi lâu và nóng thì mất màu đẹp và mất tinh thể. Bằng sáng chế năm 1813 của ông có một cái nồi kín với bơm hút không khí và bình ngưng. Một bảng trong đó cho các nhiệt độ sôi từ 46 đến 79 °C, ứng với các số đọc trên chân không kế [@britannicasugar1911]. Loại nồi này đến nay vẫn được dùng [@wikipediahoward2026]. Sau ông, Norbert Rillieux cho hơi của nồi này đun sôi nồi kế tiếp (@sec:enf-evaporator).

Cũng cuốn bách khoa toàn thư ấy cho biết cái máy cuối dây chuyền đáng giá bao nhiêu. Trước khi có thùng quay, si-rô phải nhỏ giọt ra khỏi những cái nón ít nhất bốn mươi ngày. Có thùng quay rồi thì đường nấu hôm nay, ngày mai đã ra chợ được [@britannicasugar1911]. Mục sau nói cái thùng ấy làm gì.

::: figure fig:scd-check-more-seeds {fig=t2-11-check-more-seeds width=0.8}
Cho câu 2: bốn câu trả lời về bề ngang.
:::

::: check chk:many-small-or-few-large
1. Cho vào những mầm 0,2 mm, và lúc cuối khối lượng tinh thể gấp 27 lần khối lượng mầm. Tinh thể rộng bao nhiêu?
2. Một nồi cho ra tinh thể 1 mm. Lần sau, có người cho vào lượng mầm gấp mười, vẫn loại mầm ấy, và khối lượng cuối không đổi. Tinh thể nào trong @fig:scd-check-more-seeds là đúng?
3. Vì sao làm nguội nhanh *lúc đầu* thì hại hơn làm nguội nhanh lúc cuối?
:::

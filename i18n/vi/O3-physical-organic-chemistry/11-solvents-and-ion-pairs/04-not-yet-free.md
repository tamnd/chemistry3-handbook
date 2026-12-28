---
title: Chưa được tự do
source: content/O3-physical-organic-chemistry/11-solvents-and-ion-pairs/04-not-yet-free.md
source_hash: 9d689321
translator: agent:vi-2026-12
reviewed_by: ""
---

Liên kết đã mở. Trong sách, một mũi tên chỉ sang "R⁺ + X⁻", và hai ion được vẽ cách xa nhau. Nhưng ai đã mang chúng rời khỏi nhau? Vào lúc liên kết mở ra, nhóm rời vẫn đứng đúng chỗ nó đứng trước đó.

## Ba trạm dừng {#sec:ipr-three-stops}

::: definition def:ipr-ion-pair (Cặp ion) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Cặp ion** là một cation và một anion ở lại cạnh nhau một thời gian và chuyển động như một hạt. Trong *cặp ion tiếp xúc*, hai ion chạm nhau. Trong *cặp ion cách nhau*, có một lớp dung môi nằm giữa chúng. *Ion tự do* thì ở xa nhau đến mức không ion nào biết ion kia vốn thuộc về ai.
:::

::: figure fig:ipr-three-kinds-of-pairs {fig=o3-11-three-kinds-of-pairs width=1 interactive=ion-pair-by-distance}
Cặp ion tiếp xúc, cặp ion cách nhau và ion tự do. Chỉ ion tự do mới mở cho chất tham gia từ mọi phía. Vẽ bằng tay.
:::

Bạn gặp những cặp như thế cả ở ngoài hoá học hữu cơ. Magnesium sulfate trong nước biển có mặt một phần dưới dạng cặp ion tiếp xúc, một phần dưới dạng những cặp có chung một phân tử nước ở giữa [@wikipediaionassociation2026]. Với hoá học hữu cơ, ý tưởng này là của Winstein, người cần nó để giải thích các tốc độ mình đo được [@wikipediacageeffect2026].

Một cặp ion giữ nhau chặt đến đâu? Hãy thay số vào.

::: derivation der:ipr-pair-energy (Năng lượng của một cặp ion trong chất lỏng) {lean="none: định luật Coulomb có hằng số điện môi; tích phân nằm ngay trên trang"}
*Một.* Hai điện tích đơn kéo nhau với lực $F = e^2/(4\pi\varepsilon_0\varepsilon r^2)$. Chất lỏng chỉ đi vào qua $\varepsilon$. Đây là một mô hình thô: nó coi dung môi là trơn đều, cả ở giữa hai ion đang chạm nhau.

*Hai.* Tách hai ion từ khoảng cách $r$ ra thật xa thì tốn tổng của mọi bước nhỏ:
$$ W = \int_r^\infty \frac{e^2}{4\pi\varepsilon_0\varepsilon x^2}\,\mathrm{d}x = \frac{e^2}{4\pi\varepsilon_0\varepsilon r}. $$

*Ba.* Với một mol cặp ion, hãy nhân với $N_\mathrm{A}$. Khi $r$ tính bằng ångström, các hằng số gộp lại thành một con số:
$$ W = \frac{\qty{1389}{kJ/mol}}{\varepsilon\,(r/\text{Å})}. $$ {#eq:ipr-pair-energy}

*Bốn.* Hãy thử hai đầu. Trong chân không, $\varepsilon = 1$, và ở 3 Å nó là 463 kJ/mol, như ở Tập O1. Ở khoảng cách lớn thì chẳng còn gì.
:::

::: example ex:ipr-pair (Một cặp trong ba môi trường)
Hai điện tích đơn cách nhau 5 Å. Tách chúng ra thì tốn bao nhiêu trong chân không, trong ethanol và trong nước?

*Lời giải.* Theo @eq:ipr-pair-energy, đó là $1389/5 = 278$ kJ/mol trong chân không. Trong ethanol là $278/24{,}3 = 11{,}4$ kJ/mol, và trong nước là $278/78{,}4 = 3{,}5$ kJ/mol.

*Nhìn lại.* Hãy so mỗi con số với $RT$ = 2,5 kJ/mol. Trong chân không, cặp này không bao giờ tự rời nhau. Trong nước, những cú xô của đám đông tách chúng ra dễ dàng. Trong ethanol, phải tốn bốn lần rưỡi $RT$: một cặp như thế sống được một chốc, và nó thường rời nhau. Đó mới là trường hợp thú vị.
:::

::: figure fig:ipr-energy-of-a-pair {fig=o3-11-energy-of-a-pair width=1}
Năng lượng của hai điện tích đơn trái dấu theo khoảng cách giữa chúng, trong ethanol và trong nước. Đường cong cho chân không sẽ nằm tận sâu bên dưới hình. Tính ra từ @eq:ipr-pair-energy.
:::

Các đường cong trơn ở @fig:ipr-energy-of-a-pair không có thung lũng nào. Đường ra thật sự thì có hai, vì dung môi đến bằng từng phân tử nguyên vẹn (@fig:ipr-road-with-three-stops). Muốn đưa một phân tử vào giữa hai ion, trước hết phải mở ra một chỗ trống. Đó là ngọn đèo nhỏ giữa trạm thứ nhất và trạm thứ hai.

::: figure fig:ipr-road-with-three-stops {fig=o3-11-road-with-three-stops width=1 interactive=return-builder}
Từ phân tử đến ion tự do, trên đường có một cặp ion tiếp xúc và một cặp ion cách nhau. Mô hình: các độ cao được vẽ ước chừng bằng mắt.
:::

Ở mỗi trạm có hai lối: quay về hoặc đi tiếp. Một cặp ion quay về lại là một phân tử, và trong bình dường như chẳng có gì xảy ra. Làm sao có ai nhận ra được?

## Manh mối thứ nhất: kiểu bàn tay mất đi trước khi sản phẩm đến {#sec:ipr-first-clue}

Hãy lấy một phân tử RX có kiểu bàn tay trái hoặc phải ở đúng nguyên tử carbon sẽ mất X. Theo dõi hai thứ. Sản phẩm hình thành với $k_\mathrm{p}$, và bạn thấy điều đó qua lượng acid được giải phóng. Khả năng làm quay ánh sáng phân cực tắt dần với $k_\mathrm{h}$, và bạn thấy điều đó bằng phân cực kế.

**Nếu không có cặp ion nào quay về,** mỗi phân tử mở ra đều đi tiếp đến sản phẩm. Khi đó sự quay ánh sáng không thể tắt nhanh hơn sản phẩm hình thành, miễn là bản thân các sản phẩm không làm quay ánh sáng. **Nếu có một cặp ion quay về,** một số phân tử mở ra, xoay mình rồi khép lại. Chúng đã mất kiểu bàn tay và lại là RX như trước. Vậy dự đoán là $k_\mathrm{h} > k_\mathrm{p}$.

::: figure fig:ipr-hand-is-lost {fig=o3-11-hand-is-lost-before-product width=1}
Mô hình. Sự quay ánh sáng tắt dần với $5\times 10^{-5}$ mỗi giây, còn chất đầu mất dần với $2\times 10^{-5}$ mỗi giây.
:::

::: example ex:ipr-return (Bao nhiêu phân tử trở về nhà?)
Trong một lần chạy của mô hình, sự quay ánh sáng tắt dần với $k_\mathrm{h} = \qty{5e-5}{s^{-1}}$, và sản phẩm hình thành với $k_\mathrm{p} = \qty{2e-5}{s^{-1}}$. Trong số các phân tử mở ra, bao nhiêu phần lại trở về nhà? Giả sử mỗi lần mở ra đều làm mất kiểu bàn tay.

*Lời giải.* Mọi lần mở ra gộp lại cho $k_\mathrm{h}$, vì lần nào cũng làm mất kiểu bàn tay. Chỉ những phân tử đi tiếp mới cho $k_\mathrm{p}$. Vậy $2/5 = 40$ % đi tiếp, và 60 % kết thúc ở nơi chúng bắt đầu.

*Nhìn lại.* Nếu dùng tốc độ của sản phẩm để đo sự mở ra thì ta được một con số nhỏ hơn thật hai lần rưỡi. Nếu có cặp ion khép lại *trước khi* cation kịp xoay, ta không đếm được chúng. Vì vậy 60 % là giới hạn dưới.
:::

Điều này quan trọng cho tất cả các mục vừa qua. Bạn đã đo $Y$ và $m$ bằng tốc độ của *sản phẩm*. Nếu một phần các cặp ion trở về nhà, tốc độ này chứa hai thừa số: liên kết mở ra thường xuyên đến đâu, và bao nhiêu phần đi tiếp. Dung môi có thể thay đổi cả hai.

## Manh mối thứ hai: một nguyên tử đánh dấu đổi chỗ {#sec:ipr-second-clue}

Ở manh mối thứ nhất, *cation* đã xoay mình. Bây giờ hãy theo dõi *anion*. Một nhóm rời có hai hoặc ba nguyên tử oxygen như nhau đã liên kết qua một trong số đó. Hãy đánh dấu nguyên tử này bằng ¹⁸O. Trong một cặp ion, anion có thể xoay một chút, và rồi nó có thể về nhà bằng một oxygen khác (@fig:ipr-marked-oxygen).

::: figure fig:ipr-marked-oxygen {fig=o3-11-marked-oxygen-in-the-pair width=1}
Nguyên tử oxygen trong liên kết được đánh dấu. Cặp ion hình thành, anion xoay, và liên kết khép lại bằng oxygen kia.
:::

Có những con số như thế. Một nhóm ở Nhật Bản và một nhóm ở Hoa Kỳ đã đo chúng trong hỗn hợp nước và trifluoroethanol với thể tích bằng nhau, ở 25 °C. Tất cả các ester này là chất dành cho phòng thí nghiệm nghiên cứu. Cứ 100 phân tử đã thành sản phẩm thì họ tìm được [@teshima2010; @tsuji2006]:

| Ester | Các oxygen đã đổi chỗ cho nhau | Kiểu bàn tay đã đổi |
| --- | --- | --- |
| E, cation có một nhóm *p*-methyl | 15 | 8 |
| F, có nhóm CF₃ trong cation | 50 | không đo |
| G, có nhóm nitro ở vòng | 31 | 0,4 |

Hãy đọc ester E trước. Cứ 100 phân tử sản phẩm thì có 15 phân tử về nhà với các oxygen đã đổi chỗ, và 8 phân tử về nhà với kiểu bàn tay kia. Anion xoay nhanh hơn cation. Các tác giả cho biết các hằng số của cặp ion này. Nó khép lại với $7\times 10^9$ mỗi giây, gặp dung môi với $6\times 10^9$, và rời nhau với $1{,}6\times 10^{10}$. Cộng lại là $2{,}9\times 10^{10}$, nên cặp ion sống khoảng 34 ps.

Bây giờ đến ester G. Các oxygen đổi chỗ như khi có một cặp ion. Nhưng kiểu bàn tay vẫn còn. Nếu đằng sau đó là một cặp ion thì kiểu bàn tay phải đổi ít nhất 4 lần cho mỗi 100. Con số đo được chỉ bằng một phần mười. Vậy với G, phần lớn các lần đổi chỗ *không* đi qua một cặp ion loại này. Nhóm rời trượt từ oxygen này sang oxygen kế bên trong khi vẫn ở nguyên phía của nó. *Một manh mối thôi thì đã đánh lừa ta. Manh mối thứ hai đã cứu ta.*

## Manh mối thứ ba: phía trước bị che {#sec:ipr-third-clue}

Một cation phẳng tự do không có phía trước và phía sau. Các chất tham gia đến từ hai phía thường xuyên như nhau, và sản phẩm là một nửa trái, một nửa phải. Trong cặp ion tiếp xúc, nhóm rời vẫn còn đứng chắn phía trước.

::: figure fig:ipr-front-is-covered {fig=o3-11-front-is-covered width=1 interactive=front-is-covered}
Một cation phẳng, anion của nó ở phía trước và một phân tử nước ở phía sau. Trên trang web, bạn xoay nó và tìm lối vào. Các khoảng cách được chọn cho dễ vẽ.
:::

Vì vậy một chất tham gia đến từ phía sau thường xuyên hơn một chút (@fig:ipr-front-is-covered). Khi đó sản phẩm có nhiều dạng nghịch đảo hơn dạng giữ nguyên, và người ta thấy điều này ở nhiều phản ứng SN1 [@wikipediacageeffect2026]. Tập O1 có một phản ứng như thế với các con số của nó (@ex:sub-not-quite-half). Manh mối này yếu, vì một phần nhỏ SN2 thông thường bên cạnh SN1 cũng cho phần dư y như vậy. Thí nghiệm nào phân biệt được hai điều ấy? Hãy dùng một chất tham gia yếu, ở vài nồng độ: SN2 tăng theo nồng độ ấy, còn một phía trước bị che thì chẳng bận tâm.

## Ra bằng lối nào? {#sec:ipr-which-way-out}

Bây giờ bạn thấy vì sao riêng ion chung thì chưa đủ. Một cation háo hức ở Chương 5 không cho thấy cái phanh nào (@sec:hid-no-brake). Chloride từ *bên ngoài* đến quá muộn. Nhưng chloride vốn thuộc về nó thì có mặt ngay từ giây phút đầu. Không có phanh nghĩa là "không có cation tự do nào đứng chờ". Nó không có nghĩa là "không có đường về".

| Manh mối | Nó thấy trạm nào | Còn gì khác có thể gây ra nó |
| --- | --- | --- |
| ion chung làm chậm | ion tự do | thí nghiệm đối chứng với một muối khác loại được phần lớn |
| kiểu bàn tay mất đi trước khi sản phẩm đến | một cặp ion sống đủ lâu để cation xoay | nhóm rời từ một phân tử khác đến tấn công |
| các nguyên tử đánh dấu đổi chỗ | một cặp ion sống đủ lâu để anion xoay | một cú trượt không qua cặp ion, như với ester G |
| nhiều sản phẩm từ phía sau hơn | một cặp ion tiếp xúc | một phần SN2 |

::: check chk:not-yet-free
1. Tách hai điện tích đơn từ 7 Å ra thật xa trong ethanol tốn bao nhiêu? Còn trong nước?
2. @fig:ipr-check-which-pair có ba ảnh chụp nhanh. Hãy gọi tên từng trạm. Ở trạm nào thì một chloride từ bên ngoài có thể thế chỗ chloride đầu tiên?
3. Sự quay ánh sáng tắt dần với $9{,}0\times 10^{-4}$ mỗi giây, và acid đến với $6{,}0\times 10^{-4}$. Ít nhất bao nhiêu phần trở về nhà?
4. Ở ester E, các oxygen đổi chỗ nhiều gấp đôi số lần kiểu bàn tay đổi. Điều này nói gì về hai ion trong cặp?
:::

::: figure fig:ipr-check-which-pair {fig=o3-11-check-which-pair width=1}
Dành cho câu tự kiểm tra 2. Ba ảnh chụp nhanh của một cation và một anion.
:::

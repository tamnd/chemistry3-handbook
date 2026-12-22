---
title: Chiếc cốc
source: content/P2-general-chemistry-reactions-and-energy/03-where-does-the-heat-come-from/03-the-cup.md
source_hash: 17315e35
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai cốc giấy, cốc nọ lồng trong cốc kia. Cốc trong đựng chất lỏng đến lưng chừng, và một nhiệt kế xuyên qua lỗ trên nắp, như trong @fig:hea-cup-setup. Đây là một cỗ máy đo enthalpy. Làm sao một thứ rẻ tiền như thế lại đo được năng lượng? (Bạn có thể tự làm một chiếc tương tự trong @lab:hea-two-cups. Hãy đọc hộp an toàn ở đó trước.)

::: figure fig:hea-cup-setup {fig=p2-03-cup-setup width=1}
Một nhiệt lượng kế lấy từ căn bếp, vẽ mặt cắt. Lớp không khí giữa hai cốc giữ nhiệt lại. Lỗ thứ hai cho khí thoát ra, nên áp suất bên trong bằng áp suất trong phòng.
:::

Mẹo ở đây là để cho hầu như không có nhiệt nào đi qua ranh giới. Hãy vẽ ranh giới quanh chất lỏng và cốc trong. Trong khoảng một phút, ta coi nhiệt đi qua ranh giới là bằng không, như với chiếc phích ở mục đầu tiên. Áp suất không đổi, nên @eq:hea-q-is-dh nói rằng enthalpy của tất cả những gì bên trong giữ nguyên.

Nhưng bên trong có hai việc xảy ra. Phản ứng làm các chất thay đổi, và nhiệt độ thay đổi. Hãy xét lần lượt từng việc. Đầu tiên, phản ứng xảy ra ở nhiệt độ ban đầu, và enthalpy thay đổi $\Delta H_\mathrm{sys} = \xi\,\Delta H$. Rồi hỗn hợp đã phản ứng xong ấm lên $\Delta T$, và việc này cần $C_p\,\Delta T$. Hai khoản cộng lại bằng không:
$$ \xi\,\Delta H + C_p\,\Delta T = 0. $$
Từ đó rút ra đại lượng duy nhất bạn muốn biết:
$$ \Delta H = -\frac{C_p\,\Delta T}{\xi}. $$ {#eq:hea-cup}

Dấu trừ là đúng. Khi cốc ấm lên thì $\Delta T$ dương, và phản ứng toả nhiệt. Phương pháp này có tên là **phép đo nhiệt lượng**, và chiếc bình dùng cho nó là [nhiệt lượng kế]{.idx}.

## Hai, hai mươi hay hai trăm? {#sec:hea-two-twenty}

Ở đầu chương bạn đã đoán xem một cốc peroxide 3 phần trăm ấm lên đến đâu. Bây giờ ta tính được rồi. Mỗi phân tử hydrogen peroxide phân huỷ thành nước và oxygen, và men làm cho việc ấy diễn ra nhanh.

::: example ex:hea-peroxide (Một cốc peroxide)
Bạn có \qty{100}{g} dung dịch chứa 3,00 phần trăm \ce{H2O2}, có khối lượng mol \qty{34.01}{g/mol}. Nó ấm lên bao nhiêu?

Bảng số liệu có $-191{,}17$ kJ/mol cho \ce{H2O2} trong nước và $-285{,}83$ cho nước lỏng. Oxygen là một đơn chất nên có số không. Vậy với \ce{H2O2(aq) -> H2O(l) + 1/2 O2(g)}
$$ \Delta H^\circ = \qty{-94.66}{kJ/mol}. $$
Khi toàn bộ peroxide đã phản ứng, độ tiến triển là
$$ \xi = \frac{\qty{3.00}{g}}{\qty{34.01}{g/mol}} = \qty{0.0882}{mol}. $$
Chất lỏng nhận nhiệt gần giống như nước, và nhiệt dung của nó là
$$ C_p = \qty{100}{g} \times \qty{4.18}{J/(g K)} = \qty{418}{J/K}. $$
Biến đổi @eq:hea-cup để tìm độ tăng nhiệt độ:
$$ \Delta T = \frac{\xi \times \qty{94.66}{kJ/mol}}{C_p} = \qty{20.0}{K}. $$
:::

Đúng là hai mươi. Ta đã dùng bảng số liệu khi chưa nói một bảng như thế từ đâu ra. Đó là chuyện của @sec:hea-where-numbers-come-from.

Hai trăm thì không thể được, và lí do ở đây chẳng cần đến bảng nào. Còn lâu mới đến đó thì nước đã sôi, và một lọ thuốc nằm yên trong hiệu thuốc sẽ là một cái nồi hơi. Hai thì đúng cho một dung dịch 0,3 phần trăm.

::: pitfall pit:hea-which-mass (Khối lượng nào?)
Nhiệt của 3 g peroxide làm ấm cả 100 g chất lỏng. Vậy 100 g thuộc về $C_p$, còn 3 g thuộc về $\xi$. Nếu bạn đặt 3 g vào cả hai chỗ, bạn sẽ được một độ tăng hơn 600 K.
:::

## Chiếc cốc bị rò {#sec:hea-leak}

Bây giờ hãy nhìn một chiếc cốc thật, hay một thứ gần giống như thế. Ta đưa cho chương trình `coffee-cup` một chiếc cốc tự nó cũng nhận một ít nhiệt và để mất một ít ra phòng.

::: simulation sim:hea-coffee-cup (Một chiếc cốc bị rò nhiệt) {sim=coffee-cup}
Cốc chứa 100 g dung dịch của @ex:hea-peroxide, và chương trình biết $\Delta H = -94{,}66$ kJ/mol. Mỗi giây, 3 phần trăm lượng peroxide còn lại phân huỷ. Cốc và nhiệt kế cần \qty{15}{J/K}, nên $C_p$ là \qty{433}{J/K}. Cứ mỗi kelvin cao hơn nhiệt độ phòng, cốc mất 0,15 J trong một giây. Ba con số sau cùng này là do chúng tôi chọn, cho một chiếc cốc nhẹ có nắp. Sau đó chương trình đọc nhiệt kế của nó 10 s một lần, với độ tản mát 0,1 K.
:::

@fig:hea-cup-curve có các số đọc ấy.

::: figure fig:hea-cup-curve {fig=p2-03-cup-curve width=0.8}
Nhiệt độ trong cốc peroxide. **Mô phỏng** bằng `coffee-cup`: chưa có ai pha cốc này cho quyển sách. Đường đứt nét ở 39,3 °C là chỗ một chiếc cốc không rò sẽ dừng lại.
:::

Số đọc cao nhất là 38,4 °C. Độ tăng 18,4 K cho $\Delta H = -90{,}3$ kJ/mol, trong khi chương trình xuất phát từ $-94{,}66$. Sai số 5 phần trăm này chỉ nghiêng về một phía. Phản ứng còn chưa xong thì nhiệt đã bắt đầu đi ra ngoài rồi. Trong số 8,35 kJ, cuối cùng chỉ một phần còn nằm trong chất lỏng, như @fig:hea-cup-balance cho thấy.

::: figure fig:hea-cup-balance {fig=p2-03-cup-balance width=0.8}
Sau sáu phút nhiệt nằm ở đâu, lấy từ cùng lần mô phỏng ấy. Bề rộng của mỗi dòng là năng lượng của nó.
:::

Một cái nắp tốt hơn làm chỗ rò nhỏ đi, nhưng không bao giờ bằng không. Bạn có tìm ra được chiếc cốc sẽ chỉ bao nhiêu nếu nó không rò không? Câu trả lời nằm trong các số đọc, ở đúng cái đoạn trông tẻ nhạt.

::: derivation der:hea-loss-correction (Đường thẳng kéo ngược lại) {lean="none: một phép cân bằng năng lượng kèm một ước lượng, không có mệnh đề chính xác"}
Ta giả thiết cốc mất nhiệt tỉ lệ với $T - T_\mathrm{room}$, tức là với việc nó ấm hơn căn phòng bao nhiêu. Đó là định luật làm nguội của Newton.

Hãy đợi đến khi phản ứng kết thúc. Khi ấy chỉ còn sự mất nhiệt, và nhiệt độ giảm. Trong cốc của ta, $T - T_\mathrm{room}$ chỉ đi từ 18 K xuống 17 K trong lúc ta theo dõi. Vậy phần mất trong mỗi giây hầu như không đổi, và các số đọc nằm gần như trên một đường thẳng.

Bây giờ hãy nghĩ đến một chiếc cốc thứ hai, cũng rò như thế, nhưng phản ứng trong đó không mất chút thời gian nào. Ngay lúc trộn, $t = 0$, nó nhảy lên nhiệt độ mà ta đang tìm. Từ đó nó nguội dần dọc theo đường thẳng. Về sau hai cốc chỉ gần như nhau, vì cả hai có cùng chất lỏng và cùng chỗ rò.

Vậy hãy vẽ đường thẳng qua các số đọc về sau, rồi kéo nó ngược về $t = 0$. Nhiệt độ ở đó là nhiệt độ của một chiếc cốc không rò.
:::

@fig:hea-drawn-back-line làm việc này với 19 số đọc từ 180 s trở đi. Đường thẳng đi xuống 0,38 K mỗi phút và gặp trục ở 39,5 °C, với sai số chuẩn 0,1 K. Như vậy độ tăng là 19,5 K, và @eq:hea-cup cho $\Delta H = -95{,}5$ kJ/mol. Sai số bây giờ là 1 phần trăm, phần lớn là ngẫu nhiên, do độ tản mát của nhiệt kế. Phương pháp này cũng có những sai số nhỏ của riêng nó, và @exr:hea-slow-reaction đi tìm chúng.

::: figure fig:hea-drawn-back-line {fig=p2-03-drawn-back-line width=1}
Phần trên của @fig:hea-cup-curve, và đường thẳng qua các số đọc từ 180 s đến 360 s. Số đọc cao nhất thấp hơn 1,1 K so với giá trị đúng. **Mô phỏng.**
:::

Điều này không kiểm tra bảng số liệu. Chương trình đã đưa $-94{,}66$ vào, và ta lấy chính nó ra. Nó kiểm tra phương pháp, và mô phỏng có ích ở chỗ đó: bạn biết câu trả lời đúng.

## Những gì đường thẳng không sửa được {#sec:hea-line-limits}

- **Phản ứng chậm.** Đường thẳng cần những số đọc lấy sau khi phản ứng đã xong. Nếu mỗi giây chỉ có 1 phần trăm phản ứng, thì đến 180 s vẫn còn một phần sáu lượng peroxide. Cũng đường thẳng ấy khi đó cho $-71$ kJ/mol. Dấu hiệu của chuyện này là một đường cong vẫn còn đi lên, hoặc còn cong ở chỗ bạn muốn nó thẳng. Khi ấy bạn đợi lâu hơn.
- **Bản thân chiếc cốc.** 15 J/K của nó là một phần của $C_p$. Thiếu phần này thì kết quả nhỏ hơn 3,5 phần trăm. Bạn có thể đo nó. Rót \qty{100}{g} nước ở 40,0 °C vào chiếc cốc rỗng ở 20,0 °C. Nếu nước còn 39,3 °C thì nó đã cho \qty{293}{J} vào một chiếc cốc ấm lên 19,3 K, và như thế là khoảng 15 J/K.
- **Khí ẩm.** Oxygen ra đi mang theo hơi nước, và tạo ra hơi nước ấy thì tốn nhiệt. Với 1,1 L oxygen từ cốc của ta, chúng tôi ước lượng khoảng 0,1 kJ, tức một phần trăm. Mô phỏng không có phần này, và các số đọc về sau cũng không để lộ nó.

Với một nhiệt kế và một chiếc cân nhà bếp, bạn có thể gặp sai số từ 5 đến 15 phần trăm. Đây là ước lượng của chúng tôi từ các phần kể trên. Bài thực hành ở nhà của chương này (@lab:hea-two-cups) đem nó ra thử.

## Lạnh, ấm và đóng kín {#sec:hea-three-uses}

Cũng phương trình ấy dùng được cho một chiếc cốc lạnh đi. Bạn còn có thể dùng nó để tính trước.

::: example ex:hea-cold-pack (Trong một túi lạnh có bao nhiêu muối?)
Một túi có khối lượng tổng cộng 200 g và đi từ 20 °C xuống 5 °C. Trong đó phải có bao nhiêu ammonium nitrate? Đây là một bài tính trên giấy, không phải một thứ để làm. Các túi do nhà máy sản xuất, và chúng luôn được để kín.

Với \ce{NH4NO3(s) -> NH4+(aq) + NO3-(aq)}, bảng cho $\Delta H^\circ = \qty{25.69}{kJ/mol}$. Năng lượng mà muối phải lấy từ chuyển động của các hạt là
$$ \qty{200}{g} \times \qty{4.18}{J/(g K)} \times \qty{15}{K} = \qty{12.5}{kJ}. $$
Muốn thế cần độ tiến triển $\xi = \qty{12.5}{kJ} / \qty{25.69}{kJ/mol} = \qty{0.487}{mol}$. Với \qty{80.04}{g/mol}, khối lượng là
$$ m = \xi \times \qty{80.04}{g/mol} = \qty{39}{g}. $$
Đó là một phần năm của túi. Giá trị trong bảng dành cho một dung dịch có nhiều nước, và con số 4,18 cũng vậy. Với một dung dịch đặc như thế, câu trả lời chỉ là một phỏng đoán ban đầu, và nhà sản xuất sẽ phải thử.
:::

Ví dụ tiếp theo có một điều bất ngờ. Chỗ của nó là phòng thí nghiệm của trường, có đeo kính bảo hộ, vì cả hai chất lỏng đều làm hại mắt.

::: example ex:hea-neutral (Một phản ứng trong nhiều cái chai)
Một giáo viên trộn \qty{50.0}{mL} hydrochloric acid với \qty{50.0}{mL} sodium hydroxide, cả hai đều \qty{0.500}{mol/L}. Hỗn hợp ấm lên bao nhiêu? Phản ứng xảy ra là \ce{H+(aq) + OH-(aq) -> H2O(l)}, với $\Delta H^\circ = \qty{-55.84}{kJ/mol}$. Độ tiến triển là
$$ \xi = \qty{50.0}{mL} \times \qty{0.500}{mol/L} = \qty{0.0250}{mol}. $$
Tất cả 100 g ấm lên, với $C_p = \qty{418}{J/K}$:
$$ \Delta T = \frac{\xi \times \qty{55.84}{kJ/mol}}{C_p} = \qty{3.3}{K}. $$
:::

Còn nitric acid (axit nitric) hay potassium hydroxide (kali hiđroxit) thì sao? Bảng dự báo cũng 3,3 K cho mọi acid mạnh và base mạnh trong nhiều nước. Nhưng nó không thể làm khác. Nó cho mỗi ion một giá trị riêng, nên các ion chỉ đứng nhìn thì biến khỏi tổng. Đó không phải là bằng chứng. Một phép đo thì mới là bằng chứng: nếu nhiệt kế cho cùng một độ tăng trong tất cả các cốc ấy, đó là dấu hiệu mạnh rằng trong các cốc có cùng một phản ứng.

Thế còn một cây nến, hay một lát bánh mì? Chúng cần oxygen và một ngọn lửa, nên cốc giấy nào cũng chịu. Dành cho chúng có một chiếc bình bằng thép dày, nạp đầy oxygen dưới áp suất, đặt trong nước. Nó có tên là [bom nhiệt lượng]{.idx}, và thép dày chính là để nó không nổ tung. @fig:hea-calorimeter-bomb có các bộ phận của nó.

::: figure fig:hea-calorimeter-bomb {fig=p2-03-calorimeter-bomb width=1}
Một bom nhiệt lượng vẽ mặt cắt, với các bộ phận mà Jessup kể tên trong một bài báo năm 1942 [@jessup1942]. Hình vẽ để hiểu ý tưởng, không theo tỉ lệ và không phải bản thiết kế: loại bình này chỉ dành cho người đã được đào tạo.
:::

Đó lại là chiếc cốc, được làm tốt đến hết mức con người làm được. Lớp vỏ ngoài có nhiệt độ không đổi, nên chỗ rò nhỏ và theo đúng quy tắc trong phần suy ra của ta. Jessup cũng hiệu chỉnh nhiệt độ của mình bằng định luật làm nguội của Newton. Nhiệt dung của cả thiết bị không được cộng lại từ các bộ phận. Ông đưa vào một lượng điện năng đã biết rồi đọc nhiệt kế. Trong một loạt đo, 13 lần cho kết quả nằm giữa 13730,8 và 13733,6 jun cho mỗi kelvin, tính theo jun thời ấy. Chúng lệch nhau một phần năm nghìn. Rồi ông đốt khoảng 1,5 g benzoic acid (axit benzoic), chất cho 26,43 kJ mỗi gam, và nhiệt lượng kế ấm lên khoảng 3 K. Chiếc cốc của bạn sai một phần mười hay một phần hai mươi. Ý tưởng thì vẫn là một.

Còn lại một khác biệt. Bom có thể tích cố định, nên nhiệt của nó là $\Delta U$ chứ không phải $\Delta H$. Từ mục trước bạn đã biết cách đi từ số này sang số kia.

::: check chk:the-cup
1. Một thứ bột tan trong 150 g nước, và nhiệt kế tụt 2,0 K. $\Delta H$ dương hay âm? Cần bao nhiêu nhiệt để đưa cốc về như lúc đầu?
2. Một bài tính trên giấy: giả sử cốc chứa \qty{200}{g} dung dịch peroxide thay vì 100 g. Khi không có rò nhiệt, $\Delta T$ bây giờ là bao nhiêu?
3. Một người bạn vẽ đường thẳng qua các số đọc từ 60 s đến 150 s. Vì sao như thế là sai?
4. Có người quên đậy nắp. Trong ba thứ sau, cái nào thay đổi: $\Delta H$ của phản ứng, độ dốc của đường thẳng ở đoạn cuối, chỗ đường thẳng gặp trục?
5. Trong @ex:hea-neutral, bạn dùng 100 mL mỗi dung dịch. Hỗn hợp có ấm hơn lúc nãy không?
:::

Chiếc cốc làm được việc khi phản ứng nhanh, xảy ra ở gần nhiệt độ phòng, và bên cạnh nó không có gì khác xảy ra. Nhiều phản ứng không qua được cuộc thử này. Carbon cháy trong quá ít không khí sinh ra hai khí cùng một lúc, carbon monoxide và carbon dioxide, và không nhiệt kế nào tách được hai phần nhiệt ấy ra. Làm sao đo một phản ứng mà bạn không thể thực hiện?

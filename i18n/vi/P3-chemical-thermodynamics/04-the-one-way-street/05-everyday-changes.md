---
title: Những biến đổi hằng ngày
source: content/P3-chemical-thermodynamics/04-the-one-way-street/05-everyday-changes.md
source_hash: 815285c5
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một công thức nấu ăn ba dòng {#sec:one-recipe}

Bây giờ con số có thể đi làm việc. Với bất kì sự việc nào trên bàn của bạn, hãy làm ba điều.

1. *Vẽ ranh giới* quanh mọi thứ tham gia. Thường đó là hai phần, đồ vật và căn phòng của nó. Hãy gọi tên trạng thái của mỗi phần, trước và sau.
2. *Với đồ vật, lấy một đường chậm* giữa hai trạng thái của nó, và cộng $q/T$ trên đường ấy. Con đường thật không quan trọng.
3. *Với căn phòng, lấy nhiệt mà nó nhận chia cho nhiệt độ của nó.* Căn phòng lớn đến mức nhiệt độ của nó giữ nguyên, nên nhiệt đi vào nó như trên một đường chậm. Với đồ vật thì bạn không được làm thế.

Rồi cộng lại. Nếu tổng lớn hơn không, sự việc có thể tự xảy ra. Nếu nhỏ hơn không, sự việc đi theo chiều kia. Nếu bằng không, sự việc đứng yên hoặc chạy trên đường chậm nhất.

## Cà phê {#sec:one-coffee}

::: example ex:one-coffee (Một tách cà phê nguội đi)
250 g cà phê nguội từ 80 °C xuống 20 °C trong căn phòng 20 °C. Nhiệt dung của cà phê là $250\times4{,}18 = \qty{1045}{J/K}$.

**Cà phê.** Trên một đường chậm, ta làm nó nguội bằng nhiều bể, bể sau lạnh hơn bể trước một chút. @eq:one-warm-entropy cộng các bước lại:
$$ \Delta S_\mathrm{sys} = \qty{1045}{J/K}\times\ln\frac{\qty{293.15}{K}}{\qty{353.15}{K}} = \qty{-194.6}{J/K}. $$

**Căn phòng.** Nó nhận 62 700 J ở 293,15 K:
$$ \Delta S_\mathrm{surr} = \frac{\qty{62700}{J}}{\qty{293.15}{K}} = \qty{+213.9}{J/K}. $$

Cộng lại, $213{,}9 - 194{,}6 = \qty{+19.3}{J/K}$. Đoạn phim ngược sẽ cần $-19{,}3$ J/K, nên chưa ai từng thấy nó.
:::

Nhiệt thì hai bên như nhau, bên này mất, bên kia được. Entropy thì không như nhau. Cà phê cho đi các jun của nó khi còn nóng, ở 353 K, ở 340 K, ở 310 K, còn căn phòng nhận tất cả ở 293 K. Cũng lượng nhiệt ấy, ở nơi lạnh hơn thì đáng giá hơn (@sec:why-cold-counts-more), nên căn phòng được nhiều hơn phần cà phê mất. Số 19,3 J/K kia không từ đâu đến cả. Trước đó nó không nằm trong cà phê, cũng không nằm trong căn phòng. Nó được sinh ra trên đường đi.

Có phải lúc nào cũng thế không? @fig:one-coffee-and-room có tám tách. Một tách cà phê đá bắt đầu ở 0 °C rồi ấm lên. Lần này căn phòng mất entropy, và chiếc tách được nhiều hơn. Tổng lớn hơn không ở cả hai phía, và chỉ chạm số không ở một điểm: nơi tách và căn phòng ấm như nhau, và không có gì xảy ra.

::: figure fig:one-coffee-and-room {fig=p3-04-coffee-and-room width=1 interactive=coffee-and-room}
250 g cà phê trong căn phòng 20 °C, với tám nhiệt độ lúc đầu. (a) Entropy của cà phê và của căn phòng. Hai thanh không bao giờ triệt tiêu nhau, trừ khi không có gì xảy ra. (b) Tổng của chúng, trên một thang chi tiết hơn mười lần.
:::

## Nước đá trong nước ấm {#sec:one-ice}

50 g nước đá ở 0 °C rơi vào 200 g nước 40 °C, như trong bài thực hành ở bếp của Chương 3. Để tan, mỗi gam nhận 333,6 J, tất cả là 16,68 kJ, và cả hai phần kết thúc ở 289,188 K, tức là 16,0 °C. Căn phòng không tham gia, nếu chiếc cốc tốt.

Nước đá tan ở 273,15 K, rồi phần nước của nó ấm thêm 16,0 K:
$$ \frac{\qty{16680}{J}}{\qty{273.15}{K}} + \qty{209}{J/K}\times\ln\frac{\qty{289.188}{K}}{\qty{273.15}{K}} = \qty{61.07}{} + \qty{11.92}{} = \qty{+72.99}{J/K}. $$
Phần nước ấm thì nguội đi:
$$ \qty{836}{J/K}\times\ln\frac{\qty{289.188}{K}}{\qty{313.15}{K}} = \qty{-66.55}{J/K}. $$
Cộng lại được +6,44 J/K. @fig:one-ice-in-water vẽ ba phần ấy trên một thang.

::: figure fig:one-ice-in-water {fig=p3-04-ice-in-water width=1}
50 g nước đá trong 200 g nước 40 °C. Các phần lớn gần như triệt tiêu nhau, và phần còn lại lớn hơn không.
:::

## Nước đông lại ở −10 °C {#sec:one-freeze}

Ở tập P2, entropy nóng chảy ở 0 °C đã phải dùng luôn cho −10 °C, và có một câu nói rằng còn thiếu một phần hiệu chỉnh nhỏ. Bây giờ bạn tính được phần ấy.

::: example ex:one-freeze-at-minus-ten (Đông lại dưới điểm đông)
Một mol nước ở −10 °C, vẫn còn lỏng, đông lại trong một tủ đông −10 °C. Biến đổi này nhanh, và ở nhiệt độ ấy không làm nó quay đầu được. Vậy hãy chọn một đường khác giữa cùng hai đầu, một đường chậm gồm ba chặng: làm nước ấm lên 0 °C, cho nó đông lại ở đó, rồi làm lạnh nước đá trở xuống. Nhiệt dung của một mol là 75,3 J/K khi là nước và 37,1 J/K khi là nước đá, còn nhiệt nóng chảy là 6010 J.

$$ \begin{aligned} \Delta S_\mathrm{sys} &= \qty{75.3}{}\ln\frac{\qty{273.15}{}}{\qty{263.15}{}} - \frac{6010}{\qty{273.15}{}} + \qty{37.1}{}\ln\frac{\qty{263.15}{}}{\qty{273.15}{}} \\ &= \qty{2.808}{} - \qty{22.003}{} - \qty{1.384}{} = \qty{-20.58}{J/K}. \end{aligned} $$

Nhiệt cũng đi qua ba chặng ấy: $753 - 6010 - 371 = \qty{-5628}{J}$. Tủ đông nhận nó ở 263,15 K:
$$ \Delta S_\mathrm{surr} = \frac{\qty{5628}{J}}{\qty{263.15}{K}} = \qty{+21.39}{J/K}. $$
Cộng lại, $21{,}39 - 20{,}58 = \qty{+0.81}{J/K}$. Nước tự đông lại.
:::

Hãy làm lại cho 0 °C và cho +10 °C. Kết quả nằm ở @fig:one-freeze-below-zero. Ở 0 °C, tổng bằng không. Nước và nước đá có thể đứng cạnh nhau, và chỉ một thay đổi nhỏ xíu của bể quyết định bên nào lớn thêm: đây là một biến đổi thuận nghịch, và nó có trong thiên nhiên. Ở +10 °C, tổng là −0,80, nên đoạn phim chạy theo chiều kia, và nước đá tan.

::: figure fig:one-freeze-below-zero {fig=p3-04-freeze-below-zero width=1}
Một mol nước đông lại trong bể ở −10, 0 và +10 °C. Hai thanh lớn thay đổi rất ít, còn tổng của chúng đổi dấu ở 0 °C.
:::

Lần nào bản thân nước cũng mất entropy. Trong tinh thể, mỗi phân tử có chỗ của mình, và số cách ít đi. Đây có phải là một lỗ hổng của định luật không? Câu trả lời nằm ở @fig:one-tidy-crystal-warm-room. Định luật nói về mọi thứ tham gia nằm trong ranh giới. Nhiệt của sự đông đi vào tủ đông, và ở đó nó mở ra nhiều cách hơn số cách mà tinh thể đã đóng lại.

::: figure fig:one-tidy-crystal-warm-room {fig=p3-04-tidy-crystal-warm-room width=1}
Các phân tử nước trước và sau khi đông lại, dưới dạng mô hình. Bên trong tinh thể ít cách hơn, còn bên ngoài, nơi nhiệt đã đi đến, nhiều cách hơn.
:::

## Chỗ rộng gấp đôi {#sec:one-double-the-room}

Ở tập P2, một chất khí tràn vào một bình rỗng cùng cỡ, và phép đếm cho $R\ln2$. Phép đếm ấy và nhiệt của một động cơ đến từ hai thế giới khác nhau. Chúng có gặp nhau không? Câu trả lời nằm ở @fig:one-two-halves-of-a-box.

::: example ex:one-double-the-room (Một chất khí, hai con đường đến một con số)
Một mol khí loãng ở 25 °C có thể tích tăng gấp đôi.

**Bằng nhiệt.** Sự việc nhanh không có nhiệt. Vậy hãy lấy đường chậm giữa cùng hai đầu: cát của @sec:one-sand, từng hạt một. Khí nhận 1718 J từ bể ở 298,15 K, và
$$ \Delta S = \frac{\qty{1718}{J}}{\qty{298.15}{K}} = \qty{5.76}{J/K}. $$

**Bằng phép đếm.** Mỗi phân tử có hai nửa ở nơi trước kia nó có một, nên với $N$ phân tử số cách tăng $2^N$ lần, và với một mol
$$ \Delta S = k_\mathrm{B}\ln 2^{N} = nR\ln 2 = \qty{8.314}{J/K}\times\qty{0.6931}{} = \qty{5.76}{J/K}. $$
:::

::: figure fig:one-two-halves-of-a-box {fig=p3-04-two-halves-of-a-box width=1}
Một chất khí có chỗ rộng gấp đôi. Nhiệt kế và phép đếm tìm ra cùng một con số, và không bên nào biết đến bên kia.
:::

Một trong hai con đường dùng nhiệt kế, áp kế và một bể nước. Nó không cần biết rằng chất khí gồm những phân tử. Con đường kia chỉ dùng số phân tử và con số 2. Đó là một trong những lí do tốt nhất để tin cả hai.

## Cái giá của entropy {#sec:one-lost-work}

19,3 J/K cho một tách cà phê: như thế có nhiều không? Hãy hỏi một kĩ sư. Cho những động cơ nhỏ hoàn hảo làm việc giữa cà phê và căn phòng trong lúc cà phê nguội đi. Lúc cuối, cà phê và căn phòng có cùng nhiệt độ như ở trường hợp trước, nhưng đã có thêm một ít công. Trên đường chậm nhất, tổng các entropy sẽ bằng không, nên căn phòng chỉ được nhận chừng ấy nhiệt để nó được thêm 194,6 J/K chứ không phải 213,9. Phần nhiệt mà nó *không* nhận chính là công:

$$ w_\mathrm{lost} = T_\mathrm{room}\,\Delta S_\mathrm{total} = \qty{293.15}{K}\times\qty{19.3}{J/K} = \qty{5660}{J}. $$ {#eq:one-lost-work}

Ở đây lost là phần bị mất, và room là căn phòng. Con số này bằng khoảng 9 % nhiệt của cà phê. Không ai lấy nó, và cơ hội đã qua. Vậy entropy mới sinh có một nhãn giá: nhân với nhiệt độ của căn phòng, nó là phần công mà đáng lẽ có người nhận được. Với cú nhảy của pit-tông ở @sec:one-sand cũng vậy. Khí được thêm $\const[4]{R}\times\ln2 = 5{,}763$ J/K, còn bể mất $1240/298{,}15 = 4{,}159$ J/K. Phần còn lại là 1,604 J/K, và $298{,}15\times1{,}604 = 478$ J là diện tích nhạt ở @fig:one-the-lost-area. Thomson gọi đó là sự tiêu tán năng lượng [@thomson1882, p. 514]. Năng lượng vẫn còn đủ, nhưng nó đã chuyển đến một nơi không ai dùng được nữa.

## Còn sự sống thì sao? {#sec:one-life}

Một cái cây xây nên đường, gỗ và lá từ khí và nước. Bên trong cây, trật tự tăng lên và entropy giảm. Sự sống có vi phạm định luật không? Hãy vẽ ranh giới quanh mọi thứ tham gia, như ở @fig:one-life-is-no-exception: cái cây, không khí, và bề mặt mặt trời, nơi có khoảng 5800 K [@nasasunfact2024]. Khi 1000 J rời mặt trời dưới dạng ánh sáng, bề mặt của nó mất $1000/5800 = \qty{0.17}{J/K}$. Khi 1000 J ấy rốt cuộc thành nhiệt trong không khí 300 K, không khí được thêm $1000/300 = \qty{3.33}{J/K}$. Giữa hai con số là một khoảng rất rộng, và một cái cây dùng một chút của khoảng ấy để làm một chiếc lá thì đã trả hoá đơn của mình thừa ra nhiều lần. @exr:one-plant có các con số.

::: figure fig:one-life-is-no-exception {fig=p3-04-life-is-no-exception width=1}
Một cái cây cùng mặt trời và không khí trong một ranh giới. Với mỗi jun, mặt trời mất ít entropy vì nó nóng. Không khí được nhiều vì nó mát.
:::

::: check chk:one-everyday
@fig:one-check-sum-for-both có bốn sự việc. Thiếu hai con số.

1. Hãy điền vào hai chỗ trống.
2. Sự việc nào đứng yên, và sự việc nào đi theo chiều kia?
3. Trong ví dụ về cà phê, vì sao với căn phòng thì ta được chia cho một nhiệt độ, còn với cà phê thì không?
4. Cà phê nguội trong bình giữ nhiệt mất mười hai giờ, cũng từ 80 °C xuống 20 °C. $\Delta S_\mathrm{total}$ có nhỏ hơn so với ở chiếc tách để hở không?
:::

::: figure fig:one-check-sum-for-both {fig=p3-04-check-sum-for-both width=1}
Bốn sự việc với entropy của hệ và của căn phòng, tính bằng J/K, dùng cho phần kiểm tra ở trên.
:::

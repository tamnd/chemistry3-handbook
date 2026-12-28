---
title: Nhẹ, và đủ bền
source: content/M3-materials-chemistry/05-choosing-by-numbers/04-light-and-strong-enough.md
source_hash: 5164f207
translator: agent:vi-2026-12
reviewed_by: ""
---
Người bạn thứ nhất đã thua cuộc. Nhưng anh là người cẩn thận, và dù thế anh vẫn cắt cây sào thép của mình, dày 7,2 mm. Anh đặt nó lên giá đỡ, treo cái xô vào giữa, và nó võng nhiều hơn một chút so với 10 mm mà anh đã tính. Anh nhấc cái xô ra, và cây sào vẫn cong.

Sai ở đâu? Công thức vẫn đúng, chừng nào thép còn bật trở lại. Ta chưa hề hỏi công thức xem thép có *chịu nổi* cú uốn ấy không.

## Cây sào làm việc ở chỗ nào {#sec:idx-where}

Hãy trở vào bên trong cây sào bị uốn. Ở giữa mặt cắt chẳng có gì xảy ra. Càng ra xa, ứng suất càng tăng, tỉ lệ với khoảng cách, cho đến giá trị lớn nhất ở mặt ngoài.

::: figure fig:idx-stress-across {fig=m3-05-where-the-pole-works width=1}
Ứng suất trên mặt cắt của một cây sào bị uốn. Một phần mười ngoài cùng của bán kính có 19 phần trăm khối lượng, và nó cho 34 phần trăm độ cứng vững.
:::

Vậy cây sào chịu thua ở mặt ngoài trước tiên, tại giữa chiều dài, nơi đặt tải. Với trường hợp của ta, hai giá đỡ và một tải ở giữa, sách về dầm cho ứng suất ở đó là

$$
\sigma = \frac{F L r}{4 I} = \frac{F L}{\pi r^3}.
$$ {#eq:idx-skin}

Thử đơn vị: $\unit{N}\times\unit{m}/\unit{m^3} = \unit{N/m^2}$. Và bây giờ hãy đặt cây sào của người bạn thứ nhất vào.

::: example ex:idx-second-limit (Thép có thẳng lại không?)
*Cây sào thép 1025 có bán kính 3,59 mm, và nó mang 100 N trên 0,50 m. Giới hạn chảy của nó là 248 MPa [@milhdbk1994a]. Nó có trở lại không? Còn những cây sào khác của cuộc đánh cuộc thì sao?*

*Thực hiện.*

$$\sigma = \frac{100 \times \qty{0.50}{}}{\pi \times (\qty{3.59e-3}{})^3}\ \unit{N/m^2} = \qty{344}{MPa}$$

Con số này cao hơn hẳn 248 MPa. Mặt ngoài chảy, và cây sào cong luôn.

| Cây sào đủ cứng vững | Đường kính / mm | Ứng suất ở mặt ngoài / MPa | Chịu được / MPa | |
| --- | ---: | ---: | ---: | --- |
| thép 1025 | 7,2 | 344 | 248 | cong luôn |
| hợp kim titanium Ti-6Al-4V | 8,3 | 220 | 827 | tốt |
| hợp kim nhôm 6061-T6 | 9,4 | 154 | 248 | tốt |
| hợp kim magnesium AZ31B-H24 | 10,4 | 112 | 200 | tốt |
| gỗ thông lodgepole | 15,5 | 34 | 65 | tốt |
| sợi carbon trong nhựa | 7,4 | 320 | 1240 | tốt |

*Nhìn lại.* Cả sáu cây mang cùng một tải và võng như nhau. Vậy mà ứng suất trong những cây cứng vững lại lớn hơn nhiều. Vì sao? Vật liệu cứng vững thì cần ít bề dày hơn, và một cây sào mảnh có ít mặt ngoài để chia nhau gánh tải.
:::

Có thể bạn thấy lạ. Thép là kim loại *bền* cơ mà? Thứ thép này thì không. Đó là một loại thép mềm, và nó có cùng giới hạn chảy với hợp kim nhôm của ta, 248 MPa. Những loại thép khác chịu được gấp mấy lần [@wikipediatensilestrength2026], mà môđun thì gần như vẫn thế. Vậy từ "thép" cho bạn biết độ cứng vững, và không cho bạn biết độ bền.

## Cây sào bền {#sec:idx-strong}

Bây giờ ta lấy độ bền làm điều kiện duy nhất, và tạm quên 10 mm đi.

::: derivation der:idx-strong-pole (Cây sào nhẹ nhất mà đủ bền) {lean="none: đại số với các số dương, công thức của dầm được nêu ra mà không chứng minh"}
*Điều kiện cho kích thước tự chọn.* Ứng suất ở mặt ngoài được lên vừa đúng $\sigma_\mathrm{y}$. Từ @eq:idx-skin,

$$r = \left(\frac{FL}{\pi\sigma_\mathrm{y}}\right)^{1/3}.$$

*Mục đích.* $m = \rho\,\pi r^2 L$.

*Đặt cái thứ nhất vào cái thứ hai.*

$$
m = \pi^{1/3} F^{2/3} L^{5/3} \cdot \frac{\rho}{\sigma_\mathrm{y}^{2/3}}
$$ {#eq:idx-strong-pole}
:::

Kích thước tự chọn lại biến mất, và lần này nó để lại một số mũ khác. Chỉ số cho một cây sào phải bền và nhẹ là

$$
M_4 = \frac{\sigma_\mathrm{y}^{2/3}}{\rho}.
$$ {#eq:idx-m4}

Trên bản đồ của độ bền theo khối lượng riêng, đường của nó có độ dốc 3/2.

::: figure fig:idx-strength-map {fig=m3-05-strength-on-a-map width=1}
Độ bền theo khối lượng riêng, với đường có độ dốc 1,5 đi qua thép 1025. Với kim loại, độ bền là ứng suất mà từ đó chúng cong luôn. Với gỗ, đó là ứng suất lúc gãy khi bị uốn, còn với gốm và với các sợi trong nhựa là ứng suất lúc đứt khi bị kéo. Vì vậy hãy cẩn thận khi so các loại với nhau.
:::

Hãy xem các chấm đã dời đi thế nào. Trên bản đồ độ cứng vững, các kim loại ở sát nhau. Ở đây đồng, với 70 MPa, nằm thấp hơn hẳn hợp kim titanium, với 827. Độ bền của kim loại tuỳ vào việc người ta đã làm gì với nó: pha thêm, cán hay nung. Môđun thì tuỳ vào các liên kết, và liên kết hầu như chẳng bận tâm đến những việc ấy.

Và hãy nhìn kính với bê tông. Khi bị kéo, bê tông chịu được 2 đến 5 MPa. Gốm có liên kết mạnh, nhưng nó cũng có những vết nứt nhỏ, và lực kéo làm vết nứt mở ra. Đó là chuyện của độ dai phá huỷ (@def:tou-fracture-toughness), và không đường nào trên bản đồ *này* cho thấy nó.

## Hai điều kiện cùng lúc {#sec:idx-two-limits}

Một cây sào thật có cả hai điều kiện. Nó phải cứng vững *và* nó phải bền. Tính thế nào đây?

Bạn làm cả hai. Tính khối lượng mà độ cứng vững đòi hỏi, và tính khối lượng mà độ bền đòi hỏi. Rồi lấy số lớn hơn. Cây sào đủ dày cho điều kiện đòi nhiều hơn thì cũng đủ dày cho điều kiện kia.

::: figure fig:idx-two-limits {fig=m3-05-two-limits width=1}
Hai khối lượng của sáu vật liệu. Cột dài hơn là khối lượng thật của cây sào.
:::

Với thép, độ bền đòi đường kính 8,0 mm và khối lượng 198 g, còn độ cứng vững chỉ đòi 159 g. Vậy cây sào thép thật nặng 198 g. Với năm thứ kia, độ cứng vững đòi nhiều hơn, và không có gì thay đổi. Cuộc đánh cuộc càng rõ hơn: gỗ thông chỉ có 22 phần trăm khối lượng của thép.

Một lời cảnh báo. Ta tính đến sát mép, nên một cây sào 198 g chỉ vừa đủ để không chảy. Không ai xây dựng như thế. Tải có thể đến bằng một cú giật, cây gậy có thể có mắt gỗ, và cái bảng có thể sai. Kĩ sư giữ một khoảng cách với mỗi điều kiện, và họ ghi khoảng cách ấy ra. Trong chương này, mọi khối lượng đều là khối lượng ở sát mép.

## Khi tải tăng lên {#sec:idx-load}

Điều kiện nào đòi nhiều hơn không phải là tính chất của vật liệu. Nó cũng tuỳ vào công việc. Giả sử cái lều to hơn và tải tăng lên, còn chiều dài và 10 mm thì giữ nguyên. Trong @eq:idx-pole, độ cứng vững $S = F/\delta$ tăng theo tải, và khối lượng tăng như $F^{1/2}$. Trong @eq:idx-strong-pole, nó tăng như $F^{2/3}$. Cái thứ hai nhanh hơn. Nó bắt đầu ở thấp hơn, rồi đến một lúc nó vượt lên.

::: figure fig:idx-load {fig=m3-05-load-grows-limit-changes width=1 interactive=load-grows-limit-changes}
Một cây sào bằng hợp kim nhôm, dài 0,50 m, được võng 10 mm. Cho đến khoảng 670 N thì độ cứng vững quyết định, quá mức ấy thì độ bền quyết định. Trong hình động, bạn chọn tải và kim loại.
:::

Với hợp kim nhôm, chuyện đó xảy ra ở gần 670 N. Với thứ thép mềm kia, nó đã xảy ra ngay ở 27 N. Đây là một quy tắc nên giữ: *tải nhẹ đòi độ cứng vững, tải nặng đòi độ bền.* Cần câu, gọng kính và cái kệ được chọn theo cách chúng uốn. Cái móc của cần cẩu được chọn theo sức nó chịu.

::: check chk:idx-limit
::: figure fig:idx-check-limit {fig=m3-05-check-which-limit width=1}
Bốn chi tiết và bốn nỗi lo.
:::

1. Hãy điền cột cuối của @fig:idx-check-limit.
2. Cây sào gỗ thông có ứng suất 34 MPa ở mặt ngoài và chịu được 65 MPa. Có người tăng tải gấp đôi, rồi làm sào dày thêm để nó lại võng 10 mm. Ứng suất ở mặt ngoài có tăng gấp đôi không?
3. Hai loại thép có giới hạn chảy 248 và 800 MPa và cùng một môđun. Trong hai cây sào, cây mang 10 N và cây mang 1000 N, cây nào đáng để trả tiền cho loại thép tốt hơn?
:::

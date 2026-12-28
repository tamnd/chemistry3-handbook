---
title: Một đường phân bố thoải dần
source: content/T2-transport-phenomena-and-unit-operations/01-why-stir/03-a-profile-spreads.md
source_hash: a448566c
translator: agent:vi-2026-12
reviewed_by: ""
---

Đến giờ, mọi người đi đều xuất phát ở một chỗ. Trong cốc thì chỗ nào cũng có chút đường, ở dưới nhiều, ở trên ít. Hãy vẽ nồng độ theo độ cao, và bạn có một *đường phân bố*. Đường ấy thay đổi ra sao, khi mỗi phân tử chỉ biết tung đồng xu của mình?

## Ai bước qua vạch? {#sec:stw-who-crosses}

Hãy kẻ một vạch ngang qua khối nước. Bên trái vạch, trong phạm vi một bước, có mười phân tử. Bên phải, trong phạm vi một bước, có bốn. Bây giờ tất cả cùng bước một bước. Một nửa của mười phân tử bước sang phải và qua vạch: năm. Một nửa của bốn phân tử bước sang trái và qua vạch: hai. Vậy số đi từ trái sang phải nhiều hơn số quay lại là ba (@fig:stw-who-crosses-the-line).

::: figure fig:stw-who-crosses-the-line {fig=t2-01-who-crosses-the-line width=1}
Mười ở bên trái, bốn ở bên phải, và mỗi phân tử một bước. Năm đi qua, hai quay lại. Đồng xu ở hai bên giống hệt nhau.
:::

Hãy đọc đoạn ấy hai lần, vì nó là trái tim của cả tập này. Không phân tử nào biết ở đâu có ít bạn cùng loại hơn. Không có gì đẩy mười phân tử kia. Phân tử nào cũng có cơ hội sang trái bằng cơ hội sang phải. Dòng còn lại sau khi trừ có mặt chỉ vì bên đông có *nhiều phân tử để đi hơn*.

::: pitfall pit:stw-no-aim (Chúng không đi vì ở kia còn chỗ)
"Các hạt chen chúc nhau muốn đi đến nơi rộng rãi hơn." Trong một bài kiểm tra với ba nhóm sinh viên ngành sinh học, 31, 44 và 27 phần trăm chọn câu này [@fisher2011]. Trong nước đường, các phân tử đường hầu như không gặp nhau, vì quanh chúng toàn là nước. Một phân tử đường ở bên đông không thể biết là nó đang ở bên đông. Hãy nhìn hai cái hộp ở @fig:stw-same-rule-in-both-boxes: đồng xu vẫn là một.
:::

::: figure fig:stw-same-rule-in-both-boxes {fig=t2-01-same-rule-in-both-boxes width=1}
Hộp đông và hộp thưa. Ở cả hai hộp, một nửa số phân tử bước sang phải. Quy tắc cho một phân tử thì giống nhau, còn số phân tử thì khác.
:::

Khi hai bên bằng nhau thì sao? Khi ấy năm đi qua và năm quay lại, và trông như không có gì xảy ra. Nhưng những người đi không bao giờ dừng. Cũng trong bài kiểm tra ấy, 37, 24 và 23 phần trăm chọn câu nói rằng các hạt chuyển động cho đến khi toả đều "rồi thôi không chuyển động nữa" [@fisher2011]. Chúng không thôi. Hai dòng đã bằng nhau, chỉ có thế.

## Định luật Fick {#sec:stw-fick}

Bây giờ ta đếm lại như trên, nhưng bằng kí hiệu. Trước hết phải có tên cho thứ đi qua vạch.

::: definition def:stw-molar-flux (Mật độ dòng mol) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Mật độ dòng mol** $J$ là lượng chất đi qua một mặt, tính cho mỗi mét vuông và mỗi giây. Đơn vị của nó là mol/(m² s). Nó dương khi lượng đi theo chiều của trục nhiều hơn lượng đi ngược lại.
:::

::: derivation der:stw-fick (Từ đồng xu đến định luật) {lean="none: một phép đếm với một bước ở mỗi bên, và một bước ngắn thay cho độ dốc"}
1. Bên trái vạch có một lớp dày $\ell$, bên phải có một lớp nữa. Nồng độ của chúng là $c_1$ và $c_2$, và diện tích là $A$. Vậy trong chúng có các lượng $c_1A\ell$ và $c_2A\ell$.
2. Trong thời gian $t_1$, một nửa mỗi lớp bước qua vạch. Lượng đi từ trái sang phải, sau khi trừ phần quay lại, là $\tfrac12 (c_1 - c_2)\,A\ell$.
3. Chia cho diện tích và thời gian:
$$ J = \frac{(c_1 - c_2)\,\ell}{2t_1} . $$
4. Chỗ giữa của hai lớp cách nhau $\ell$. Vậy độ dốc của đường phân bố là $(c_2 - c_1)/\ell$, và $c_1 - c_2 = -\ell\times$ độ dốc. Thay vào:
$$ J = -\frac{\ell^2}{2t_1} \times \text{độ dốc} . $$
5. Đứng ở phía trước là $D$ của @def:stw-diffusion-coefficient. Đó chính là con số trong đồng hồ khuếch tán.
:::

::: law law:stw-fick (Định luật Fick) {lean="none: một định luật của tự nhiên, có giới hạn; bài suy ra nó từ chuyến đi ngẫu nhiên"}
**Định luật Fick** là quy tắc cho một hỗn hợp đứng yên. Mật độ dòng của một chất tan tỉ lệ thuận với độ dốc của nồng độ, và dòng đi từ nơi nhiều đến nơi ít:
$$ J = -D\,\frac{\mathrm{d}c}{\mathrm{d}x} . $$ {#eq:stw-fick}
Định luật đúng cho một chất có rất ít trong hỗn hợp, ở một nhiệt độ. Chương 4 có dạng dùng cho hỗn hợp chảy đi vì chính sự khuếch tán của nó.
:::

Dấu trừ là để nói "từ nhiều đến ít". Ở chỗ đường cong đi xuống về bên phải, độ dốc âm, và dòng đi sang phải.

::: figure fig:stw-slope-and-flux {fig=t2-01-slope-and-flux width=1}
Một đường phân bố, ba chỗ. Đường cong càng dốc, mũi tên của dòng càng dài. Ở đỉnh đồi, độ dốc bằng không, và số đi sang trái bằng số đi sang phải.
:::

Trong @eq:stw-fick, đường cong cao bao nhiêu không quan trọng. Chỉ độ dốc của nó là quan trọng. Trên đỉnh đồi, nồng độ lớn nhất mà mật độ dòng lại bằng không (@fig:stw-slope-and-flux).

::: example ex:stw-steady-tube (Bao nhiêu đường đi lên trong một cái ống)
*Câu hỏi.* Một cái ống dài 8,0 cm. Đầu dưới luôn có 2,0 mol/L đường, còn đầu trên ở trong nước chảy, với nồng độ bằng không. Đợi đủ lâu thì đường phân bố là một đường thẳng. Mật độ dòng bằng bao nhiêu? Độ dốc là hiệu nồng độ chia cho chiều dài:
$$ J = \qty{5.2e-10}{m^2/s}\times\frac{\qty{2000}{mol/m^3}}{\qty{0.080}{m}} = \qty{1.3e-5}{mol/(m^2 s)} . $$
Với miệng ống 40 cm², mỗi ngày có 1,5 g đường đi qua.

*Nhìn lại.* Một thìa cà phê đường mất mấy ngày, dù ở đáy ngọt như si-rô. $D$ của chúng ta là của nước đường loãng. Trong si-rô đặc các phân tử chậm hơn, nên con số thật còn nhỏ hơn.
:::

::: figure fig:stw-history-graham-fick {fig=t2-01-history-graham-fick width=1}
Hai người và hai cái bình. Graham đo xem các chất khí và các muối toả ra nhanh đến đâu. Fick tìm ra định luật nằm sau những con số ấy, với muối leo lên trong một cái ống.
:::

Định luật này có một câu chuyện. Từ năm 1828, Thomas Graham đo xem các chất khí trộn vào nhau ra sao. Ông thấy chúng không xếp thành lớp theo trọng lượng, và khi đi qua những lỗ nhỏ, chúng trộn theo một quy tắc. Trong chất lỏng ông thấy điều tương tự, chậm hơn hàng nghìn lần. Adolf Fick khi ấy 26 tuổi và là nhà giải phẫu học ở Zürich. Năm 1855, ông lấy định luật về nhiệt của Fourier và đọc nó với muối thay cho nhiệt. Rồi ông thử lại: những cái ống đứng giữa một chỗ chứa muối và nước tinh khiết, và ông tìm xem đường phân bố có thẳng không. Chúng tôi kể theo một bài lịch sử của Philibert, người đã đọc các bài báo cũ [@philibert2005]. Chúng tôi chưa mở bài báo của Fick.

## Cái gì ở lại trong một lát mỏng {#sec:stw-slice}

Đường phân bố thay đổi theo thời gian. Thay đổi thế nào? Hãy cắt ra một lát nước mỏng. Bề dày của nó là $\Delta x$. Bên trái có một dòng đi vào, bên phải có một dòng đi ra. Cái gì không đi ra thì ở lại bên trong (@fig:stw-slice-balance).

::: figure fig:stw-slice-balance {fig=t2-01-slice-balance width=1}
Lát mỏng của tập sách này, ở đây là với các phân tử. Vào, ra, và phần ở lại. Bạn sẽ gặp lại hình này với nhiệt và với một lớp chất lỏng đang chảy.
:::

Tính cho một mét vuông, lát mỏng có thể tích $\Delta x$ mét khối. Vậy trong mỗi giây, nồng độ của nó tăng
$$ \frac{\Delta c}{\Delta t} = \frac{J_\mathrm{in} - J_\mathrm{out}}{\Delta x} . $$ {#eq:stw-slice}

Có ba trường hợp đáng để bạn tự vẽ.

- *Đường phân bố là đường thẳng.* Độ dốc ở hai bên lát mỏng như nhau, nên dòng vào bằng dòng ra. Không có gì ở lại. Đường phân bố giữ nguyên, dù lúc nào cũng có phân tử chảy qua. Đó là [[steady-state|trạng thái dừng]].
- *Đường phân bố cong như ngọn đồi.* Bên trái đỉnh, nó đi lên; bên phải, nó đi xuống. Vậy các phân tử rời đi về cả hai phía, và ngọn đồi thấp dần.
- *Đường phân bố cong như thung lũng.* Các phân tử từ cả hai phía đi vào, và thung lũng đầy dần.

Vậy đường phân bố chỉ có thể trơn hơn, không bao giờ gồ ghề hơn. Các góc nhọn mất trước, rồi đến các chỗ gồ nhỏ, và hình dáng lớn mất sau cùng.

> **Với phép tính vi phân hai biến.** Đặt @eq:stw-fick vào @eq:stw-slice và cho lát mỏng thật mỏng. Khi ấy $\partial c/\partial t = D\,\partial^2 c/\partial x^2$. Nói bằng lời: nồng độ tăng ở chỗ đường cong uốn lên. Không kết quả nào về sau trong chương này cần đến dòng ấy.

## Tự tay làm cho nó toả ra {#sec:stw-by-hand}

Từ đường phân bố trước, bạn có thể tính ra đường tiếp theo chỉ bằng các số nguyên. Lấy mười cái hộp xếp thành hàng, năm hộp đầu mỗi hộp có 64 phân tử, các hộp còn lại không có gì. Mỗi bước, một hộp cho hộp bên trái một phần tư số phân tử của mình và cho hộp bên phải một phần tư. Một nửa ở lại. Phần nào đáng lẽ đi xuyên qua thành ở hai đầu cũng ở lại. Vậy con số mới của một hộp là
$$ \text{mới} = \frac{\text{trái} + 2\times\text{chính nó} + \text{phải}}{4} . $$

| Bước | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 0 | 64 | 64 | 64 | 64 | 64 | 0 | 0 | 0 | 0 | 0 |
| 1 | 64 | 64 | 64 | 64 | 48 | 16 | 0 | 0 | 0 | 0 |
| 2 | 64 | 64 | 64 | 60 | 44 | 20 | 4 | 0 | 0 | 0 |
| 3 | 64 | 64 | 63 | 57 | 42 | 22 | 7 | 1 | 0 | 0 |

Hãy che dòng cuối và tính nó ra từ dòng trên. Với hộp 5 là $(60 + 2\times44 + 20)/4 = 42$. Rồi cộng một dòng bất kì: tổng là 320. Không ai lạc mất, và không ai tự sinh ra.

::: figure fig:stw-spread-by-hand {fig=t2-01-spread-by-hand width=1 interactive=stw-spread-by-hand}
Mười cái hộp sau 0, 3, 12 và 48 bước. Cái mép thẳng đứng tan thành một dốc, và dốc ấy thoải dần. Trên màn hình, một thanh trượt đi từ bước này sang bước khác.
:::

Một bước của bảng này dài mấy giây? Trong một bước, một phần tư đi sang trái một hộp, một phần tư đi sang phải một hộp, và một nửa ở lại. Vậy trung bình của các bình phương quãng đường là một nửa của bình phương bề rộng hộp. Đặt nó bằng $2Dt$. Với hộp rộng 1 cm và với đường, một bước là
$$ t = \frac{(\qty{0.010}{m})^2}{4\times\qty{5.2e-10}{m^2/s}} = \qty{4.8e4}{s} , $$
tức là 13 giờ. Chỉ với một cây bút chì, bạn vừa giải một phương trình mà nhiều cuốn sách nói đến với vẻ đáng sợ.

## Cái cốc kín {#sec:stw-closed-cup}

Trở lại với cốc trà. Lúc đầu tất cả đường nằm trong một lớp mỏng ở đáy, và cốc bị chặn bởi đáy của nó và bởi mặt nước. Vẫn quy tắc của các hộp ấy, với hộp mỏng hơn và rất nhiều bước, cho ra các đường cong ở @fig:stw-profile-in-four-times.

::: figure fig:stw-profile-in-four-times {fig=t2-01-profile-in-four-times width=1}
Đường trong một cái cốc sâu 8 cm đứng yên. Số 1 trên trục nằm ngang là nồng độ lúc cuối cùng, khi mọi chỗ đã đều. Do tính ra.
:::

Sau 7 ngày, mặt trên có 3 % độ ngọt cuối cùng. Sau 20 ngày nó có một nửa. Sau 43 ngày nó có 90 %, và sau 71 ngày, đúng thời gian của đồng hồ khuếch tán, nó có 98,5 %. Vậy câu trả lời đúng ở phần dự đoán là *ba tuần*.

Sao một nửa lại đến sớm như thế? Sau 20 ngày, khoảng cách điển hình $\sqrt{2Dt}$ là 4,2 cm, bằng nửa chiều sâu của cốc. Mặt trên chỉ còn cách hai khoảng cách điển hình, và phần nào đến đó thì bị mặt nước dội lại, nên được tính hai lần.

Trong một bình kín, đường phân bố ở giai đoạn cuối lúc nào cũng có cùng một dáng. Chỉ còn lại một vòng cung trơn, và cứ sau những khoảng thời gian bằng nhau, nó lại nhỏ đi cùng một số lần.

::: example ex:stw-cup (Vòng cung cuối cùng mờ dần)
*Câu hỏi.* Vòng cung cuối cùng cần bao lâu để giảm còn 37 %? Lí thuyết về cái cốc kín cho
$$ \frac{(\qty{0.080}{m})^2}{\pi^2\times\qty{5.2e-10}{m^2/s}} = \qty{1.25e6}{s} , $$
tức là 14 ngày. Với chiều sâu 2 cm, vẫn công thức ấy cho một phần mười sáu, tức là 0,9 ngày.

*Nhìn lại.* Chúng tôi lấy công thức này từ lí thuyết và không chứng minh nó. Nhưng bạn có thể thử nó với các hộp: khi chỉ còn lại một vòng cung, mỗi bước lấy đi của nó cùng một phần.
:::

Bây giờ có hai thời gian đứng cạnh nhau, 71 ngày và 14 ngày. Chúng không mâu thuẫn với nhau. Đồng hồ khuếch tán cho biết khi nào một đám đông, tính trung bình, đã toả ra được một độ dài. Thời gian kia cho biết chỗ không đều cuối cùng mờ đi nhanh đến đâu. Cả hai đều tăng theo *bình phương* của chiều sâu, và đó là điều cần nhớ.

::: figure fig:stw-check-where-is-the-flux {fig=t2-01-check-where-is-the-flux width=1}
Dùng cho phần tự kiểm tra. Một đường phân bố có ngọn đồi, thung lũng và một đoạn thẳng.
:::

::: check chk:a-profile-spreads
1. Ở chỗ nào trong các chỗ P, Q, R và S của @fig:stw-check-where-is-the-flux thì mật độ dòng bằng không? Nó lớn nhất ở đâu, và ở đó dòng đi theo hướng nào?
2. Ở chỗ nào nồng độ tăng, ở chỗ nào nó giảm, và ở đâu nó giữ nguyên?
3. Sáu cái hộp có 0, 0, 64, 0, 0, 0. Sau một bước chúng có bao nhiêu, và sau hai bước?
4. Một người bạn nói: "Sau một năm thì đường đã đều, vậy là các phân tử nằm nghỉ." Bạn trả lời người ấy thế nào?
:::

---
title: Một hằng số từ những phép cộng
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/04-a-constant-from-nothing.md
source_hash: "145d8dc8"
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là lúc mà tất cả những thứ trên được dựng lên để chờ đón. Ta lấy bốn phân tử và leo cầu thang của từng phân tử. Ở cuối là một hằng số cân bằng. Rồi ta mở sách.

Có một bậc chưa phải là của chúng tôi. $\Delta E$ phải đến từ một chương trình, và các lần chạy của chúng tôi cho nó chưa xong (@rem:ens-to-come). Vì thế ta mượn một lượng nhiệt của nhiệt lượng kế và làm phần còn lại bằng phép cộng. Điều này cũng có mặt hay của nó. Nó cho biết các phép cộng đáng giá bao nhiêu, trước khi một chương trình thêm vào sai lầm của riêng nó.

## Bốn chất khí {#sec:ens-four-gases}

$$ \ce{CO + H2O <=> CO2 + H2} $$

Đây là *phản ứng chuyển hoá CO bằng hơi nước*. Một nhà máy ammonia chạy nó hàng tấn một, vì nó làm ra hydrogen từ hơi nước (@def:rfm-water-gas-shift). (Carbon monoxide không màu, không mùi, và nó giết người [@epaco2026]. Ở đây chúng ta chỉ tính toán với nó, và tập sách này không nêu cách nào để tạo ra nó.) Tập P3 tìm hằng số của phản ứng này từ các bảng (@sec:ext-k-water-gas). Ta làm ra nó từ khối lượng, hình dạng và các sóng của bốn phân tử, cùng với một lượng nhiệt.

::: figure fig:ens-gases-of-the-shift {fig=q2-06-gases-of-the-shift width=1}
Bốn chất khí của phản ứng ở cùng một tỉ lệ, với khối lượng, số $s$ các cách quay như nhau và số sóng của chúng. Mỗi bên mũi tên có hai phân tử, và khối lượng cân bằng.
:::

Phản ứng này hợp cho lần thử đầu tiên. Hai phân tử đi vào, hai phân tử đi ra, nên các phần bay to lớn gần như triệt tiêu nhau. Cả bốn đều nhỏ và cứng, nên không sóng mềm nào làm hại ta được. Với một phương pháp tính electron thì đây lại là một trường hợp khó, vì các liên kết ở hai vế thuộc những loại khác nhau. Vì thế chúng tôi chờ đợi $\Delta E$ sẽ là bậc yếu.

::: example ex:ens-gas-shift (Từ bốn entropy đến K)
Mọi giá trị đều ở 298,15 K và 1 bar.

*Hydrogen.* Nó có $M = \qty{2.016}{u}$, $B = \qty{59.32}{cm^{-1}}$ và $s = 2$ [@huberherzberg2026]. Phần bay cho $12{,}472\times\ln 2{,}016 + 108{,}86 = 117{,}60$. Phần quay cho $8{,}3145\times(\ln(207{,}22/118{,}64) + 1) = 12{,}95$. Cộng lại là $\qty{130.55}{J/(mol K)}$.

*Ba chất khí kia.* Ta có CO từ @lab:ens-with-a-calculator với 197,65 và nước từ @ex:ens-water-gas với 188,72. Cũng phép cộng ấy cho $\ce{CO2}$ là 213,79.

*Entropy của phản ứng.* $\Delta S = 213{,}79 + 130{,}55 - 197{,}65 - 188{,}72 = \qty{-42.03}{J/(mol K)}$, nên $-T\Delta S = \qty{12.53}{kJ/mol}$.

*Nhiệt.* Từ các nhiệt tạo thành, $\Delta H = -393{,}51 + 110{,}53 + 241{,}83 = \qty{-41.15}{kJ/mol}$ [@cox1989].

*Hằng số.* $\Delta G = -41{,}15 + 12{,}53 = \qty{-28.62}{kJ/mol}$, và $K_p = \mathrm e^{28{,}62/2{,}479} = 1{,}03\times10^5$.

*Nhìn lại.* Bảng năm 1998 ghi $1{,}04\times10^5$ [@janaf1998]. Ta đã cần bốn khối lượng, sáu hằng số quay, vài sóng, và một lượng nhiệt.
:::

## So với sách {#sec:ens-against-the-book}

::: figure fig:ens-constant-against-temperature {fig=q2-06-constant-against-temperature width=1}
Hằng số của phản ứng chuyển hoá CO bằng hơi nước. Đường: các phép cộng của chúng tôi với hằng số quay và dải đo được, và một lượng nhiệt đo được ở 298,15 K. Các điểm: những bảng số năm 1998 [@janaf1998]. Chỗ dành cho hằng số của một $\Delta E$ tính ra còn để trống.
:::

Ta mở cuốn sách nào? Các bảng NIST-JANAF [@janaf1998], nơi tập P3 đã lấy hằng số này. Và bây giờ là một câu hỏi mà bạn nên đặt ra với mọi con số "đo được": *ai đã đo cái gì?* Không ai lắc bốn chất khí trong một cái bình để có cột số này. Các bảng ghép nhiệt của các phản ứng, do người ta đo trong nhiệt lượng kế, với entropy và nhiệt của các chất khí. Mà phần lớn những con số sau đến từ chính những phép cộng như của chúng ta, với các hằng số quay và các sóng mà người ta đọc được từ phổ.

Vậy hãy cẩn thận với chữ "phép thử". Đường của chúng ta khớp với các điểm tốt đến thế là vì hai bên đã làm cùng những phép cộng từ cùng một loại phổ. Điều đó cho thấy chúng ta không tính nhầm, và không cho thấy gì hơn. Với một chương trình thì sẽ khác. Khi đó các entropy sẽ thử *cấu trúc và các sóng* của nó. Còn nhiệt sẽ thử $\Delta E$ của nó, và ở đó hai bên không có gì chung. (Một bảng cũ hơn, năm 1945, cho các hằng số nhỏ hơn khoảng 5 % [@wagman1945]. Đó là cỡ của độ ngờ đối với cuốn sách.)

Từ 298 đến 1500 K, hằng số giảm từ $10^5$ xuống 0,39. Nó đi qua 1 ở gần 1100 K, và ở đó $\Delta G$ đổi dấu. Đường của chúng ta cách các bảng không quá 0,03 kJ/mol trên suốt quãng đường. Nhiệt có độ không đảm bảo khoảng 0,2 kJ/mol [@cox1989], nên sự khớp này tốt hơn mức ta có quyền chờ đợi.

Vì sao hằng số giảm? Phản ứng toả nhiệt, và nó mất entropy. Từ 298 đến 1500 K, cả hai co lại khoảng một phần ba hoặc ít hơn, $\Delta H$ từ $-41$ đến $-30$ kJ/mol và $\Delta S$ từ $-42$ đến $-28$ J/(mol K). Nhưng $T$ lớn lên gấp năm lần. Vì thế $T\Delta S$ lớn lên, và cuối cùng nó ăn hết nhiệt.

## Độ lệch từ đâu ra {#sec:ens-misfit}

Hằng số là một chỗ không tiện để nhìn một sai số. Thừa số mà $K_p$ bị sai thay đổi theo nhiệt độ, dù sai lầm vẫn luôn là một. Vậy hãy đổi nó thành năng lượng:
$$ \delta(T) = \Delta G_\text{tính ra} - \Delta G_\text{bảng} = -RT\ln\frac{K_\text{tính ra}}{K_\text{bảng}}. $$ {#eq:ens-misfit}

Bây giờ hãy vẽ $\delta$ theo $T$. Nếu chỉ có $\Delta E$ sai, $\delta$ như nhau ở mọi nhiệt độ, và bạn thấy một đường nằm ngang. Nếu entropy sai, đường ấy nghiêng đi, và độ dốc của nó là $-\delta S$. *Nhìn một cái là tách được hai thứ.*

::: figure fig:ens-misfit-in-two-parts {fig=q2-06-misfit-in-two-parts width=1}
Hai sai lầm mà chúng tôi cố ý gây ra. Nét đứt: $\Delta E$ thấp quá 5 kJ/mol. Nét liền: quên mất con số $s$ của hydrogen, nên entropy của nó cao quá $R\ln2$. Vòng tròn xám: các phép cộng của chúng tôi, không có sai lầm nào.
:::

Ở 298 K, con số $s$ bị quên tốn 1,7 kJ/mol, còn năng lượng sai tốn 5. Gần 870 K, hai sai lầm lớn bằng nhau. Khi nóng thì entropy tệ hơn: ở 1500 K nó tốn 8,6 kJ/mol. Vậy một phương pháp trông tốt ở nhiệt độ phòng có thể hỏng trong một lò nóng, và ngược lại cũng thế.

Một độ lệch thật là một hỗn hợp. Chỗ bắt đầu của nó ở bên trái nói về năng lượng, và độ dốc của nó nói về entropy. Đường của một chương trình cho bốn chất khí này sẽ đứng ở đây, mỗi phương pháp một đường (@rem:ens-to-come).

## Đáng tin đến đâu {#sec:ens-how-far}

Một sai số của năng lượng đáng giá bao nhiêu trong một hằng số? Thừa số là $\mathrm e^{\delta/(RT)}$:

| Sai số của $\Delta G$ | ở 298 K | ở 500 K | ở 1000 K |
| --- | ---: | ---: | ---: |
| 1 kJ/mol | 1,5 | 1,3 | 1,1 |
| 2 kJ/mol | 2,2 | 1,6 | 1,3 |
| 5 kJ/mol | 7,5 | 3,3 | 1,8 |
| 10 kJ/mol | 56 | 11 | 3,3 |

Bây giờ hãy đi qua từng bậc và hỏi mỗi bậc có thể làm hỏng điều gì.

- *Năng lượng.* Đây là bậc cần nghi ngờ trước nhất. Không phép cộng nào của chương này sửa được nó. Chương 12 cho thấy cách so một phương pháp với các giá trị đo được, và cách nói ra sai số của nó.
- *Năng lượng điểm không.* Nếu mọi sóng đều cao quá 2 % thì nó lớn quá 2 %, với nước là khoảng 1 kJ/mol. Trong một phản ứng, một phần của điều này triệt tiêu.
- *Nhiệt và $pV$.* Với các phân tử cứng, khó mà làm sai được chúng.
- *Entropy của một chất khí nhỏ và cứng.* Các phép cộng trúng vào bảng, chỉ lệch khoảng 0,1 J/(mol K), tức là 0,04 kJ/mol. Cái bẫy duy nhất là $s$.
- *Entropy của bất cứ thứ gì biết xoắn.* Ở đây, các sai số có thể lớn hơn sai số của năng lượng, và không có gì trong kết quả in ra báo trước cho bạn. Mục sau nói về chuyện này.

Vậy đừng viết "$K = 1{,}034\times10^5$" bên dưới một $\Delta E$ tính ra. Nếu bạn tin năng lượng đến mức 5 kJ/mol, thì hằng số của bạn ở nhiệt độ phòng nằm đâu đó giữa $10^4$ và $10^6$. *Đó là một câu đúng, và nó đáng giá hơn bốn chữ số.*

::: figure fig:ens-check-sign-of-misfit {fig=q2-06-check-sign-of-the-misfit width=1}
Hai hằng số theo $1000/T$, một từ bảng và một tính ra, dành cho câu hỏi thứ nhất. Các đường được vẽ cho câu hỏi này và không thuộc về phản ứng thật nào.
:::

::: check chk:a-constant-from-nothing
1. Trong @fig:ens-check-sign-of-misfit, một hằng số tính ra nằm trên hằng số của bảng ở nhiệt độ thấp, và hai hằng số gặp nhau khi nóng. $\Delta E$ tính ra quá thấp hay quá cao?
2. $\Delta E$ sai 5 kJ/mol. $K_p$ sai bao nhiêu lần ở 298 K, và bao nhiêu lần ở 1000 K?
3. Vì sao một con số $s$ sai ở một trong bốn chất khí lại cho cùng một thừa số trong $K_p$ ở mọi nhiệt độ?
:::

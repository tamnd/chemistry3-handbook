---
title: Ánh sáng đầu tiên
source: content/M3-materials-chemistry/06-conductors-and-gaps/04-first-glow.md
source_hash: 5d80342e
translator: agent:vi-2026-12
reviewed_by: ""
---
Bạn đã có một tinh thể, một ranh giới và một điện áp. Ánh sáng ở chỗ nào trong đó? Và vì sao đèn xanh lam cần nhiều hơn đèn đỏ 0,7 V?

## Giữa tinh thể không có gì sáng {#sec:jnc-where}

Hãy đi theo một electron. Nó ra khỏi sợi dây và vào phần loại n. Ở đây có nhiều electron và hầu như không có lỗ trống, nên nó chẳng gặp ai. Nó trôi tiếp, và không có gì sáng lên. Rồi nó vượt qua cái bậc đã được hạ thấp, sang phía có nhiều lỗ trống. Bây giờ chỉ đi một quãng ngắn là nó gặp một lỗ trống. Nó rơi qua vùng cấm, và một photon bay đi. Ở phía kia, lỗ trống đến từ sợi dây thứ hai và làm đúng như thế theo chiều ngược lại. Mọi cuộc gặp đều diễn ra ở ranh giới (@fig:jnc-nothing-glows).

::: figure fig:jnc-nothing-glows {fig=m3-06-nothing-glows-in-the-middle width=1}
Một điốt được cắt ra trên giấy. Các sợi dây và hai phần dày dẫn dòng điện và vẫn tối. Ánh sáng chỉ đến từ lớp mỏng nơi hai loại hạt tải điện gặp nhau. Lớp ấy được vẽ dày hơn thật rất nhiều.
:::

::: definition def:jnc-diode (Điốt phát quang) {concept=light-emitting-diode lean="none: định nghĩa một vật, không có gì để chứng minh"}
**Điốt phát quang** là một lớp tiếp giáp p-n trong một tinh thể mà ở đó electron gặp lỗ trống thì cho năng lượng của mình đi thành một photon. Dòng điện theo chiều thuận đưa hai thứ ấy đến với nhau.
:::

Sợi dây nóng không làm như thế. Trong sợi dây, electron va vào các nguyên tử, các nguyên tử rung lắc, và sự rung lắc phát ra ánh sáng đủ mọi màu. Điện áp chỉ trả tiền cho nhiệt. Trong điốt thì một electron, một cú rơi và một photon đi với nhau. Vì vậy trước hết điện áp phải đưa hai hạt tải điện đến cùng một chỗ, và dưới một điện áp nào đó thì nó không làm được. Sợi dây không có ngưỡng như vậy.

Trong một chiếc đèn tốt, các kĩ sư giúp cho cuộc gặp. Ở ranh giới, họ đặt một lớp có vùng cấm nhỏ hơn, chỉ dày vài nanômét. Đó là một cái bẫy: hạt tải điện từ cả hai phía rơi vào đó và chờ nhau. Mục 6.5 kể nó làm bằng gì.

## Bốn chiếc đèn và một đường thẳng {#sec:jnc-line}

Bây giờ trở lại cái bảng ở mục đầu tiên. Điện áp lúc bắt đầu sáng cao bao nhiêu, nếu bạn so nó với năng lượng của photon?

::: example ex:jnc-first-glow (Các điện áp nằm quá thấp)
*Bốn điốt có photon 1,99; 2,12; 2,19 và 2,65 eV, và chúng bắt đầu sáng ở 1,78; 1,90; 2,00 và 2,45 V [@andre2014]. Một electron có nhận từ nguồn điện đúng bằng năng lượng mà nó giao cho photon không?*

*So sánh.* Một electron đi qua 1,78 V thì nhận 1,78 eV. Photon đỏ có 1,99 eV. Hiệu là $1{,}78 - 1{,}99 = -0{,}21$ eV. Với các đèn khác, hiệu là $-0{,}22$; $-0{,}19$ và $-0{,}20$ eV.

*Độ dốc.* Hãy vẽ điện áp theo năng lượng của photon. Đường thẳng khớp nhất có độ dốc 1,007 V trên mỗi electronvôn, và nó nằm thấp hơn khoảng 0,2 V.

*Nhìn lại.* Độ dốc nói rằng một electron trả cho một photon. Trả cho hai photon thì độ dốc sẽ là 2. Còn khoảng lệch? Nó *như nhau* ở cả bốn đèn, dù các đèn được làm từ những tinh thể khác nhau. Có vẻ như đằng sau là một lí do chung.
:::

::: figure fig:jnc-line {fig=m3-06-line-of-four-diodes width=1}
Điện áp lúc bắt đầu sáng theo năng lượng của một photon. Các chấm là giá trị điển hình của [@andre2014]. Đường trên là điều bạn dự đoán nếu nguồn điện trả cho tất cả. Đường dưới có cùng độ dốc và nằm thấp hơn 0,20 V.
:::

Các tác giả của bảng còn đi thêm một bước. Năng lượng của photon là hằng số Planck nhân với tần số của nó. Vậy độ dốc của một đường thẳng như thế cho ra hằng số Planck, và họ tìm được nó lớn hơn 0,7 phần trăm [@andre2014]. Đó là một kết quả đáng yêu cho bốn chiếc đèn nhỏ và một vôn kế. Sai số nhỏ đến thế cũng là may mắn, như bạn sẽ thấy ở @lab:jnc-four-diodes.

## 0,2 vôn bị thiếu {#sec:jnc-missing}

Ở đây có gì đó lạ. Electron lấy 2,45 eV từ nguồn điện, mà một photon 2,65 eV bay ra. Ai đã trả phần còn lại?

Hãy nhìn lại cái bậc. Điện áp chưa lấy nó đi hết. Vẫn còn một bậc nhỏ, cao khoảng 0,2 eV. Các hạt tải điện thì ấm, và vài hạt trong số chúng có đủ năng lượng để vượt qua. *Chúng mang theo phần năng lượng bị thiếu, và chúng có nó từ sự rung lắc của tinh thể* (@fig:jnc-warm). Vậy nhiệt của chiếc đèn trả một phần nhỏ cho mỗi photon. Không có năng lượng nào từ hư không mà ra, và sổ sách vẫn khớp.

::: figure fig:jnc-warm {fig=m3-06-warm-carriers-help width=1}
Các vùng của điốt xanh lam lúc bắt đầu sáng. Nguồn điện đã hạ bậc xuống nhưng chưa xoá nó đi. Số ít hạt tải điện có đủ nhiệt thì trèo nốt phần còn lại, rồi rơi qua cả vùng cấm.
:::

Nhưng vì sao cả đỏ lẫn xanh lam đều là 0,2 eV? Nhiệt lại có câu trả lời.

::: derivation der:jnc-shift (Một khoảng lệch cho mọi màu) {lean="none: một mô hình cho độ lớn của dòng điện, không phải một định lí"}
*Dòng điện khi không có điện áp.* Dòng nhỏ $I_0$ gồm những hạt tải điện mà nhiệt đã nâng qua cả vùng cấm. Vậy nó tỉ lệ với $\mathrm{e}^{-E_\mathrm{g}/k_\mathrm{B}T}$. Ta viết $I_0 = A\,\mathrm{e}^{-E_\mathrm{g}/k_\mathrm{B}T}$, và $A$ gần như nhau ở những tinh thể giống nhau.

*Khi có điện áp.* Đặt nó vào @eq:jnc-ideal và bỏ số 1, vì ở đây nó bé tí:
$$ I = A\,\mathrm{e}^{(eU - E_\mathrm{g})/k_\mathrm{B}T} . $$

*Hỏi điện áp.* Bạn thấy ánh sáng đầu tiên khi dòng điện đạt một giá trị nhỏ $I_1$ nào đó. Giải ra điện áp:
$$ eU = E_\mathrm{g} - k_\mathrm{B}T\,\ln\frac{A}{I_1} . $$ {#eq:jnc-shift}

*Nhìn lại.* Vùng cấm đứng đó với hệ số 1, và đó chính là độ dốc. Số hạng thứ hai không chứa vùng cấm, nên nó như nhau với mọi màu. Khoảng lệch 0,20 eV là $7{,}7\,k_\mathrm{B}T$, và điều đó có nghĩa là $A/I_1 = \mathrm{e}^{7{,}7} \approx 2200$.
:::

Bây giờ bạn trả lời được câu hỏi ở đầu chương. Ánh sáng đầu tiên đến *thấp hơn một chút* so với 2,65 V. Nếu bạn đã viết "đúng ở", thì bạn đã nghĩ đến năng lượng của một electron và quên mất tinh thể đang ấm. Nếu bạn đã viết "thấp hơn nhiều", hãy tự hỏi khi ấy ai sẽ trả.

Trong @eq:jnc-shift còn một điều nữa. Điện áp lúc bắt đầu sáng phụ thuộc vào $I_1$, tức là vào việc *bạn* gọi cái gì là bắt đầu sáng. Mắt trong bóng tối thấy được ánh sáng yếu hơn so với mắt trong phòng sáng, và một máy đo thấy được yếu hơn nữa (@fig:jnc-hides). Các tác giả của bảng không tin vào mắt. Họ đo dòng điện ở nhiều điện áp, vẽ phần thẳng của đường cong, rồi kéo nó lùi về số 0 [@andre2014]. Một quy tắc khác sẽ cho một điện áp khác. Nhưng nếu bạn dùng *cùng* một quy tắc cho mọi đèn thì khoảng lệch như nhau, và độ dốc vẫn giữ nguyên.

::: figure fig:jnc-hides {fig=m3-06-where-the-gap-hides width=1}
Mô hình của một điốt có vùng cấm 2,65 eV và một điện trở nhỏ. Dòng điện bắt đầu từ sớm và tăng lên mà không có góc gãy nào. Ba cách để nói "bây giờ nó bắt đầu" cho ba điện áp, và cả ba đều nằm dưới vùng cấm.
:::

## Hai cách tìm một vùng cấm {#sec:jnc-two-ways}

::: example ex:jnc-two-ways (Cách nào tốt hơn?)
*Bạn có một đèn đỏ và một đèn xanh lam. Hãy tìm vùng cấm của mỗi tinh thể từ màu và từ điện áp.*

*Từ màu.* Chia: 1,99 eV cho đỏ và 2,65 eV cho xanh lam.

*Từ điện áp.* Đọc con số ấy thành electronvôn: 1,78 và 2,45 eV.

*Bạn tin cái nào?* Màu. Photon đã mang năng lượng của cú rơi đi theo, và ở đèn đỏ chỉ có vài phần trăm electronvôn là chưa chắc. Ở đèn xanh lam, vùng cấm có thể lớn hơn photon 0,1 đến 0,2 eV, và @sec:jnc-green nói vì sao. Điện áp thì thiếu một mẩu, và mẩu ấy phụ thuộc vào nhiệt và vào quy tắc của bạn.

*Nhìn lại.* Khi so hai đèn với nhau thì điện áp lại tốt: $2{,}45 - 1{,}78 = 0{,}67$ eV, còn màu cho 0,66 eV. Trong một *hiệu*, khoảng lệch mất đi.
:::

Vậy vôn kế không đọc ra vùng cấm. Nó đọc ra vùng cấm trừ đi một khoản vay của nhiệt. Nếu một chiếc đèn cần *nhiều hơn* năng lượng photon của nó thì nó không còn ở lúc bắt đầu sáng nữa. Khi sáng hết mức, đèn xanh lam có thể ở 3 V, và phần dư đi thành nhiệt.

::: check chk:jnc-two-ways
::: figure fig:jnc-check-two-ways {fig=m3-06-check-two-ways width=1}
Bốn chiếc đèn do chúng tôi nghĩ ra, A đến D, với năng lượng của photon về bên phải và điện áp lúc bắt đầu sáng lên phía trên. Đường thẳng có độ dốc 1 và nằm thấp hơn 0,2 V.
:::

1. Một trong bốn chiếc đèn ở @fig:jnc-check-two-ways không thể đúng. Chiếc nào, và vì sao?
2. Một chiếc đèn cho ánh sáng 525 nm. Bạn dự đoán nó bắt đầu sáng ở khoảng điện áp nào?
3. Bạn đo lại ở nhiệt độ thấp hơn nhiều. Ánh sáng đầu tiên đến ở điện áp cao hơn hay thấp hơn?
4. Vì sao đèn không sáng chút nào khi bạn nối nó ngược?
:::

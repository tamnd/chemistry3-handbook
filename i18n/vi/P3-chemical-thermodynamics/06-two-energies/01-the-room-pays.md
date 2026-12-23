---
title: Căn phòng trả tiền
source: content/P3-chemical-thermodynamics/06-two-energies/01-the-room-pays.md
source_hash: 993c26e3
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai chiếc túi, hai cuốn sổ {#sec:gib-two-accounts}

Bắt đầu với túi lạnh. Ranh giới bao quanh chiếc túi, và mọi thứ ở bên ngoài là căn phòng, ở 25 °C. Nhiều túi lạnh chứa muối ammonium nitrate. Với một mol muối này, các bảng cho $\Delta H^\circ = 25{,}69$ kJ và $\Delta S^\circ = 108{,}7$ J/K (@ex:why-cold-pack). Căn phòng cho nhiệt đi, nên nó mất entropy:

$$ \Delta S_\mathrm{room} = -\frac{\qty{25690}{J}}{\qty{298.15}{K}} = \qty{-86.2}{J/K}. $$

Tổng là $108{,}7 - 86{,}2 = +22{,}5$ J/K. Nó lớn hơn không, nên muối tự tan.

Bây giờ đến túi nóng. Một mol sắt lấy oxygen của không khí và thành gỉ. Ta viết gỉ mà không kể nước ở trong nó: $\ce{Fe + 3/4 O2 -> 1/2 Fe2O3}$. Các bảng của NBS cho $\Delta H^\circ = -412{,}1$ kJ và $\Delta S^\circ = -137{,}4$ J/K [@wagman1968]. Một chất khí đã đi vào một chất rắn, nên chiếc túi mất entropy. Nhưng căn phòng thì nhận nhiệt:

$$ \Delta S_\mathrm{room} = \frac{\qty{412100}{J}}{\qty{298.15}{K}} = \qty{+1382.2}{J/K}. $$

Tổng là $1382{,}2 - 137{,}4 = +1244{,}8$ J/K. Ở túi này, muối trả tiền và căn phòng mắc nợ. Ở túi kia, căn phòng được nhiều đến mức phần mất của sắt chẳng đáng kể. @fig:gib-three-views-cold-bag cho thấy túi lạnh theo ba cách.

::: figure fig:gib-three-views-cold-bag {fig=p3-06-three-views-cold-bag width=1}
Ba góc nhìn về túi lạnh. Bàn tay nhận ra cái lạnh. Các ion rời chỗ của mình trong tinh thể và toả ra khắp nước. Các kí hiệu nói rằng $G$ giảm.
:::

## Vì sao căn phòng không cần sổ riêng {#sec:gib-g-falls}

Hãy nhìn xem hai con số của căn phòng từ đâu ra. Không ai đo gì trong phòng cả. Ta lấy $\Delta H$ của chiếc túi, đổi dấu, rồi chia cho $T$. Căn phòng lớn đến mức nó chỉ biết một điều về chiếc túi, đó là nhiệt. Mà lượng nhiệt này đã được ghi trong trạng thái của chiếc túi. Vậy có thể ghi sổ của căn phòng ngay trong chiếc túi. @fig:gib-from-two-accounts-to-one vẽ con đường ấy trong ba khung.

::: figure fig:gib-from-two-accounts-to-one {fig=p3-06-from-two-accounts-to-one width=1}
Từ hai cuốn sổ đến một. Entropy của căn phòng là một tính chất của chiếc túi, chỉ là nó mặc áo khác.
:::

::: derivation der:gib-g-falls (Hai năng lượng chỉ đi xuống) {lean="none: định luật thứ hai và một lần thay thế"}
**Ranh giới.** Hệ là tất cả những gì ở bên trong thành bình. Căn phòng xung quanh có nhiệt độ $T$ không đổi, và công duy nhất là do môi trường đẩy vào thành bình. Định luật thứ hai, @eq:one-clausius, nói rằng với mỗi bước nhỏ
$$ \mathrm{d}S \ge \frac{\mathrm{d}q}{T}, \qquad\text{nên}\qquad \mathrm{d}q - T\,\mathrm{d}S \le 0. $$ {#eq:gib-clausius-turned}

**Một chiếc cốc hở.** Áp suất là áp suất của không khí, và nó không đổi. Khi ấy nhiệt chính là độ biến thiên của enthalpy, $\mathrm{d}q = \mathrm{d}H$. Thay vào:
$$ \mathrm{d}H - T\,\mathrm{d}S \le 0. $$
Vì $T$ không đổi, vế trái là độ biến thiên của một đại lượng duy nhất, $H - TS$.

**Một bình thép.** Thể tích không thay đổi được, nên không có công, và nhiệt chính là độ biến thiên của năng lượng, $\mathrm{d}q = \mathrm{d}U$. Khi ấy
$$ \mathrm{d}U - T\,\mathrm{d}S \le 0, $$
và vế trái là độ biến thiên của $U - TS$.

**Kết quả.** Nếu không ai can thiệp, một hệ để ngoài không khí chỉ đi được theo chiều làm $H - TS$ nhỏ đi, còn một hệ trong bình thép chỉ đi được theo chiều làm $U - TS$ nhỏ đi:
$$ \mathrm{d}G \le 0 \ \text{khi } T, p \text{ không đổi}; \qquad \mathrm{d}A \le 0 \ \text{khi } T, V \text{ không đổi}. $$ {#eq:gib-both-fall}
Khi hệ đứng yên thì có dấu bằng. Đại lượng ấy đã đến giá trị thấp nhất của nó.
:::

Bạn đã biết đại lượng thứ nhất từ tập P2. Ở đây nó có một chứng minh không cần đến nguyên tử, và nó có thêm một người em.

::: definition def:gib-gibbs-energy (Năng lượng Gibbs) {lean="none: một định nghĩa, không có gì để chứng minh"}
$G = H - TS$. Nó là một hàm trạng thái. Ở nhiệt độ và áp suất không đổi, $\Delta G = \Delta H - T\,\Delta S$.
:::

::: definition def:gib-helmholtz-energy (Năng lượng Helmholtz) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Năng lượng Helmholtz** là $A = U - TS$. Nó là một hàm trạng thái. Ở nhiệt độ không đổi, $\Delta A = \Delta U - T\,\Delta S$.
:::

@fig:gib-a-or-g cho thấy khi nào hỏi năng lượng nào. Hãy nhìn thành bình, đừng nhìn chất ở trong. Nếu thành bình nhường được và không khí ép lên nó, hãy hỏi $G$. Nếu thành bình cứng, hãy hỏi $A$. Nhà hoá học phần lớn làm việc với bình hở, nên các bảng ghi $G$. Người đốt một mẫu trong bình thép, hoặc tính toán với một cái hộp phân tử có kích thước cố định, thì cần $A$. Chữ cái này lấy từ một từ tiếng Đức, *Arbeit*, nghĩa là công, và @sec:gib-most-work cho thấy vì sao.

::: figure fig:gib-a-or-g {fig=p3-06-a-or-g width=0.85}
Thành bình quyết định. Trong cốc hở, áp suất cố định và $G$ giảm. Trong bình cứng, thể tích cố định và $A$ giảm.
:::

Bây giờ hãy nhân tổng của hai chiếc túi với $-T$. Với túi lạnh, $-298{,}15 \times 0{,}0225 = -6{,}71$ kJ. Với túi nóng, $-298{,}15\times1{,}2448 = -371{,}1$ kJ. Đó là các giá trị của $\Delta G^\circ$, chỉ khác do làm tròn: −6,72 kJ và −371,1 kJ. Vậy $\Delta G$ không phải là một loại năng lượng mới nằm đâu đó trong chiếc túi. Nó là entropy của tất cả, nhân với $-T$. Đơn vị là jun, còn chuyện nó kể là định luật thứ hai. @fig:gib-room-pays vẽ cả hai phần thành cột.

::: figure fig:gib-room-pays {fig=p3-06-room-pays width=1 interactive=room-pays}
Cả hai cuốn sổ cho bốn biến đổi ở 25 °C, mỗi biến đổi cho một mol. Cột trái là hệ, cột giữa là căn phòng, cột phải là tổng của chúng. Bên dưới là tổng nhân với $-T$, tức là $\Delta G^\circ$.
:::

## Bốn trường hợp {#sec:gib-four-cases}

Nhiệt độ đứng trước $\Delta S$ chứ không đứng trước $\Delta H$. Vì vậy một biến đổi có thể được phép khi lạnh và bị cấm khi nóng, hoặc ngược lại. Hãy coi $\Delta H$ và $\Delta S$ là không đổi. Khi ấy $\Delta G$ theo $T$ là một đường thẳng. Nó bắt đầu ở $\Delta H$ tại 0 K, và độ dốc của nó là $-\Delta S$. @fig:gib-four-cases có bốn kiểu đường thẳng.

::: figure fig:gib-four-cases {fig=p3-06-four-cases width=1}
Bốn cách chọn dấu, bốn đường thẳng. Biến đổi xảy ra được ở chỗ đường thẳng nằm dưới số không. Hai đường cắt mức không, một đường không bao giờ xuống tới đó, và một đường luôn nằm dưới.
:::

Ở chỗ một đường cắt mức không, hai chiều cân bằng với nhau:

$$ T = \frac{\Delta H}{\Delta S}. $$ {#eq:gib-turning}

Với nước đá đang tan, con số này là $6007/21{,}99 = 273{,}2$ K, đúng như phải thế. Với túi lạnh, nó sẽ là $25690/108{,}7 = 236$ K. Đừng đem con số này đến tủ đông: ở nhiệt độ ấy, nước trong túi đã thành nước đá, và hai giá trị kia thuộc về 25 °C. Công thức nói rằng chiếc túi sẽ thôi làm việc ở đâu đó trong cái lạnh. Nó không nói ở đâu.

## Cái vòng tròn nhỏ {#sec:gib-standard-or-actual}

Còn một điều nữa phải tách bạch. $\Delta G^\circ$ là con số trong bảng. Nó thuộc về một biến đổi mà mọi thứ đều ở trạng thái chuẩn, với 1 mol mỗi ion trong một lít. $\Delta G$ là con số của chiếc túi của bạn ngay lúc này. @fig:gib-standard-or-actual theo dõi một chiếc túi. Lúc đầu trong nước có ít ion, và $\Delta G$ thấp hơn $\Delta G^\circ$ nhiều. Trong khi muối tan, $\Delta G$ tăng lên. Khi tinh thể thôi không tan nữa thì nó bằng không, dù bảng ghi gì đi nữa.

::: figure fig:gib-standard-or-actual {fig=p3-06-standard-or-actual width=1}
Một chiếc túi, một $\Delta G^\circ$, và một $\Delta G$ thay đổi. Các giá trị cho dung dịch loãng dùng quy tắc của tập P2 cho những ion không để ý đến nhau.
:::

Vậy $\Delta G^\circ$ là một con số cho một phương trình ở một nhiệt độ, và nó có thể lớn hơn không với một biến đổi đang xảy ra. Chiều của biến đổi phụ thuộc vào $\Delta G$ không có vòng tròn. Chương 12 nối hai đại lượng này bằng một công thức, và từ đó làm ra một hằng số cân bằng.

::: check chk:gib-room
1. @fig:gib-check-hot-or-cold có bốn biến đổi. Biến đổi nào tự xảy ra ở 25 °C? Ở biến đổi nào trong số đó căn phòng mất entropy?
2. Một hỗn hợp khí phản ứng trong một bình thép kín đặt trong bể 25 °C. Đại lượng nào giảm, $G$ hay $A$?
3. Một biến đổi có $\Delta H < 0$ và $\Delta S < 0$. Làm nóng nó lên có giúp gì không?
4. "Chiếc túi đã mất 6,72 kJ năng lượng Gibbs, vậy ở đâu đó phải có 6,72 kJ nhiệt." Sai ở đâu?
:::

::: figure fig:gib-check-hot-or-cold {fig=p3-06-check-hot-or-cold width=0.85}
Bốn biến đổi ở 25 °C, cho câu tự kiểm tra ở trên.
:::

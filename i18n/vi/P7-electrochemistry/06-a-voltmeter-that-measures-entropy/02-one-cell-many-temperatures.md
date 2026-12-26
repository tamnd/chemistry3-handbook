---
title: Một cái pin, nhiều nhiệt độ
source: content/P7-electrochemistry/06-a-voltmeter-that-measures-entropy/02-one-cell-many-temperatures.md
source_hash: 5e8c303a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai chấm cho một độ dốc. Bảng năm 1954 có điện áp chuẩn ở mười ba nhiệt độ từ 0 đến 60 °C, mỗi bước năm độ [@bates1954]. Mười ba chấm nói được gì mà hai chấm không nói được?

## Đường thẳng bị cong {#sec:ent-line-that-bends}

::: figure fig:ent-table-of-one-cell {fig=p7-06-table-of-one-cell width=1}
Điện áp chuẩn của pin hydrogen với silver chloride từ 0 đến 60 °C. Đường thẳng là đường có tổng bình phương nhỏ nhất. Số liệu từ [@bates1954].
:::

Các chấm trong @fig:ent-table-of-one-cell trông như một đường thẳng, và độ dốc của đường ấy cho −64,7 J/(K mol). Như vậy đã tốt chưa? Hãy trừ đường thẳng đi rồi xem còn lại gì.

::: figure fig:ent-what-is-left-over {fig=p7-06-what-is-left-over width=1}
Phần còn lại khi bạn trừ một đường khớp khỏi mười ba điện áp. Nét đứt: một đường thẳng để lại một cái cung, từ −1,7 đến +0,9 mV. Nét liền: một đường cong bậc hai để lại chưa đến 0,12 mV. Tính từ [@bates1954].
:::

Một cái cung không phải là lỗi đọc số. Lỗi thì nhảy lên nhảy xuống, còn cái cung thì có trật tự. Điện áp *cong*. Vậy độ dốc thay đổi theo nhiệt độ, và cùng với nó là entropy của phản ứng: ở 0 °C là −48 J/(K mol), ở 25 °C là −62 và ở 60 °C là −81.

Bạn đã biết điều này từ Tập P3. Entropy của một phản ứng thay đổi khi hai bên có nhiệt dung khác nhau. Vậy độ cong là một nhiệt dung. Các chấm có ba chuyện để kể: cao bao nhiêu (một năng lượng Gibbs), dốc bao nhiêu (một entropy) và cong bao nhiêu (một nhiệt dung).

## Bốn đại lượng từ một đường cong {#sec:ent-four-quantities}

::: derivation der:ent-enthalpy (Nhiệt của một phản ứng từ các điện áp) {lean="none: hai định nghĩa và một đạo hàm"}
*Chiều cao.* $\Delta G = -zFE$.

*Độ dốc.* $\Delta S = zF\,\dfrac{\mathrm{d}E}{\mathrm{d}T}$.

*Tổng.* Ở một nhiệt độ thì $\Delta H = \Delta G + T\Delta S$. Vậy
$$ \Delta H = -zF\left(E - T\frac{\mathrm{d}E}{\mathrm{d}T}\right). $$ {#eq:ent-enthalpy}

*Độ cong.* Nhiệt dung là độ dốc của $\Delta H$, theo @eq:tab-kirchhoff. Hãy lấy đạo hàm của dòng cuối. Các đạo hàm bậc nhất triệt tiêu, và còn lại một số hạng:
$$ \Delta C_p = zFT\,\frac{\mathrm{d}^2E}{\mathrm{d}T^2}. $$ {#eq:ent-heat-capacity}
:::

Dòng thứ ba là quy tắc của Gibbs và Helmholtz tính bằng vôn, và bạn đã biết nó dưới tên @eq:gib-gibbs-helmholtz. Nó cho nhiệt của một phản ứng chưa hề chạy.

::: example ex:ent-whole-table (Bốn con số từ mười ba con số)
*Đường cong.* Gọi $x$ là nhiệt độ trừ 25 °C, tính bằng kelvin. Đường cong bậc hai có tổng bình phương nhỏ nhất là
$$ E^\circ = \qty{222.37}{} - \qty{0.6424}{}\,x - \qty{0.002822}{}\,x^2 \quad\text{tính bằng mV}. $$
Chỉ số "khớp" nói rằng một giá trị đến từ đường cong này, không phải từ một bảng nhiệt phản ứng.

*Chiều cao ở 25 °C.* $\Delta G^\circ_\text{khớp} = -96{\,}485\times0{,}22237 = \qty{-21.46}{kJ/mol}$.

*Độ dốc ở 25 °C.* −0,6424 mV/K, nên $\Delta S^\circ_\text{khớp} = \qty{-62.0}{J/(K.mol)}$.

*Tổng.* $\Delta H^\circ_\text{khớp} = -21{,}46 - 298{,}15\times0{,}0620 = \qty{-39.9}{kJ/mol}$.

*Độ cong.* Đạo hàm bậc hai là $2\times(-0{,}002822)$ mV/K². Vậy $\Delta C_{p,\text{khớp}}^\circ = 96{\,}485\times298{,}15\times(-5{,}644\times10^{-6}) = \qty{-162}{J/(K.mol)}$.
:::

(Bảng có 222,34 mV ở 25 °C, còn đường cong có 222,37. Đường cong nghe cả mười ba chấm, không chỉ một chấm.)

Một nhiệt dung, lấy từ một vôn kế. Dấu của nó là âm, nghĩa là các ion trong nước làm cho dung dịch *dễ* ấm lên hơn so với các phần của nó trước kia. Lí do thường được nêu ra lại là phần nước bị giữ: các ion làm thay đổi lượng nhiệt mà nước quanh chúng có thể thu vào.

## Mỗi đại lượng chắc đến đâu? {#sec:ent-how-sure}

Máy tính in mười chữ số cho mỗi con số. Bạn tin được chữ số nào? Đừng hỏi phép khớp. Hãy hỏi kết quả của bạn sẽ ra sao khi bạn làm một cách khác cũng hợp lí như thế.

::: figure fig:ent-points-far-apart {fig=p7-06-points-far-apart width=1}
Chỗ sai của một entropy lấy từ hai lần đọc, mỗi lần sai 0,05 mV. Đường đi xuống: lỗi đọc số. Đường đi lên: độ cong, nếu cả hai lần đọc nằm về một phía của 25 °C. Nếu 25 °C ở chính giữa thì độ cong không gây hại. Số tính ra.
:::

**Hai lần đọc.** Lấy chúng cách nhau mười độ, thì lỗi đọc số cho chỗ sai 0,7 J/(K mol). Lấy chúng xa nhau hơn, chỗ sai này giảm. Nhưng bây giờ độ cong cản đường bạn: độ dốc thuộc về *điểm giữa* của hai nhiệt độ. Từ 20 và 30 °C bạn được −63,0, từ 10 và 40 °C được −62,2 và từ 0 và 50 °C được −61,9. Các cặp này có 25 °C ở giữa. Từ 0 và 60 °C bạn được −64,4, và đó là entropy ở 30 °C.

Vậy hãy đặt hai bể nước ở hai phía của nhiệt độ mà bạn cần, và cách nhau xa nhất mà cái pin cho phép.

**Cả mười ba.** Hãy đổi một điều gì đó rồi nhìn:

| Chúng tôi đã đổi gì | $\Delta G^\circ$, kJ/mol | $\Delta S^\circ$, J/(K mol) | $\Delta H^\circ$, kJ/mol | $\Delta C_p^\circ$, J/(K mol) |
| --- | --- | --- | --- | --- |
| không đổi gì | −21,46 | −62,0 | −39,9 | −162 |
| một đường cong bậc ba | −21,46 | −62,5 | −40,1 | −170 |
| bỏ 0, 5 và 10 °C | −21,45 | −62,5 | −40,1 | −151 |
| bỏ 50, 55 và 60 °C | −21,46 | −62,1 | −40,0 | −172 |

Chiều cao hầu như không nhúc nhích. Độ dốc xê dịch nửa đơn vị, và tổng xê dịch 0,2 kJ/mol. Độ cong xê dịch mười đơn vị và hơn nữa. Mỗi lần lấy đạo hàm, bạn mất vài chữ số.

::: figure fig:ent-how-sure {fig=p7-06-how-sure width=1}
Bốn đại lượng ở 25 °C với một độ không đảm bảo thật thà, và cũng độ không đảm bảo ấy tính bằng phần trăm. Một bảng điện áp cho năng lượng Gibbs đúng đến một phần nghìn, và nhiệt dung đúng đến một phần mười.
:::

**Điều phép thử này không thấy.** Mọi lần đọc có thể cùng sai. Giả sử acid hơi loãng quá, và mỗi điện áp cao hơn 0,2 mV. Khi ấy $\Delta G$ và $\Delta H$ xê dịch 0,02 kJ/mol, còn độ dốc và độ cong không hề nhúc nhích. Một chỗ sai như nhau ở mọi nhiệt độ thì không làm hại entropy.

## So với các bảng {#sec:ent-against-the-tables}

Các bảng của Cục Tiêu chuẩn Quốc gia Hoa Kỳ có cùng bốn đại lượng này [@wagman1968; @wagman1969]. Hãy nhìn cả hai hàng, và nhìn độ không đảm bảo của chúng ta.

| Ở 25 °C | $\Delta G^\circ$, kJ/mol | $\Delta S^\circ$, J/(K mol) | $\Delta H^\circ$, kJ/mol | $\Delta C_p^\circ$, J/(K mol) |
| --- | --- | --- | --- | --- |
| từ các điện áp | −21,46 ± 0,02 | −62,0 ± 0,5 | −39,9 ± 0,2 | −162 ± 15 |
| từ các bảng | −21,46 | −62,5 | −40,1 | −176 |

::: figure fig:ent-against-the-tables {fig=p7-06-against-the-tables width=1}
Khoảng cách giữa giá trị của chúng ta và các bảng, đo bằng chính độ không đảm bảo của chúng ta. Cả bốn nằm trong dải rộng một độ không đảm bảo, và entropy nằm ở mép dải. Tính từ [@bates1954; @wagman1968; @wagman1969].
:::

Cả bốn phù hợp trong phạm vi độ không đảm bảo của chúng ta. Thế là tốt, nhưng đừng nói "đã chứng minh". Những bảng như vậy cân nhắc nhiều loại phép đo, và điện áp của các pin có thể nằm trong số đó. Chúng tôi không lần theo xem những phép đo nào đã đi vào bảng. Và độ không đảm bảo là của chúng tôi, lấy từ trò chơi nhỏ ở trên.

Dù vậy, hãy nghĩ về những gì đứng trong cột thứ hai. Một hàng đến từ các vôn. Hàng kia đến từ các bảng entropy, và ở đó nhiệt dung ở gần độ 0 tuyệt đối đóng góp phần lớn (@def:low-standard-entropy). Một sợi dây và một cái máy lạnh nói cùng một điều.

::: figure fig:ent-check-how-sure {fig=p7-06-check-how-sure width=1}
Cho câu hỏi 2. Một trong mười ba điện áp bị đọc sai 1 mV, rồi mọi thứ được khớp lại. Các cột cho biết độ lớn của mỗi đại lượng tăng hay giảm bao nhiêu phần trăm.
:::

::: check chk:one-cell-many-temperatures
1. Đường thẳng cho −64,7 J/(K mol). Đó là entropy đúng ở nhiệt độ nào? Vì sao lại là nhiệt độ ấy?
2. Trong ba trường hợp của @fig:ent-check-how-sure, trường hợp nào là lần đọc sai ở 0 °C, trường hợp nào ở 30 °C và trường hợp nào ở 60 °C? Bạn thấy điều đó bằng cách nào?
3. Chỗ sai của $\Delta S^\circ$ là 0,5 J/(K mol). Nó gây ra gì cho $\Delta H^\circ$?
4. Nhiệt kế chỉ cao hơn 1 K ở mọi nhiệt độ. $\Delta S^\circ$ và $\Delta C_p^\circ$ xê dịch bao nhiêu?
:::

---
title: Chu trình
source: content/O3-physical-organic-chemistry/04-acidity-in-any-solvent/04-the-cycle.md
source_hash: 0fd9061b
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước nói một đằng, pha khí nói một nẻo. Bên nào đúng? Cả hai. Giữa hai bên là việc mà dung môi làm, và việc ấy tính được. Ta không cần định luật mới. Định luật cũ là đủ: một năng lượng Gibbs không phụ thuộc vào đường đi.

## Đi đường vòng {#sec:sup-cycle}

Một acid ở trong chất lỏng cho proton sang chất lỏng. Đó là đường thẳng. Bây giờ hãy đi đường vòng. Trước hết kéo phân tử HA từ chất lỏng ra pha khí. Rồi tách nó ra ở đó. Rồi đưa proton và anion trở lại chất lỏng.

::: figure fig:sup-cycle {fig=o3-04-acid-cycle width=1}
Hai con đường từ acid nguyên vẹn ở trong chất lỏng đến hai ion của nó ở trong chất lỏng. Đường dưới là đường của cái bình. Đường trên đi qua pha khí. Hai đường phải tốn như nhau.
:::

::: law law:sup-solvent-cycle (Chu trình của một acid) {evidence=lab:sup-one-acid-three-places lean="none: định luật Hess cho năng lượng Gibbs, từ P2"}
Gọi $\Delta G_\mathrm{s}(\mathrm{X})$ là năng lượng Gibbs toả ra hay phải tốn khi X đi từ pha khí vào dung môi. Khi đó
$$ \Delta G^\circ(\text{chất lỏng}) = \Delta G_\mathrm{acid} + \Delta G_\mathrm{s}(\ce{H+}) + \Delta G_\mathrm{s}(\ce{A-}) - \Delta G_\mathrm{s}(\ce{HA}), $$ {#eq:sup-cycle}
và $\Delta G^\circ(\text{chất lỏng}) = RT\ln 10 \times \mathrm{p}K_\mathrm{a}$ trong chất lỏng ấy.
:::

Các giá trị $\Delta G_\mathrm{s}$ của ion rất lớn và mang dấu âm. Nhờ vậy mà 1573 kJ/mol của methanol trong pha khí co lại còn 88 trong nước: chất lỏng trả lại gần hết, trước hết là cho proton. Nhưng phần của proton lớn bao nhiêu, và phần của anion lớn bao nhiêu? Bạn không thể lấy riêng một ion ra khỏi chất lỏng rồi cân nó, và những bảng chia được cái tổng ấy đều đã thêm một giả thiết.

Có một lối đi vòng qua chỗ khó này, và đó là bước có ích nhất của chương. *Hãy so hai acid trong cùng một chất lỏng.* Proton trong hai tổng thì như nhau, nên nó triệt tiêu:
$$ \qty{5.71}{kJ/mol} \times (\mathrm{p}K_1 - \mathrm{p}K_2) = \delta\Delta G_\mathrm{acid} + \delta\Delta G_\mathrm{s}(\ce{A-}) - \delta\Delta G_\mathrm{s}(\ce{HA}). $$ {#eq:sup-difference}
Ở đây lần nào δ cũng nghĩa là "acid 1 trừ acid 2". Vế trái là điều cái bình nói, còn số hạng đầu ở vế phải là điều pha khí nói. Phần còn lại là dung môi.

::: example ex:sup-alcohols-turn (Dung môi đã làm gì với các alcohol)
*Trong DMSO, methanol có 29,0 và* tert*-butanol có 32,2. Trong pha khí,* tert*-butanol dẫn trước 26 kJ/mol, theo một bài báo đã đo cả hai [@deturi1999]. DMSO giữ methoxide tốt hơn anion của* tert*-butanol bao nhiêu?*

*Lời giải.* Trong DMSO, methanol dẫn trước $3{,}2 \times 5{,}71 = 18$ kJ/mol. Trong pha khí, nó thua 26. Để đổi −26 thành +18, dung môi phải giữ methoxide tốt hơn $26 + 18 = 44$ kJ/mol.

*Trong nước.* Methanol dẫn trước $3{,}7 \times 5{,}71 = 21$ kJ/mol. Vậy nước giữ methoxide tốt hơn $26 + 21 = 47$ kJ/mol.

*Điều này chắc đến đâu?* Ta đã trộn một nhiệt trong pha khí với các năng lượng Gibbs trong chất lỏng, và ta đã coi hai alcohol trung hoà được giữ tốt như nhau. Với nước thì điểm thứ hai kiểm tra được. Theo hằng số của hai chất hơi trên mặt nước [@linstrom2026], methanol được giữ tốt hơn 2,5 kJ/mol, và điều này đưa 47 lên 50. Những bài báo khác có 23 và 29 kJ/mol cho pha khí. Vậy hãy nói "40 đến 50 kJ/mol", đừng nói "44,2".
:::

::: figure fig:sup-turns {fig=o3-04-solvent-turns-the-order width=1}
Hai anion trong pha khí, trong DMSO và trong nước, mỗi anion tính từ alcohol của chính nó. Trong pha khí, anion to nằm thấp hơn. Cả hai chất lỏng kéo anion nhỏ xuống nhiều hơn, và thứ tự đảo lại.
:::

Bây giờ hãy so hai kết quả của ví dụ, 44 và 47. Chúng gần như bằng nhau! Thế mà nước có OH còn DMSO thì không. Ở Mục 4.2, liên kết hydrogen là tất cả, còn ở đây dường như có nó hay không cũng vậy. Sao lại thế được?

Cả hai câu đều đúng, vì chúng nói về hai câu hỏi khác nhau. *Nước so với DMSO* hỏi liên kết hydrogen đáng giá bao nhiêu, và với hai anion này thì nó đáng giá gần như nhau: độ dời của chúng là 13,5 và 13,0 đơn vị. *Nhỏ so với to* hỏi một dung môi, bất kể loại nào, đến gần dấu trừ được bao nhiêu. Trong anion của *tert*-butanol, ba nhóm methyl đứng chắn đường (@fig:sup-turns). Ở đây chính sự cồng kềnh quyết định. Một mô hình với hai quả cầu cho thấy chẳng cần gì hơn: một điện tích trong quả cầu 2,0 Å được lợi 343 kJ/mol trong nước, và trong quả cầu 2,3 Å thì được lợi 298. Một phần ba ångström đáng giá 45 kJ/mol.

Vậy đây là câu trả lời cho câu hỏi ở trang đầu. Nước không làm cho methanol tốt lên. Nó giữ anion nhỏ tốt đến mức anion to bị bỏ lại phía sau.

## Liên kết, electron, dung môi {#sec:sup-three-costs}

Chu trình còn lùi được thêm một bước. Trong pha khí, cũng có thể tách một acid theo ba bước. Bẻ liên kết, và bạn có hai nguyên tử. Lấy electron của nguyên tử hydrogen. Đưa nó cho nguyên tử kia. Vậy
$$ \Delta H_\mathrm{acid} = D(\ce{H-A}) + E_\mathrm{i}(\ce{H}) - E_\mathrm{ea}(\ce{A}). $$ {#eq:sup-three-costs}
Số hạng ở giữa, 1312 kJ/mol, thì với acid nào trên đời cũng như nhau. Cái khác nhau là liên kết $D$ và năng lượng mà A toả ra khi nhận một electron, tức là [[electron-affinity]] $E_\mathrm{ea}$ của nó. Với bốn acid của các halogen thì mọi thứ đã được đo [@linstrom2026]. (Hydrogen fluoride có thể gây chết người khi chạm vào da, khi nuốt phải hoặc hít phải [@pubchem2026].)

| Acid | Liên kết | + 1312 − electron | = trong pha khí | Đo được | p$K_\mathrm{a}$ |
| ------ | ------ | ------------ | ------------ | ------------ | ------ |
| HF | 571 | −328 | 1555 | 1555 | 3,2 |
| HCl | 432 | −349 | 1395 | 1395 | −7,3 |
| HBr | 366 | −325 | 1354 | 1354 | −9,8 |
| HI | 298 | −295 | 1315 | 1315 | −10,3 |

Trừ cột cuối, mọi con số đều tính bằng kJ/mol. Các tổng và các giá trị đo được khớp nhau trong khoảng 1 kJ/mol. Nhờ thế mà cái thang của Mục 4.3 đứng vững được trên mặt đất.

::: figure fig:sup-costs {fig=o3-04-three-costs-of-an-acid width=1}
Ba cái giá của bốn acid, đều tính từ hydrogen iodide. Liên kết làm cho HF yếu. Electron giúp nó một chút. Nước giúp nó nhiều hơn hẳn, mà vẫn chưa đủ. Ba cột của HF cộng lại được 80 kJ/mol chứ không phải 77, vì hai cột đầu là nhiệt còn cột thứ ba là năng lượng Gibbs.
:::

Nhiều người nói HF yếu *vì fluorine giữ quá chặt*, hoặc HF đáng lẽ phải mạnh *vì fluorine quá tham*. Các cột cho bạn biết mỗi lí lẽ đáng giá bao nhiêu. Electron đến với fluorine và đến với iodine thì được lợi gần như nhau, 328 và 295. Liên kết thì hơn kém nhau 272. Vậy trong pha khí, HF thua HI rất xa, 236 kJ/mol năng lượng Gibbs. Rồi nước đến. Nó giữ ion fluoride nhỏ tốt hơn nhiều so với ion iodide to, và trả lại 159. Còn lại 77 kJ/mol, tức là 13,5 đơn vị: 3,2 so với −10,3. P2 đã cho thấy liên kết (@ex:pro-hf-hi). Bây giờ bạn biết thêm hai cái giá kia.

## Mỗi lần một phân tử nước {#sec:sup-one-water}

Giữa pha khí và chất lỏng có một vùng đất không người, và ta có thể đi vào đó từng bước một. Hãy để một phân tử nước đến với một ion trong pha khí và đo nhiệt. Rồi để phân tử tiếp theo đến.

::: figure fig:sup-half {fig=o3-04-half-solvated width=1}
Nhiệt mà mỗi phân tử nước mới toả ra khi đến với một ion trong pha khí [@linstrom2026]. Đường nét đứt là nhiệt mà một phân tử toả ra khi nhập vào nước lỏng.
:::

Phân tử nước đầu tiên đến với hydroxide toả ra 113 kJ/mol, hơn bốn lần một liên kết hydrogen trong nước đá. Với methoxide là khoảng 100, và với ion chloride to hơn là khoảng 60. Rồi các con số giảm. Những phân tử đến trước đã chiếm các chỗ tốt nhất, và chúng đẩy nhau. Đến khi nào thì chúng không còn đặc biệt nữa? Một phân tử nhập vào nước lỏng toả ra 44,0 kJ/mol (@ex:sti-surface-molecule). Chloride chạm đến đường này ở phân tử nước thứ tư, methoxide ngay sau phân tử thứ tư, còn hydroxide ở phân tử thứ bảy. Từ đó trở đi, phân tử tiếp theo được lợi từ ion không hơn gì từ bất cứ phân tử nước nào khác.

Vậy phần lớn sự giúp đỡ đến từ mấy phân tử đầu tiên. Trên trang web, bạn có thể cầm một ion như thế trong tay (@fig:sup-shell).

::: figure fig:sup-shell {fig=o3-04-solvent-shell-turn width=1 interactive=solvent-shell-turn}
Methoxide với ba phân tử nước. Mỗi phân tử chĩa một nguyên tử hydrogen vào nguyên tử oxygen mang dấu trừ. Mô hình này dựng bằng tay, với khoảng cách 1,7 Å giữa H và O. Hãy xoay nó và tìm phía còn chỗ cho phân tử thứ tư. Trên trang web, bạn có thể thêm phân tử ấy vào, hoặc bỏ tất cả đi.
:::

::: pitfall pit:sup-not-one-ion (Điều chu trình không nói được)
Chu trình cho bạn các tổng và các hiệu. "Nước giữ methoxide với 400 kJ/mol" là một câu mà không chu trình nào cho bạn được, vì proton luôn nằm trong cùng tổng ấy. Nếu một bảng có giá trị như thế, hãy tìm dòng cho biết người ta đã chọn giá trị nào cho proton. Hai bảng với hai lựa chọn thì hơn kém nhau cùng một lượng ở mọi dòng.
:::

::: figure fig:sup-check-cycle {fig=o3-04-check-the-cycle width=1}
Hai acid trong một chất lỏng, thiếu một con số, cho @chk:sup-cycle.
:::

::: check chk:sup-cycle
1. Trong @fig:sup-check-cycle thiếu con số nào?
2. Khi đi từ pha khí sang một chất lỏng, và anion của acid thứ nhất nhỏ hơn nhiều, thì thứ tự của hai acid dịch theo chiều nào?
3. Vì sao năng lượng ion hoá của hydrogen không bao giờ giải thích được vì sao acid này mạnh hơn acid kia?
4. Một người bạn nói: "Trong nước, HF là acid yếu vì nước giữ fluoride kém." Cột nào của bảng trả lời bạn ấy?
:::

---
title: Nhiều ion, một điện áp
source: content/P7-electrochemistry/08-walls-that-choose/03-several-ions-one-voltage.md
source_hash: 3794629a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai con sông chảy vào một cái hồ, và một con sông chảy ra. Mực nước hồ có thể đứng yên suốt nhiều năm, vậy mà không giọt nước nào nghỉ. Một điện áp cũng có thể đứng yên theo cách ấy. Đó là bước đi từ Donnan đến Goldman, và nó cần một câu hỏi mới. Ta không còn hỏi "mỗi ion dừng ở đâu?" Ta hỏi "ở điện áp nào thì mọi dòng ion gộp lại không chở điện tích nào?"

## Hai ion kéo về hai phía {#sec:wal-two-ways}

Hãy lấy những con số tròn của Tập P3 cho một tế bào ở 37 °C.

| | bên trong, mmol/L | bên ngoài, mmol/L | điện áp cân bằng, mV |
| ------------ | ------------ | ------------ | ------------ |
| ion potassium | 100 | 4 | −86,0 |
| ion sodium | 12 | 145 | +66,6 |

Nếu bức tường chỉ cho ion potassium qua, điện áp là −86,0 mV. Nếu nó chỉ cho ion sodium qua, điện áp là +66,6 mV. Bây giờ cả hai cùng qua được.

::: figure fig:wal-two-ions-pull-two-ways {fig=p7-08-two-ions-pull-two-ways width=1}
Một thang điện áp với hai điện áp cân bằng ở hai đầu. Ở bất kì điện áp nào giữa chúng, ion potassium đi ra và ion sodium đi vào. Các mũi tên cho biết dòng tổng cộng của mỗi ion, tính cho một bức tường mà cả hai qua dễ như nhau.
:::

Ở bất kì điện áp nào giữa hai vạch, ion potassium chạy ra và ion sodium chạy vào. Cả hai đều là ion dương. Nếu ion potassium ra nhiều hơn ion sodium vào, bên trong âm thêm. Điều này giữ ion potassium lại và kéo ion sodium vào, cho đến khi hai dòng bằng nhau. Nếu ion sodium vào nhiều hơn, điện áp đi theo chiều ngược lại, và kết cục vẫn thế. Vậy có một điện áp mà ở đó bức tường thôi không nạp nữa:
$$ J_{\ce{K}} + J_{\ce{Na}} - J_{\ce{Cl}} = 0. $$ {#eq:wal-zero-current}
Ở đây $J$ là thông lượng tổng cộng của một ion đi ra khỏi tế bào, tính bằng mol trên mỗi mét vuông và mỗi giây. Chloride mang dấu trừ vì nó chở điện tích âm.

Mất bao lâu để đến đó? Bức tường là một cái kho nhỏ, như bạn đã đếm. Nó đầy trong vài phần nghìn giây (@exr:wal-which-part-is-slow).

::: figure fig:wal-zero-total-current {fig=p7-08-zero-total-current width=1}
Ý tưởng trong một dòng: nhiều dòng ion, một tổng phải bằng không, một điện áp. Chương 12 dùng cùng ý tưởng ấy cho một miếng sắt đang gỉ.
:::

## Một ion qua dễ đến đâu? {#sec:wal-how-easily}

Điện áp nằm đâu đó giữa hai vạch. Ở chỗ nào thì tuỳ mỗi ion qua dễ đến đâu. Ta cần một con số cho điều đó.

::: definition def:wal-permeability (Độ thấm) {lean="none: một định nghĩa"}
Một ion hay một phân tử đi qua một bức tường không có điện áp. Thông lượng tổng cộng của nó đi theo hiệu của hai nồng độ:
$$ J_\mathrm{B} = P_\mathrm{B}\,(c_\mathrm{B}^\mathrm{in} - c_\mathrm{B}^\mathrm{out}). $$ {#eq:wal-permeability}
Hệ số $P_\mathrm{B}$ là [[membrane-permeability>|độ thấm]] của bức tường đối với B, tính bằng m/s.
:::

Độ thấm thuộc về ion *và* về bức tường. Nó gộp hai điều: có bao nhiêu cửa mở, và ion vừa với cửa đến đâu. Nếu tế bào mở thêm cửa cho ion sodium thì $P_{\ce{Na}}$ tăng, còn bản thân ion sodium không hề đổi.

Khi có điện áp, thông lượng không đơn giản như thế, vì điện áp giúp cho một chiều. @fig:wal-flux-against-voltage cho thấy kết quả với hai ion của ta. Mỗi đường cong cắt mức không ở điện áp cân bằng của chính nó. Tổng cắt mức không ở đâu đó giữa hai chỗ ấy, và đó là điện áp của tế bào.

::: figure fig:wal-flux-against-voltage {fig=p7-08-flux-against-voltage width=1}
Thông lượng đi ra của ion potassium và của ion sodium theo điện áp, cùng tổng của chúng, khi ion sodium khó qua hơn một trăm lần. Tổng bằng không ở −78 mV. Tính ở 37 °C với các thông lượng của trường không đổi. Đơn vị là độ thấm của ion potassium nhân 1 mmol/L.
:::

## Phương trình Goldman {#sec:wal-goldman}

Muốn vẽ những đường cong ấy, ta phải biết chuyện gì xảy ra *trong lòng* bức tường. Không ai thấy nó. Năm 1943, David Goldman thử lời đoán đơn giản nhất: ở độ sâu nào điện trường trong tường cũng như nhau, nên điện thế thay đổi theo một đường thẳng [@goldman1943; @wikipediagoldman2026]. Đó là *trường không đổi*. Khi ấy thông lượng của một ion dương có một điện tích là
$$ J = P\,u\,\frac{c^\mathrm{in} - c^\mathrm{out}\,\mathrm{e}^{-u}}{1 - \mathrm{e}^{-u}}, $$ {#eq:wal-flux-plus}
và của một ion âm có một điện tích là
$$ J = P\,u\,\frac{c^\mathrm{in}\,\mathrm{e}^{-u} - c^\mathrm{out}}{1 - \mathrm{e}^{-u}}. $$ {#eq:wal-flux-minus}
Bạn không cần học thuộc. Thay vào đó, hãy thử chúng. Khi $u \to 0$, phân số $u/(1-\mathrm{e}^{-u})$ tiến đến 1, và @eq:wal-permeability trở lại. Còn thông lượng của ion dương bằng không khi $\mathrm{e}^{u} = c^\mathrm{out}/c^\mathrm{in}$, và đó là @eq:pot-balance-voltage. Hai đầu đều đúng. @exr:wal-flux-in-a-field suy ra phần nằm ở giữa.

::: law law:wal-goldman (Phương trình Goldman)
Một bức tường cho $\ce{K+}$, $\ce{Na+}$ và $\ce{Cl-}$ qua với các độ thấm $P_{\ce{K}}$, $P_{\ce{Na}}$ và $P_{\ce{Cl}}$. Tổng dòng điện qua nó bằng không. Khi đó
$$ \Delta\varphi = \frac{RT}{F}\ln\frac{P_{\ce{K}}c_{\ce{K}}^\mathrm{out} + P_{\ce{Na}}c_{\ce{Na}}^\mathrm{out} + P_{\ce{Cl}}c_{\ce{Cl}}^\mathrm{in}}{P_{\ce{K}}c_{\ce{K}}^\mathrm{in} + P_{\ce{Na}}c_{\ce{Na}}^\mathrm{in} + P_{\ce{Cl}}c_{\ce{Cl}}^\mathrm{out}}. $$ {#eq:wal-goldman}
Phương trình đúng cho những ion có một điện tích và không quấy rầy nhau, trong một bức tường có trường không đổi.
:::

::: lean law:wal-goldman
**Máy tính đã kiểm tra điều này.** Lean đưa ba thông lượng của trường không đổi vào tổng. Tổng bằng không ở điện áp của @eq:wal-goldman, và không ở điện áp nào khác. Nó cũng kiểm tra rằng với hai ion dương và không có chloride, điện áp này nằm giữa hai điện áp cân bằng. Các thông lượng thì đưa vào nguyên như thế. Chúng thuộc về một mô hình của bức tường mà chưa ai nhìn được từ bên trong.
:::

::: derivation der:wal-goldman (Từ các thông lượng đến phương trình) {lean="none: biến đổi đại số trên các thông lượng của mô hình"}
Đưa các thông lượng vào @eq:wal-zero-current. Cái nào cũng có cùng thừa số $u/(1-\mathrm{e}^{-u})$, và nó biến mất vì tổng bằng không:
$$ P_{\ce{K}}(c_{\ce{K}}^\mathrm{in} - c_{\ce{K}}^\mathrm{out}\mathrm{e}^{-u}) + P_{\ce{Na}}(c_{\ce{Na}}^\mathrm{in} - c_{\ce{Na}}^\mathrm{out}\mathrm{e}^{-u}) - P_{\ce{Cl}}(c_{\ce{Cl}}^\mathrm{in}\mathrm{e}^{-u} - c_{\ce{Cl}}^\mathrm{out}) = 0. $$
Đưa mọi số hạng có $\mathrm{e}^{-u}$ sang một vế:
$$ P_{\ce{K}}c_{\ce{K}}^\mathrm{in} + P_{\ce{Na}}c_{\ce{Na}}^\mathrm{in} + P_{\ce{Cl}}c_{\ce{Cl}}^\mathrm{out} = \mathrm{e}^{-u}\,(P_{\ce{K}}c_{\ce{K}}^\mathrm{out} + P_{\ce{Na}}c_{\ce{Na}}^\mathrm{out} + P_{\ce{Cl}}c_{\ce{Cl}}^\mathrm{in}). $$
Giải ra $u$, rồi nhân với $RT/F$.
:::

Chloride đứng ngược lại: nồng độ *bên trong* của nó nằm ở tử số. Một ion âm đi vào tác động lên điện áp y như một ion dương đi ra.

Chỉ *tỉ số* của các độ thấm là đáng kể. Làm tất cả lớn gấp mười lần, điện áp vẫn thế. Các dòng ion thì lớn gấp mười, nhưng đó là câu hỏi khác.

## Một phần trăm {#sec:wal-one-in-a-hundred}

::: example ex:wal-one-in-a-hundred (Một chỗ rò nhỏ)
Lấy tế bào trong bảng với $P_{\ce{Na}}/P_{\ce{K}} = 0{,}01$ và không có chloride. Điện áp ở 37 °C bằng bao nhiêu?

$$ \Delta\varphi = \qty{26.73}{}\ \text{mV} \times \ln\frac{4 + \qty{0.01}{}\times145}{100 + \qty{0.01}{}\times12} = \qty{26.73}{} \times \ln\frac{\qty{5.45}{}}{\qty{100.1}{}} = \qty{-77.8}{mV}. $$

Không có ion sodium thì điện áp là −86,0 mV. Vậy chỗ rò một phần trăm làm điện áp dời đi 8 mV.
:::

Câu trả lời cho lời dự đoán là C. Lí do nằm ở tử số. Một phần trăm thì nhỏ, nhưng nó nhân với 145. Kết quả là 1,45, và số này đứng cạnh số 4. *Độ thấm làm việc cùng với nồng độ ở phía mà ion từ đó đến.* Bên ngoài có ít ion potassium, nên một chỗ rò nhỏ của một ion đông đúc trở nên đáng kể. Nếu bạn viết A thì bạn đã so 0,01 với 1. Bạn phải so 1,45 với 4.

::: figure fig:wal-change-the-ease {fig=p7-08-change-the-ease width=1 interactive=p7-change-the-ease}
Điện áp của tế bào khi độ thấm của ion sodium tăng từ một phần mười nghìn đến mười nghìn lần độ thấm của ion potassium. Nó đi từ điện áp cân bằng này đến điện áp cân bằng kia và không bao giờ ra khỏi dải ở giữa. Tính ở 37 °C.
:::

::: example ex:wal-turn-over (Đầu bên kia)
*Dễ như nhau.* Với $P_{\ce{Na}} = P_{\ce{K}}$, điện áp là $26{,}73\times\ln(149/112) = \qty{+7.6}{mV}$. Bức tường thôi không chọn nữa, và chỉ còn lại chỗ chênh nhỏ giữa hai tổng.

*Ion sodium dễ hơn hai mươi lần.* $26{,}73\times\ln(2904/340) = \qty{+57.3}{mV}$.

*Bức tường chỉ cho ion sodium qua.* $26{,}73\times\ln(145/12) = \qty{+66.6}{mV}$.
:::

Hãy đọc @fig:wal-change-the-ease như một câu chuyện: các nồng độ không hề thay đổi, chỉ có cửa mở ra. Điện áp đi hết 150 mV. Dây thần kinh chỉ cần có thế.

## Trường không đổi có thật không? {#sec:wal-constant-field}

Khó mà thật. Bức tường không giống nhau ở mọi độ sâu, và một cánh cửa là lối đi ngoằn ngoèo có điện tích riêng của nó. @fig:wal-constant-field cho thấy giả thiết ấy, và một điện thế thật có thể trông ra sao.

::: figure fig:wal-constant-field {fig=p7-08-constant-field width=1}
Điện thế qua một bức tường. Đường thẳng là giả thiết của Goldman. Đường cong là do chúng tôi tự nghĩ ra, để cho thấy các điện tích trong tường có thể làm gì. Cả hai có cùng hai đầu.
:::

Một mô hình khác đi từ một bức tranh khác. Nó cho mỗi ion một viên pin nhỏ có điện áp cân bằng của ion ấy và một điện trở riêng, tất cả đứng cạnh nhau trong tường. Khi đó điện áp là trung bình của các điện áp cân bằng, và trọng số của mỗi cái là độ dẫn $g$ của nó (một chia cho điện trở):
$$ \Delta\varphi = \frac{g_{\ce{K}}E_{\ce{K}} + g_{\ce{Na}}E_{\ce{Na}} + g_{\ce{Cl}}E_{\ce{Cl}}}{g_{\ce{K}} + g_{\ce{Na}} + g_{\ce{Cl}}}. $$ {#eq:wal-batteries}
Cả hai mô hình đều nói "ở giữa hai đầu, gần ion dễ qua hơn". Chúng khác nhau ở chỗ điện áp dời đi thế nào khi một nồng độ thay đổi. Một điện áp đo được có thể hợp với cả hai. Nó không chứng minh được cái nào.

## Đứng yên chưa phải là cân bằng {#sec:wal-not-equilibrium}

Bây giờ hãy so sánh hai kiểu đứng yên.

::: figure fig:wal-rest-is-not-equilibrium {fig=p7-08-rest-is-not-equilibrium width=1}
Donnan và Goldman đứng cạnh nhau: ở mỗi bên cái gì bằng không, và giữ được như thế thì tốn gì.
:::

Trong gel, từng ion đều nghỉ. Bạn có thể đậy nắp lại và một năm sau mới quay về. Trong tế bào, chỉ cái *tổng* là nghỉ. Ion potassium rò ra và ion sodium rò vào, suốt ngày. Nếu không có ai giúp, cuối cùng các nồng độ sẽ bằng nhau, và điện áp sẽ tắt. Một cái máy ở trong tường, bơm sodium, đưa cả hai trở về. Với mỗi phân tử ATP, nó đưa ba $\ce{Na+}$ ra và hai $\ce{K+}$ vào [@wikipediapump2026].

::: figure fig:wal-who-pays-for-the-leak {fig=p7-08-who-pays-for-the-leak width=1}
Hai chỗ rò và một cái bơm. Các chỗ rò làm ra điện áp. Cái bơm giữ các nồng độ mà nhờ đó mới có rò. Các con số là của một vòng bơm: ba ion sodium ra, hai ion potassium vào.
:::

Ba ra và hai vào: vậy bản thân cái bơm có phải là một nguồn điện áp không? Có, một nguồn nhỏ. Nếu các chỗ rò phải đưa về đúng những gì bơm chuyển đi, thì ion sodium phải rò gấp 1,5 lần ion potassium. Với điều kiện này, tế bào của @ex:wal-one-in-a-hundred cho −80,3 mV chứ không phải −77,8. Vậy cái bơm trực tiếp thêm vào 2,5 mV. Toàn bộ phần còn lại, nó làm gián tiếp, bằng cách giữ ion potassium ở trong và ion sodium ở ngoài.

::: figure fig:wal-check-new-voltage {fig=p7-08-check-new-voltage width=1}
Cho câu hỏi 1. Bốn thay đổi của tế bào có $P_{\ce{Na}}/P_{\ce{K}} = 0{,}01$.
:::

::: check chk:several-ions-one-voltage
1. Với mỗi hàng của @fig:wal-check-new-voltage, hãy nói điện áp đi về phía nào. Rồi xếp các thay đổi theo độ lớn.
2. Một chất độc làm cái bơm dừng lại. Điện áp mất sau một giây, sau vài giờ, hay không bao giờ? Hãy nêu lí do.
3. Mọi độ thấm tăng gấp đôi. Điện áp thay đổi thế nào, và hoá đơn cho cái bơm thay đổi thế nào?
4. Một tế bào ở −70 mV. Ion potassium cân bằng ở −86 mV. Nó đi về phía nào, và nó có đang nghỉ không?
:::

---
title: Mỗi ion một mình
source: content/P7-electrochemistry/01-can-water-carry-a-current/03-ions-that-walk-alone.md
source_hash: 369f54c2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mol hydrochloric acid chở được ít hơn khi quanh nó có ít nước hơn. Vì sao? Và khi đã đủ nước rồi thì nó có thôi tăng không? Câu hỏi thứ hai dễ hơn. Bạn cứ pha acid loãng dần, loãng dần, và theo dõi $\Lambda$.

| $c$, mol/L | 0,1 | 0,01 | 0,001 | 0,0001 |
| --- | --- | --- | --- | --- |
| $\Lambda$, $10^{-4}$ S m²/mol | 391,1 | 411,9 | 421,2 | 424,5 |

Đây là bốn hàng trong bảng của Hamer và DeWane ở 25 °C [@hamer1970, page 24]. Hãy nhìn các bước: 20,8, rồi 9,3, rồi 3,3. Mỗi bước bằng chừng một phần ba bước trước, dù mỗi lần nồng độ giảm đến mười lần. Một phần ba thì gần với $1/\sqrt{10} = 0{,}316$. Ở đây có mùi của căn bậc hai.

## Một đường thẳng {#sec:mob-root-line}

@fig:mob-root-line-hcl vẽ $\Lambda$ theo $\sqrt{c}$. Các điểm ở đầu loãng nằm trên một đường thẳng. Hãy đi theo đường ấy tới mép trái, nơi không còn chút acid nào, và nó có một độ cao: $426{,}0\times10^{-4}$ S m²/mol. Không thí nghiệm nào đứng ở đó, vì trong nước tinh khiết chẳng có gì để đo. Nhưng đường thẳng dẫn đến đó, và cứ mỗi bước, bốn hàng của bảng lại gần 426,0 thêm.

::: figure fig:mob-root-line-hcl {fig=p7-01-root-line-hcl width=1}
Độ dẫn điện mol của hydrochloric acid ở 25 °C theo căn bậc hai của nồng độ. Đường thẳng đi qua ba điểm đầu. Số liệu từ Bảng 11 của [@hamer1970], một công trình của chính phủ Hoa Kỳ, hình do chúng tôi vẽ.
:::

::: law law:mob-root-line (Đường thẳng theo căn bậc hai) {lean="none: một định luật rút ra từ phép đo; Chương 3 cho lí do của nó"}
Trong dung dịch loãng của một chất tách hoàn toàn thành ion, độ dẫn điện mol giảm theo một đường thẳng khi vẽ theo căn bậc hai của nồng độ:
$$ \Lambda = \Lambda^\circ - S\sqrt{c}. $$ {#eq:mob-root}
$\Lambda^\circ$ là *độ dẫn điện mol giới hạn*. $S$ là một số dương, riêng cho từng muối, từng dung môi và từng nhiệt độ.
:::

Friedrich Kohlrausch tìm ra định luật này bằng những phép đo kiên nhẫn trong mấy chục năm cuối thế kỉ 19 [@wikipediamolarconductivity2026]. Ông không có lí do nào cho dấu căn. Ta cũng chưa có. Nhưng ta nói được phải tìm loại lí do nào. Trong nước mặn, quanh mỗi ion có những ion khác, và tính trung bình thì các ion ở gần mang điện tích trái dấu. Chúng níu nó lại. Càng nhiều muối, chúng càng ở gần. Chương 3 tính xem gần đến đâu, và ở đó dấu căn tự hiện ra.

Từ giờ đến đó, đường thẳng là dụng cụ để thoát khỏi đám đông. Ở $c = 0$, quanh mỗi ion chỉ có nước. Những gì nó chở ở đó là phần của riêng nó.

::: pitfall pit:mob-all-points (Lấy hết các điểm không tốt hơn lấy ba điểm)
Bạn có hai mươi hàng số, sao không kẻ đường thẳng qua tất cả? Vì định luật này là định luật của dung dịch loãng. Với chín hàng đầu, tới 1 mol/L, đường thẳng khớp nhất bắt đầu ở 422,7 chứ không phải 426,0. Thêm điểm làm câu trả lời tệ đi. Các hàng trên 0,01 mol/L không nằm rải rác hai bên đường, chúng rời hẳn khỏi đường. Với @lab:mob-hcl-of-1970, bạn sẽ tự tìm ra chỗ ấy.
:::

## Acid rơi xuống vách đá {#sec:mob-cliff}

Bây giờ làm lại với một acid yếu. Bảng năm 1920 có acetic acid ở 18 °C, và ngay bên cạnh là hydrochloric acid [@fowle1920, page 350].

| $c$, mmol/L | 100 | 80 | 30 | 10 |
| --- | --- | --- | --- | --- |
| acetic acid, $\Lambda$ theo $10^{-4}$ S m²/mol | 4,67 | 5,22 | 8,50 | 14,50 |
| phần phân tử đã thành ion | 0,0135 | 0,0150 | 0,0245 | 0,0418 |
| $K_\mathrm{a}$ tính từ đó, $10^{-5}$ mol/L | 1,84 | 1,84 | 1,85 | 1,82 |

Trong cùng bảng ấy, hydrochloric acid 100 mmol/L có 350,6. Vậy acid của giấm chỉ được khoảng một phần bảy mươi lăm. Và trên đường từ 100 xuống 10 mmol/L, acid mạnh tăng thêm 5 phần trăm, còn acid yếu thì tốt lên gấp ba. Trong @fig:mob-strong-and-weak, acid mạnh đi trên một con dốc thoai thoải. Acid yếu nằm bẹp dưới đất rồi leo ngược một vách đá, sát mép hình đến mức không cây thước nào theo được.

::: figure fig:mob-strong-and-weak {fig=p7-01-strong-and-weak width=1}
Hai acid ở 18 °C. Các điểm lấy từ Bảng 422 của [@fowle1920], không còn bản quyền ở Hoa Kỳ. Đường của acid yếu được tính từ hằng số acid của nó. Đặt thước lên các điểm của nó thì sẽ ra một giới hạn sai.
:::

Lí do nằm ở hàng số thứ hai. Chỉ có ion mới mang điện, mà trong một acid yếu, phần lớn phân tử không phải là ion. Khi bạn thêm nước, có thêm phân tử tách ra (@sec:pro-more-water). Vậy ở đây $\Lambda$ đếm xem có bao nhiêu ion, và đám đông gần như không ảnh hưởng gì. Nếu mỗi ion chở được đúng bằng ở giới hạn, thì phần $\alpha$ các phân tử đã tách ra là
$$ \alpha = \frac{\Lambda}{\Lambda^\circ}. $$ {#eq:mob-degree}
Svante Arrhenius đã dùng tỉ số này năm 1887, khi ông khẳng định rằng muối và acid tách ra trong nước mà chẳng cần dòng điện nào [@arrhenius1887, pages 49 to 52]. Hàng thứ ba của bảng kiểm tra điều đó. Từ $\alpha$ bạn tính được hằng số acid, $K_\mathrm{a} = c\,\alpha^2/(1-\alpha)$, và nó không được phụ thuộc vào acid loãng hay đặc. Từ 100 đến 10 mmol/L, nó chỉ thay đổi trong vòng 2 phần trăm.

Nhưng muốn kiểm tra thì phải có $\Lambda^\circ$ của acetic acid, 347,0 ở 18 °C, mà ta vừa nói không cây thước nào tìm ra nó. Con số ấy ở đâu ra?

## Một bức tường gạch {#sec:mob-bricks}

Hãy đoán thử: ở giới hạn, quanh mỗi ion chỉ có nước. Khi ấy nó không thể biết mình đã đến cùng ai. Một ion chloride từ potassium chloride và một ion chloride từ hydrochloric acid là cùng một ion chloride trong cùng một thứ nước. Vậy $\Lambda^\circ$ của một muối phải là tổng của hai phần, mỗi ion một phần, và các phần ấy dùng lại được.

Lời đoán như thế thì kiểm tra được, và @fig:mob-bricks-of-ions cho thấy cách làm. Hãy thay $\ce{K+}$ bằng $\ce{Na+}$ trong các muối chloride. Theo bảng ở 18 °C, giới hạn giảm từ 130,1 xuống 109,0, tức giảm 21,1. Nếu những viên gạch là thật, thì mọi phép thay khác cũng phải khớp. Bảng sau có năm tổng, với các viên gạch ở trang 352 và các giới hạn ở trang 349 và 350 của cùng cuốn sách.

::: figure fig:mob-bricks-of-ions {fig=p7-01-bricks-of-ions width=1}
Bốn bức tường, mỗi bức hai viên gạch, ở 25 °C. Viên gạch $\ce{H+}$ trong acetic acid chính là viên trong hydrochloric acid, còn viên acetate là viên lấy từ muối sodium của nó. Giá trị từ Bảng 424 của [@fowle1920].
:::

| 18 °C, $10^{-4}$ S m²/mol | $\ce{NaCl}$ | $\ce{AgNO3}$ | $\ce{CH3COONa}$ | $\ce{HCl}$ | $\ce{HNO3}$ |
| --- | --- | --- | --- | --- | --- |
| tổng của hai viên gạch | 109,0 | 116,0 | 78,1 | 379,5 | 375,7 |
| giới hạn của chất, từ đường thẳng của chính nó | 109,0 | 115,8 | 78,1 | 379,0 | 377,0 |

Chỗ lệch lớn nhất là 1,3 trên 377. Số đo thời ấy chỉ chính xác đến thế, và những viên gạch đứng vững.

::: law law:mob-independent-ions (Các ion độc lập) {lean="none: một định luật rút ra từ phép đo"}
Trong một dung dịch loãng vô cùng, mỗi loại ion góp phần của riêng nó vào độ dẫn điện mol, và phần này không phụ thuộc vào ion đi cùng:
$$ \Lambda^\circ = \sum_\mathrm{B} \nu_\mathrm{B}\,\lambda^\circ_\mathrm{B}. $$ {#eq:mob-sum}
$\nu_\mathrm{B}$ là số ion loại B trong công thức, và $\lambda^\circ_\mathrm{B}$ là *độ dẫn điện mol giới hạn của ion*.
:::

Định luật này cũng là của Kohlrausch, trong những năm 1875 đến 1879 [@wikipediamolarconductivity2026]. Đây là những viên gạch ta cần, ở 25 °C, tất cả lấy từ trang 352 của [@fowle1920]:

| Ion | $\ce{H+}$ | $\ce{OH-}$ | $\ce{Cl-}$ | $\ce{K+}$ | $\ce{NO3-}$ | $\ce{Ag+}$ | $\ce{Na+}$ | $\ce{CH3COO-}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\lambda^\circ$, $10^{-4}$ S m²/mol | 350 | 192 | 75,5 | 74,5 | 70,6 | 63,5 | 50,9 | 40,8 |

Chúng đã hơn một trăm tuổi, và các bảng mới hơn có khác một chút: 73,5 cho potassium, 50,1 cho sodium và 76,4 cho chloride [@wikipediamolarconductivity2026]. Với $\ce{OH-}$, cùng trang ấy ghi 198,6, tức nhiều hơn 3 phần trăm. Chúng tôi giữ bảng cũ, vì có thể đọc trọn vẹn nó ở tận nguồn. Vậy trong những gì ta tính từ bảng này, hãy tin hai chữ số, và cẩn thận với chữ số thứ ba.

Khi đọc các bảng khác, hãy nhớ hai điều. Một ion có hai điện tích thì với cùng tốc độ sẽ chở gấp đôi, nên có bảng in một *nửa* của $\lambda^\circ$ và gọi đó là "đương lượng". Bảng năm 1920 làm thế: số 60 của calcium trong đó nghĩa là $\lambda^\circ = 120$. Và các tổng không bao giờ cho bạn biết phải chia một bức tường thành hai viên gạch thế nào. Hãy cho mỗi viên gạch dương lớn thêm 10 và mỗi viên gạch âm nhỏ đi 10, mọi tổng vẫn như cũ. Muốn chia thì cần một thí nghiệm kiểu khác, và nó sẽ đến ở @sec:mob-border.

::: example ex:mob-acid-by-addition (Một giới hạn không ai đo được)
$\Lambda^\circ$ của acetic acid ở 25 °C là bao nhiêu?

*Bằng gạch.* $\lambda^\circ(\ce{H+}) + \lambda^\circ(\ce{CH3COO-}) = 350 + 40{,}8 = 390{,}8$, tính theo $10^{-4}$ S m²/mol.

*Cách thứ hai, không cần ion riêng lẻ nào.* Lấy ba chất điện li mạnh ở 18 °C, chất nào cũng có một đường mà cây thước theo được. Hydrochloric acid có $\ce{H+}$ mà ta muốn, và một chloride mà ta không muốn. Sodium acetate có đúng ion âm ta cần, và thừa một sodium. Muối ăn thì có đúng hai ion đang thừa. Vậy
$$ \Lambda^\circ = \qty{379.0}{} + \qty{78.1}{} - \qty{109.0}{} = \qty{348.1}{}. $$
Bảng ghi 347,0, trong ngoặc, vì các tác giả đã tính ra nó. Hai con số của ta lệch nhau 43, và ở đó nhiệt độ lên tiếng: bảy độ.
:::

Bây giờ bạn có mọi thứ mà câu hỏi mở đầu cần.

::: example ex:mob-vinegar (Giấm, rồi giấm loãng gấp mười)
Hệ là giấm ăn có 5 g acetic acid trong 100 mL, ở 25 °C. Đó là 0,83 mol/L. Độ dẫn điện của nó lớn bao nhiêu, và chuyện gì xảy ra khi thêm chín phần nước?

*Các ion.* Với $K_\mathrm{a} = 1{,}74\times10^{-5}$ từ Tập P2, phương trình bậc hai cho $c(\ce{H+}) = 3{,}79\times10^{-3}$ mol/L, và bấy nhiêu ion acetate. Cứ 220 phân tử mới có một phân tử tách ra.

*Độ dẫn điện.* $\kappa = 3{,}79 \times 390{,}8\times10^{-4} = \qty{0.148}{S/m}$, với $c$ tính bằng mol/m³.

*Loãng gấp mười.* 0,083 mol/L cho $c(\ce{H+}) = 1{,}19\times10^{-3}$ mol/L và $\kappa = \qty{0.0466}{S/m}$.

*Tỉ số.* $0{,}0466/0{,}148 = 0{,}31$. Vậy B đúng: khoảng một phần ba. Nước đã lấy khỏi mỗi lít chín phần mười lượng acid, và làm cho phần còn lại tách ra tốt gấp ba. Nói gọn thì $\sqrt{1/10} = 0{,}316$, vì $c(\ce{H+}) \approx \sqrt{K_\mathrm{a}c}$.

*Những gì ta đã bỏ qua.* Giấm thật còn có những chất khác ngoài acid, và các muối trong đó cũng mang điện. Ở 0,83 mol/L, chính acid cũng làm nước thay đổi. Vậy đừng trông chờ chữ số thứ hai.
:::

::: check chk:ions-that-walk-alone
1. @fig:mob-check-missing-brick có ba bức tường. Bức thứ tư cao bao nhiêu?
2. Từ 1 mmol/L xuống 0,25 mmol/L, $\Lambda$ của một muối đến gần giới hạn của nó hơn bao nhiêu lần?
3. Chất lỏng nào có độ dẫn điện lớn hơn: hydrochloric acid 1 mmol/L, hay acetic acid 0,83 mol/L?
4. Một bạn cùng lớp tìm được $\Lambda = 180\times10^{-4}$ S m²/mol cho một acid có $\Lambda^\circ = 390\times10^{-4}$, ở 1 mmol/L. Đó có phải là acid mạnh không? Hãy tính $K_\mathrm{a}$.
:::

::: figure fig:mob-check-missing-brick {fig=p7-01-check-missing-brick width=0.9}
Cho câu hỏi 1. Ba bức tường, và bức thứ tư không ghi độ cao, ở 25 °C. Các con số là độ dẫn điện mol giới hạn, tính theo $10^{-4}$ S m²/mol.
:::

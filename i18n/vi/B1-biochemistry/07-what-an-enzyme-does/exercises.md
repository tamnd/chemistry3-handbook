---
title: Bài tập
source: content/B1-biochemistry/07-what-an-enzyme-does/exercises.md
source_hash: f971e3fa
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả một buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy đoán câu trả lời trước khi tính. Trong một phép ước lượng, lệch ba lần về phía nào cũng vẫn là kết quả tốt. $RT$ là \qty{2.479}{kJ/mol} ở 25 °C và \qty{2.579}{kJ/mol} ở 37 °C. Những con số không ghi nguồn là số tự đặt ra cho trang này hoặc là số của chương này. Mọi việc ở đây đều làm trên giấy.

## Những bước đầu tiên

::: exercise exr:enz-profile-from-table {level=1 kind=computation views=true}
Năng lượng tự do của một phản ứng, tính bằng kJ/mol, lấy S làm mốc 0:

| S | đỉnh khi không có enzyme | ES | đỉnh khi có enzyme | EP | P |
| --- | --- | --- | --- | --- | --- |
| 0 | 95 | −15 | 45 | −22 | −12 |

- *(a)* Vẽ lối đi khi có enzyme vào @fig:enz-problem-profile.
- *(b)* Khi không có enzyme thì ngọn đồi cao bao nhiêu? Với một enzyme đã đầy S thì cao bao nhiêu? Ở 25 °C, enzyme đầy nhanh hơn bao nhiêu lần?
- *(c)* Hãy nhìn cũng hình vẽ ấy từ phía P. Ngọn đồi từ P về S cao bao nhiêu khi không có và khi có enzyme, nếu bạn bắt đầu ở P *tự do*?
- *(d)* Enzyme đã hạ đỉnh xuống bao nhiêu đối với người đi từ S tự do, và bao nhiêu đối với người đi từ P tự do?
:::

::: figure fig:enz-problem-profile {fig=b1-07-problem-profile width=0.95}
Cho @exr:enz-profile-from-table. Lối đi khi không có enzyme đã được vẽ. Các chỗ dành cho ES, đỉnh mới và EP đã được đánh dấu và để trống.
:::

::: exercise exr:enz-factor-energy {level=1 kind=computation}
- *(a)* Một enzyme làm một phản ứng nhanh hơn $10^8$ lần. Đó là bao nhiêu kJ/mol ở 25 °C, và bao nhiêu ở 37 °C?
- *(b)* Một enzyme khác hạ một ngọn đồi xuống \qty{23}{kJ/mol} ở 25 °C. Thừa số của nó là bao nhiêu?
- *(c)* Một liên kết hydrogen trong túi đáng giá \qty{12}{kJ/mol} ở trên đỉnh và không đáng gì ở thung lũng. Thiếu nó thì enzyme chậm đi bao nhiêu lần, ở 25 °C?
:::

::: exercise exr:enz-which-hand {level=1 kind=context views=true}
@fig:enz-problem-hands cho thấy một cái túi nhìn từ trên xuống, với ba chỗ: một chỗ cho $\ce{COO-}$, một chỗ cho $\ce{CH3}$ và một chỗ cho $\ce{NH3+}$. Một phân tử alanine phải nằm trong đó với H hướng lên, về phía bạn. Bên cạnh túi là hai hình vẽ của alanine.

- *(a)* Phân tử nào trong hai phân tử vừa với túi, khi cứ nằm nguyên như trong hình?
- *(b)* Phân tử kia có H ở phía xa. Hãy lật nó trong đầu để H quay về phía bạn. Bây giờ nó có vừa không?
- *(c)* Tay sai chạm được cùng lúc bao nhiêu chỗ trong ba chỗ?
- *(d)* Hãy nhìn cái túi từ *phía dưới*, xuyên qua đáy của nó. Bây giờ bạn đọc ba chỗ ấy theo chiều nào?
:::

::: figure fig:enz-problem-hands {fig=b1-07-problem-hands width=0.95}
Cho @exr:enz-which-hand. Bên trái là cái túi nhìn từ trên xuống. Bên phải là hai hình vẽ của alanine ở pH 7,4. Nét nêm đậm đi về phía bạn, còn nét nêm đứt đi ra xa bạn.
:::

::: exercise exr:enz-find-triad {level=1 kind=data views=true}
@fig:enz-problem-find-triad là bản đồ của một cái túi. Nó cho thấy các nguyên tử ở đầu của sáu mạch bên, với vị trí tính bằng Å. Tất cả nằm trong một mặt phẳng.

- *(a)* Hãy tìm ba mạch bên có thể là một bộ ba xúc tác. Đo hai khoảng cách.
- *(b)* Có hai mạch bên khác cũng ở gần nhau. Vì sao chúng không phải là bộ ba?
- *(c)* Bộ ba có các số 41, 88 và 130. Những con số ấy có giúp bạn tìm ra nó không?
- *(d)* Nhóm C=O của cơ chất nằm ở bên trái serine. Hãy vẽ lại hàng ấy như khi bạn nhìn từ *chỗ đó*, dọc theo hàng. Nhóm nào trong ba nhóm ở gần bạn nhất, và nhóm nào bị khuất sau các nhóm kia?
:::

::: figure fig:enz-problem-find-triad {fig=b1-07-problem-find-triad width=0.95}
Cho @exr:enz-find-triad. Mỗi ô vuông rộng \qty{1}{Å}. Cái túi này tự đặt ra cho trang này.
:::

## Hai ý cùng một lúc

::: exercise exr:enz-cold-and-warm {level=2 kind=computation}
Một enzyme trong nước ép tươi làm nước ép mất ngon dần. Ngọn đồi của nó cao \qty{60}{kJ/mol}, và dưới 30 °C thì nó vẫn cuộn gấp.

- *(a)* Ở 20 °C nó làm việc nhanh hơn ở 10 °C bao nhiêu lần?
- *(b)* Nhanh hơn trong tủ lạnh ở 4 °C bao nhiêu lần?
- *(c)* Ở 20 °C thì sau hai ngày nước ép không còn ngon. Trong tủ lạnh thì được bao lâu?
- *(d)* Một người bạn nói: "Cái lạnh phá hỏng enzyme." Một phòng thí nghiệm làm thế nào để cho thấy điều đó có đúng không?
:::

::: exercise exr:enz-apple-data {level=2 kind=data}
Có người đã làm bài thực hành của chương này trong đầu, và cho màu của mỗi lát một con số, từ 0 là trắng đến 10 là nâu sẫm (@fig:enz-problem-apple-data).

- *(a)* Đĩa nào không hợp với câu "nước ấm làm enzyme ngừng lại"?
- *(b)* Hãy so mười phút đầu của đĩa A và đĩa E. E nhanh hơn bao nhiêu lần?
- *(c)* Hãy đưa ra hai lời giải thích cho đĩa E mà không trái ngược nhau.
- *(d)* Mọi đường cong rồi đều nằm ngang. Hãy nêu hai lí do có thể có.
- *(e)* Để chọn giữa hai lời giải thích của bạn ở câu (c), bạn sẽ thêm một đĩa nào?
:::

::: figure fig:enz-problem-apple-data {fig=b1-07-problem-apple-data width=0.95}
Cho @exr:enz-apple-data. A để nguyên, B giấm, C muối, D dầu ăn, E mười phút trong nước ấm. Các con số là số tự đặt ra cho trang này. Chưa có ai đo chúng.
:::

::: exercise exr:enz-both-rates {level=2 kind=computation}
S biến thành P với $k_\mathrm{f} = \qty{3.0e-7}{1/s}$ và trở về với $k_\mathrm{r} = \qty{1.2e-6}{1/s}$. Một enzyme làm phản ứng nhanh hơn $10^7$ lần. Có ít S và nhiều enzyme, nên @thm:enz-same-equilibrium đúng ở đây.

- *(a)* Khi có enzyme thì hai hằng số tốc độ là bao nhiêu?
- *(b)* Cuối cùng có bao nhiêu phần P, khi không có và khi có enzyme?
- *(c)* Khoảng cách đến điểm cuối giảm một nửa sau $\ln 2/(k_\mathrm{f} + k_\mathrm{r})$. Trong hai trường hợp thì đó là bao lâu?
- *(d)* Người ta bán một chai P tinh khiết. Bạn có cho một chút enzyme này vào chai không?
:::

::: exercise exr:enz-bell-curve {level=2 kind=data}
@fig:enz-problem-bell cho thấy tốc độ của một enzyme ở tám giá trị pH, tính theo phần của tốc độ cao nhất có thể có.

- *(a)* Hãy đọc hai giá trị pH mà ở đó tốc độ bằng một nửa.
- *(b)* Một nhóm phải không có proton của mình, còn một nhóm khác phải có. Giá trị nào thuộc về nhóm nào?
- *(c)* Những mạch bên nào có thể là chúng? Hãy dùng bảng của Chương 3 trong tập này: Asp 3,67; Glu 4,25; His 6,54; Cys 8,55; Tyr 9,84; Lys 10,40.
- *(d)* Không mạch bên nào khớp hẳn. Điều đó cho bạn biết gì về cái túi?
- *(e)* Ở pH 6,5 điểm nằm ở 0,94 chứ không phải 1. Vì sao đường cong không bao giờ tới 1?
:::

::: figure fig:enz-problem-bell {fig=b1-07-problem-bell width=0.95}
Cho @exr:enz-bell-curve. Các điểm tính ra cho một enzyme tự đặt ra cho trang này.
:::

::: exercise exr:enz-change-one-atom {level=2 kind=context views=true}
**Đổi một nguyên tử.** Trong một bộ ba xúc tác, aspartate được thay bằng *asparagine*. Một O của nhóm $\ce{COO-}$ bây giờ là một nhóm $\ce{NH2}$.

- *(a)* Vẽ hàng serine, histidine, aspartate cùng các liên kết hydrogen của nó, ở pH 7,4. Bên dưới, vẽ lại hàng ấy với asparagine.
- *(b)* Histidine mất những gì? Hãy nêu một điều về điện tích và một điều về hướng.
- *(c)* Sự mất mát ấy lộ ra đầu tiên ở màn nào?
- *(d)* Bây giờ enzyme chậm đi hơn 10 000 lần. Ít nhất đó là bao nhiêu kJ/mol?
- *(e)* Serine chẳng thay đổi gì. Nó có còn là một tác nhân nucleophile tốt không?
:::

::: exercise exr:enz-washing {level=2 kind=context}
Một loại bột giặt có một enzyme cắt protein, dành cho vết trứng và vết sữa. Ngọn đồi của nó cao \qty{50}{kJ/mol}, và ở 65 °C thì một nửa đã mở ra.

- *(a)* Một người lanh trí nói: "Ở 90 °C nó làm việc nhanh gấp 27 lần ở 30 °C." Hãy kiểm tra con số. Câu ấy sai ở đâu?
- *(b)* Trong các nhiệt độ 20, 45 và 80 °C, bạn sẽ giặt vết bẩn ở nhiệt độ nào?
- *(c)* Có người muốn giặt ở 20 °C để tiết kiệm năng lượng. Nhà sản xuất nên tìm loại enzyme nào?
- *(d)* Vì sao nên để loại bột giặt này tránh xa áo len lông cừu?
:::

::: exercise exr:enz-stomach {level=2 kind=context}
Pepsin làm việc trong dạ dày ở gần pH 2, còn chymotrypsin làm việc trong ruột ở gần pH 7,4.

- *(a)* Pepsin có một aspartate ở nơi làm việc của nó. Hãy lấy $\mathrm{p}K_\mathrm{a}$ của nó là 3,67. Bao nhiêu phần của nhóm này có proton ở pH 2,0, và bao nhiêu phần ở pH 7,4?
- *(b)* Chymotrypsin cần một histidine không có proton. Hãy lấy 6,54. Bao nhiêu phần đã sẵn sàng ở pH 7,4, và bao nhiêu phần ở pH 2,0?
- *(c)* Thức ăn rời dạ dày và đi vào ruột. Điều gì xảy ra với pepsin đi theo nó, và vì sao đó là điều tốt cho thành ruột?
- *(d)* Pepsin là một protein và nó cắt protein. Vì sao nó không tự cắt mình thành từng mảnh trong một phút?
:::

## Những câu hỏi dài hơn

::: exercise exr:enz-prove-no-shift {level=3 kind=derivation}
@thm:enz-same-equilibrium nói về một đỉnh và ít phân tử cơ chất. Bây giờ hãy làm lại với một cái túi. Các bước là $\mathrm{E} + \mathrm{S} \rightleftharpoons \mathrm{ES}$, $\mathrm{ES} \rightleftharpoons \mathrm{EP}$ và $\mathrm{EP} \rightleftharpoons \mathrm{E} + \mathrm{P}$, với các hằng số cân bằng $K_1$, $K_2$ và $K_3$.

- *(a)* Viết $K_1$, $K_2$ và $K_3$ theo các nồng độ. Hãy chứng tỏ rằng ở cuối $K_1 K_2 K_3 = [\ce{P}]/[\ce{S}]$, và E đã biến mất khỏi biểu thức.
- *(b)* Khi không có enzyme, điểm cuối nằm ở $[\ce{P}]/[\ce{S}] = K$. Vì sao $K_1 K_2 K_3 = K$ phải đúng với *mọi* enzyme của phản ứng này? Hãy dùng các mức năng lượng.
- *(c)* Có người thay đổi cái túi để nó giữ S chặt hơn mười lần. Trong ba hằng số, những hằng số nào có thể để nguyên, và hằng số nào thì không?
- *(d)* Enzyme nhiều bằng cơ chất, và một phần lớn S đang ngồi trong các túi. Tỉ số giữa toàn bộ P và toàn bộ S, cả tự do lẫn bị giữ, có còn là $K$ không?
:::

::: exercise exr:enz-two-groups {level=3 kind=estimation}
Một enzyme được lợi bao nhiêu nếu nó chỉ *đưa hai bên lại gần nhau* và ngoài ra không làm gì khác?

- *(a)* Trong túi, phân tử thứ hai ở đâu đó trong vòng \qty{0.3}{nm} quanh chỗ bị tấn công. Một phân tử trong một quả cầu có bán kính ấy: đó là nồng độ bao nhiêu, tính bằng mol/L?
- *(b)* Trong tế bào, cũng phân tử ấy bơi trong nước với nồng độ \qty{1}{mmol/L}. Trong túi, nó có mặt ở đúng chỗ thường xuyên hơn bao nhiêu lần?
- *(c)* Ở 25 °C, đó là bao nhiêu kJ/mol? So với \qty{58.6}{kJ/mol} của @ex:enz-four-hundred-years.
- *(d)* Khi cắt một protein thì phân tử thứ hai là *nước*, với 55 mol/L. Hiệu ứng này còn lại bao nhiêu?
- *(e)* Phép đếm này bỏ sót một điều có thể làm hiệu ứng lớn hơn. Đó là điều gì?
:::

::: exercise exr:enz-hold-top-catalyst {level=3 kind=context}
Một nhà hoá học làm ra một phân tử bền T trông giống đỉnh của một ngọn đồi. Sau đó người ta tìm được một protein giữ chặt T: một nửa số túi của nó đã đầy khi có \qty{1}{nmol/L} T. Với cơ chất S thì con số ấy là \qty{1}{mmol/L}. Protein này chưa từng gặp S.

- *(a)* Ở 25 °C, nó giữ T tốt hơn S bao nhiêu kJ/mol?
- *(b)* Vì sao có thể nghĩ rằng protein này là một chất xúc tác cho phản ứng của S? Theo bạn, thừa số lớn nhất có thể là bao nhiêu?
- *(c)* Thừa số đo được chỉ là 1000. Hãy nêu hai lí do.
- *(d)* T không phải là cơ chất. Nếu bạn cho thêm T vào một dung dịch có protein này và S, thì phản ứng sẽ ra sao?
:::

::: exercise exr:enz-slice-of-bread {level=3 kind=estimation}
**Bao nhiêu?** Bạn nhai một lát bánh mì, và nó bắt đầu có vị ngọt. Một enzyme trong nước bọt cắt tinh bột. Cứ cho là trong lát bánh có \qty{18}{g} tinh bột, mỗi đơn vị đường ($\ce{C6H10O5}$) cần một nhát cắt, và mỗi enzyme cắt 1000 nhát trong một giây.

- *(a)* Cần bao nhiêu nhát cắt?
- *(b)* Nếu chỉ có *một* phân tử enzyme thì nó cần bao nhiêu năm?
- *(c)* Bao nhiêu phân tử enzyme làm xong việc này trong mười phút? Đó là bao nhiêu micromol?
- *(d)* Enzyme này có \qty{56000}{g/mol}. Đó là bao nhiêu miligam?
- *(e)* Công việc thật thì ít hơn. Giả thiết nào đòi hỏi quá nhiều?
:::

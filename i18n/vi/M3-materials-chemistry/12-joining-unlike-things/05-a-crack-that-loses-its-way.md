---
title: Một vết nứt lạc đường
source: content/M3-materials-chemistry/12-joining-unlike-things/05-a-crack-that-loses-its-way.md
source_hash: ad3381dc
translator: agent:vi-2026-12
reviewed_by: ""
---
Kính thì giòn, và một thứ nhựa cứng vững cũng chẳng khá hơn bao nhiêu. Đứng riêng, mỗi thứ gãy với một cái giá nhỏ cho mỗi mét vuông vết nứt. Những gì ta đã làm chưa giải thích được vì sao chiếc thuyền không gãy. Một định luật về trung bình không giải thích được điều ấy. Câu trả lời phải nằm ở chính vết nứt.

## Những sợi giữ vết thương lại {#sec:ply-threads-that-hold}

::: figure fig:ply-bridge {fig=m3-12-threads-across-a-crack width=1}
Một vết nứt trong nhựa có sợi. Nó đã đi qua các sợi, và phía sau nó các sợi vẫn giữ. Xa phía sau đầu vết nứt, chúng đã tuột ra.
:::

::: definition def:ply-bridging (Bắc cầu) {lean="none: định nghĩa bằng lời"}
Trong **sự bắc cầu qua vết nứt**, các sợi hoặc phiến ở phía sau đầu vết nứt vẫn nối hai mặt của nó và kéo chúng lại với nhau. Muốn mở vết nứt thêm, phải rút chúng ra hoặc làm chúng đứt, và việc ấy tốn năng lượng.
:::

Bạn đã gặp điều này ở @sec:tou-in-front-behind với những sợi lông ở mép giấy xé. Bây giờ ta tính được nó. Khi một sợi bị rút ra khỏi lỗ của mình, nó cọ xát suốt đoạn đường. Mặt tiếp giáp cho lực, chiều dài cho quãng đường, và lực nhân quãng đường là năng lượng [@wikipediafiberpullout2026].

::: example ex:ply-pull-out (Rút một triệu sợi ra thì tốn bao nhiêu?)
*Câu hỏi.* Những sợi thuỷ tinh dày 16,8 µm và dài 0,53 mm, đúng bằng chiều dài tới hạn, chiếm một nửa thể tích. Tất cả đều nằm ngang qua vết nứt. Mặt tiếp giáp chịu được 50 MPa và tiếp tục cọ xát với ứng suất ấy. Một mét vuông vết nứt tốn bao nhiêu?

*Một sợi.* Một đoạn $x$ cắm trong nền. Lực lúc đầu là $\tau \pi d x$ và giảm về 0, nên công là $\tau \pi d x^2/2$.

*Mọi sợi.* Vết nứt gặp mỗi sợi ở một chỗ nào đó. Đoạn ngắn hơn có thể dài bất kì từ 0 đến $\ell/2$, và khi ấy trung bình của $x^2$ là $\ell^2/12$. Trong một mét vuông có $V_\mathrm{f}/(\pi d^2/4)$ sợi. Gộp lại:
$$ G_\mathrm{c} = \frac{V_\mathrm{f}}{\pi d^2/4} \cdot \frac{\tau \pi d\, \ell^2}{24} = \frac{V_\mathrm{f}\,\tau\,\ell^2}{6d} . $$ {#eq:ply-pull-out}
Với các số của ta: $0{,}5 \times 50\times10^6 \times (0{,}53\times10^{-3})^2/(6 \times 16{,}8\times10^{-6}) = \qty{7.0e4}{J/m^2}$.

*Nhìn lại.* Một vết nứt trong kính cửa sổ tốn 8 J/m² (@ex:tou-energy). Ở đây tốn gấp khoảng 9000 lần, mà các sợi cũng là thuỷ tinh. Không cần một liên kết mới nào. Chính *ma sát* trả giá. Một chi tiết thật trả ít hơn. Vài sợi đứt sớm, vài sợi nằm sai hướng, và sự cọ xát yếu đi trong khi sợi trượt. Vậy đây là một cái trần chứ không phải một giá trị để ghi vào bảng.
:::

## Mặt tiếp giáp có thể tốt quá mức {#sec:ply-too-good}

Hãy nhìn lại @eq:ply-pull-out. Với một mặt tiếp giáp kém, $\tau$ nhỏ và các sợi tuột ra như kim rút khỏi bơ. Như thế tốn ít. Một mặt tốt hơn bắt vết nứt trả nhiều hơn. Vậy cứ làm nó tốt hết mức có thể?

Không. Với mặt tiếp giáp tốt hơn, chiều dài tới hạn ngắn lại. Những sợi dài hơn mức ấy không tuột nữa. Chúng *đứt*, ngay ở vết nứt, và một sợi đứt mà không trượt thì hầu như chẳng trả gì.

::: figure fig:ply-too-strong {fig=m3-12-too-strong-a-face width=1}
Một mét vuông vết nứt tốn bao nhiêu, theo độ bền của mặt tiếp giáp. Các sợi dài 1 mm trong mô hình của @ex:ply-pull-out. Bên trái đỉnh, mọi sợi đều tuột ra. Bên phải đỉnh, ngày càng nhiều sợi đứt.
:::

*Đọc nó.* Đỉnh nằm ở chỗ chiều dài của sợi vừa đúng bằng chiều dài tới hạn, ở đây là 27 MPa. Với một mặt tiếp giáp 50 MPa, chi tiết này chỉ còn chưa đến một phần ba của cái giá tốt nhất. Nó bền hơn khi bị kéo chậm, và nó gãy giống viên gạch men hơn. Những người đã đo sợi ở mục trước nói điều đó trong một câu: gắn tốt thì được những chi tiết bền và thường giòn, gắn yếu thì được những chi tiết dai và yếu [@rodricks2022]. *Vậy mặt tiếp giáp phải hợp với công việc, như mọi thứ trong tập này.*

## Một bức tường yếu cứu cả ngôi nhà {#sec:ply-weak-wall}

Còn cách thứ hai để dùng một mặt tiếp giáp yếu. Cách này không cần sợi.

::: figure fig:ply-turning-crack {fig=m3-12-crack-that-turns width=1}
Cùng một vết nứt trong một viên gạch men và trong một bức tường xếp bằng phiến. Các mặt tiếp giáp giữa những phiến ấy yếu, và chính điều đó cứu miếng này.
:::

Một vết nứt đến một mặt tiếp giáp nằm chắn đường nó. Nó có hai lựa chọn. Nó có thể đi vào phiến kế tiếp, và như thế phải trả giá của khoáng vật. Hoặc nó rẽ sang và tách mặt tiếp giáp ra, như thế thì rẻ. Nếu mặt ấy đủ yếu, nó rẽ. Nhưng ở đó nó chạy *dọc theo* lực kéo, và không có gì mở nó ra. Đầu nhọn đã mất, và nó phải bắt đầu lại ở một chỗ khác. Ở @ex:tou-shell bạn đã tính đường vòng, dài gấp mười sáu lần đường thẳng. Đường dài hơn chỉ là một phần. Ở các mặt tiếp giáp, một lớp mềm bị kéo dãn, và các phiến bị kéo trượt qua nhau như những sợi ở trên.

::: figure fig:ply-long-way {fig=m3-12-energy-of-a-long-way width=1}
Độ dai phá huỷ của sáu chất rắn, trên một trục có các luỹ thừa của mười. Dữ liệu: [@wegst2015; @sedira2026; @katsamenis2013; @bouville2015], kính lấy từ @sec:tou-glass-under-pressure.
:::

*Đọc nó.* Khoáng vật nguyên chất của vỏ sò có khoảng 0,25 MPa m$^{1/2}$ [@wegst2015]. Vỏ sò, với 95 phần trăm là khoáng vật ấy, có 3,7 đến 7 [@sedira2026]. Con số này tăng theo căn bậc hai của năng lượng. Tính bằng năng lượng thì bước ấy lớn hơn nhiều: bài tổng quan nêu công gấp 3000 lần so với khoáng vật. *Năm phần trăm gồm những lớp mềm đã làm nên điều đó, mỗi lớp dày khoảng hai mươi nanômét* [@sedira2026].

Rồi hãy nhìn hai hàng của xương. Nếu vết nứt phải cắt ngang những sợi và ống dài, độ dai leo lên đến 25. Nếu nó được chạy dọc theo chúng, nó chỉ đến 2,5 [@katsamenis2013]. Vẫn là một khúc xương, mà đường đi của vết nứt làm con số đổi mười lần. Xương trong chân được dựng sao cho hướng xấu là hướng ít khi phải dùng đến.

Con người đã bắt chước vỏ sò. Một thứ gốm gồm những phiến alumina nhỏ, xếp như gạch xây, giống trong vỏ sò [@wikipedianacre2026], bắt đầu ở 6 MPa m$^{1/2}$ và lên đến khoảng 22 trong lúc vết nứt lớn dần. Alumina thường có 3,5 [@bouville2015]. Trong thứ gốm ấy thậm chí chẳng có gì mềm. Các mặt tiếp giáp làm hết mọi việc.

## Một phần trăm {#sec:ply-one-part}

Hãy trở lại với tấm ghép nhiều lớp và phía để hở của nó, hướng không có sợi nào đứng (@sec:ply-crosswise). Ở đó các lớp rời khỏi nhau. Có thể làm gì được? Lấp khe ấy bằng những sợi đứng thẳng.

::: example ex:ply-one-part (Một khu rừng không ai thấy thì nặng bao nhiêu?)
*Câu hỏi.* Furtado và các đồng nghiệp đặt một khu rừng gồm những ống carbon đứng thẳng vào giữa các lớp của một tấm ghép. Rừng ấy cao 20 µm, và các ống chiếm khoảng một phần trăm chỗ của nó. Mỗi mét vuông của một lớp nặng 54 g [@furtado2024]. Họ đã thêm vào bao nhiêu chất rắn?

*Khu rừng.* Nếu ép thành một lớp đặc, nó dày $0{,}01 \times 20 = \qty{0.2}{\text{µm}}$.

*Lớp.* Với 1,6 g/cm³, 54 g ấy là một lớp dày 34 µm.

*Tỉ lệ.* $0{,}2/34$ là sáu phần nghìn.

*Nhìn lại.* Cái giá để một vết nứt bắt đầu tăng 34 phần trăm khi các lớp bị kéo rời nhau, và 62 phần trăm khi chúng trượt [@furtado2024]. Môđun của tấm ghép hầu như không nhận ra một chút ít như thế. Vết nứt thì nhận ra, vì chút ít ấy đứng đúng chỗ vết nứt muốn đi. Sau đó vết nứt rời khỏi mặt tiếp giáp và phải chạy xuyên qua chính lớp sợi.
:::

Đó là bài học của cả chương. Với môđun, phần nào của thể tích cũng được tính như nhau, và một phần trăm thì đổi một phần trăm. Với vết nứt, điều đáng kể là *vị trí*. Một lượng nhỏ ở đúng mặt tiếp giáp có thể làm được nhiều hơn một nửa thể tích ở nơi khác.

::: figure fig:ply-check-tougher {fig=m3-12-check-tougher-how width=1}
Ba thay đổi cho một chi tiết. Dành cho câu hỏi đầu tiên.
:::

::: check chk:ply-a-crack-that-loses-its-way
1. Cách nào trong @fig:ply-check-tougher sẽ làm chi tiết dai hơn? Một trong ba cách chỉ làm nó cứng vững hơn. Hãy nêu lí do cho từng cách.
2. Một nhà sản xuất tự hào về lớp phủ nối sợi với nhựa tốt đến mức không sợi nào tuột ra. Bạn sẽ dùng chi tiết của ông cho công việc nào, và không dùng cho công việc nào?
3. Một miếng gỗ chẻ dọc thì dễ, còn bẻ ngang thì tốn nhiều lực. Hãy nói điều đó bằng cụm từ *mặt tiếp giáp*.
:::

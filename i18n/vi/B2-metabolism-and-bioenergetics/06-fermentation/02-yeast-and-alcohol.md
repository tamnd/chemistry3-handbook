---
title: Nấm men và rượu
source: content/B2-metabolism-and-bioenergetics/06-fermentation/02-yeast-and-alcohol.md
source_hash: f776e73d
translator: agent:vi-2026-12
reviewed_by: ""
---

Nấm men có pyruvate và các khay đầy, mỗi loại hai cái. Nó có thể đặt ngay các electron lên pyruvate. Nhưng nó làm một việc khác trước: nó thả một nguyên tử carbon đi.

## Trước hết khí rời đi {#sec:fer-gas-leaves}

Một enzyme, *pyruvate decarboxylase*, lấy CO₂ ra khỏi pyruvate [@wikipediapyruvatedecarboxylase2026]. Phần còn lại là ethanal, tên cũ là acetaldehyde:

$$ \ce{CH3COCOO- + H+ -> CH3CHO + CO2} $$ {#eq:fer-ethanal}

Nhát cắt này trông dễ, nhưng các electron làm nó thành khó. Khi CO₂ rời đi, nó đi *mà không mang theo* cặp electron của liên kết. Cặp ấy phải đi đâu đó. Ở Chương 5, nhát cắt có chỗ cho cặp electron (@sec:gly-place-to-go). Nguyên tử carbon giữ lại cặp ấy có một nhóm C=O ở *bên cạnh*, và láng giềng này chia sẻ cặp ấy với nó. Trong pyruvate, nguyên tử carbon giữ lại cặp electron lại chính là carbon của nhóm C=O. Không láng giềng nào chia sẻ được. Thế là có một nguyên tử carbon mang một cặp electron và một dấu trừ, và trạng thái ấy ở rất cao.

Vì thế enzyme mang theo một phụ tá, *thiamine diphosphate*, mà cơ thể bạn làm ra từ vitamin B₁ (@fig:fer-gas-leaves). Phụ tá gắn vào carbon của nhóm C=O. Bây giờ có một nhóm C=N⁺ ở đúng khoảng cách, và nó giữ hộ cặp electron trong chốc lát. CO₂ rời đi. Rồi cặp electron trở lại, nhặt lấy một H⁺, và ethanal buông phụ tá ra. Phụ tá đi ra y như lúc đi vào.

::: figure fig:fer-gas-leaves {fig=b2-06-carbon-dioxide-leaves width=1}
CO₂ rời pyruvate. *Ở trên:* không có phụ tá thì cặp electron của liên kết không có chỗ. *Ở dưới:* phụ tá, vẽ thành một cái hộp có C=N⁺, giữ cặp ấy trong chốc lát. Sau đó ethanal được tự do.
:::

Bạn sẽ gặp lại chính phụ tá này ở chương sau. Ở đó, nó cắt CO₂ khỏi cùng một pyruvate, nhưng mảnh ở lại có số phận khác.

Khí đi qua vách tế bào và làm thành một bọt khí. Chính nó làm bột nhào phồng lên. Và khi CO₂ đã đi mất, bước này không chạy ngược được.

## Rồi khay được làm rỗng {#sec:fer-tray-emptied}

Ethanal có một nhóm C=O ở đầu, và cạnh nó không có gì mang điện tích âm. Enzyme thứ hai, *alcohol dehydrogenase*, đặt hydride của NADH lên carbon ấy (@fig:fer-hydride):

$$ \ce{CH3CHO + NADH + H+ -> CH3CH2OH + NAD+} $$ {#eq:fer-ethanol}

::: figure fig:fer-hydride {fig=b2-06-hydride-to-aldehyde width=1}
Hydride đi từ NADH đến carbon của ethanal, cùng với cặp electron của nó. Cặp electron của liên kết đôi nhận một H⁺. Khay lại rỗng.
:::

Bạn đã biết động tác này từ các chương trước. Đó là bước 6 của đường phân, đọc từ phải sang trái. Ở đó, một aldehyde *mất* hydride và khay được làm đầy. Ở đây, một aldehyde *nhận* hydride. Hai khay mà bước 6 đã làm đầy nay lại rỗng. Và bước cuối chỉ dùng để làm việc ấy. *Nó không làm ra ATP.*

Trong khí có những nguyên tử carbon nào của đường? Bạn đi theo chúng được (@fig:fer-which-carbon). Trong đường phân, chuỗi sáu carbon bị cắt ở giữa, giữa C3 và C4. Hai nguyên tử ở chỗ cắt trở thành hai đầu mang điện tích, $\ce{COO-}$, của hai ion pyruvate. Và chính đầu này rời đi.

::: figure fig:fer-which-carbon {fig=b2-06-which-carbon-is-gas width=1}
C3 và C4 của glucose đi vào các bọt khí. Bốn nguyên tử carbon kia ở lại trong hai phân tử ethanol. Các số là số của glucose.
:::

## Khoá sổ của rượu {#sec:fer-alcohol-books}

Hãy cộng đường phân với hai lần cả hai bước. Các khay triệt tiêu, và pyruvate cũng vậy:

$$ \ce{C6H12O6} + 2\,\text{ADP}^{3-} + \ce{2HPO4^2-} + \ce{2H+} \to \ce{2C2H5OH} + \ce{2CO2} + 2\,\text{ATP}^{4-} + \ce{2H2O} $$ {#eq:fer-alcohol}

- *Carbon:* 6 vào, và $2 \times 2 + 2 \times 1 = 6$ ra.
- *Electron:* 24 vào, và $2 \times 12 + 0 = 24$ ra. *Tất cả* đều ở trong ethanol. Khí không có electron nào.
- *Điện tích:* $2(-3) + 2(-2) + 2 = -8$ ở bên trái, và $2(-4) = -8$ ở bên phải.
- *ATP:* 2.

Bây giờ bạn trả lời được câu hỏi ở trang mở đầu. Ethanol là nhiên liệu tốt, vì nó giữ mọi electron của đường. Nhưng nhiên liệu chỉ toả năng lượng nếu có ai nhận các electron. Đó là oxygen, mà trong bột nhào thì không có. Với tế bào, ethanol là một gói hàng 12 electron mà không ai chịu nhận. Tế bào cần lấy lại cái khay, và nó trả giá bằng gói hàng ấy.

::: example ex:fer-gas-of-ten-grams (Mười gam cho được nhiều nhất bao nhiêu?)
*Từ 10 g glucose có thể sinh ra nhiều nhất bao nhiêu CO₂ và bao nhiêu ethanol?*

*Lời giải.* Khối lượng mol của glucose là 180,16 g/mol, vậy 10 g là 0,0555 mol. Theo @eq:fer-alcohol, chúng cho 0,111 mol mỗi sản phẩm:
$$ \qty{0.111}{} \times \qty{44.01}{} = \qty{4.9}{g}\ \text{CO}_2, \qquad \qty{0.111}{} \times \qty{46.07}{} = \qty{5.1}{g}\ \text{ethanol}. $$
Ở 25 °C và 1 bar, một mol khí chiếm 24,79 L. Vậy CO₂ này chiếm $0{,}111 \times 24{,}79 = \qty{2.8}{L}$.

*Kiểm tra.* 4,9 g và 5,1 g là 10,0 g. Không nguyên tử nào bị thiếu. Nước trong @eq:fer-alcohol là của phosphate gắn lên ADP, không phải của đường.
:::

Đây là một giới hạn chứ không phải lời dự báo. Nấm men sống xây một phần đường thành tế bào mới, và làm ra một ít chất khác, chẳng hạn glycerol. Vì vậy lượng khí luôn ở dưới giới hạn. @lab:fer-four-cups dùng con số này làm cái trần, và cũng vì nó mà các cốc không có nắp.

::: check chk:fer-alcohol-books
Có một kiểu lên men làm ra glycerol, $\ce{C3H8O3}$, bên cạnh ethanol. @fig:fer-check-books có cuốn sổ cho một glucose như thế, với ba ô trống.

1. Hãy điền vào các ô.
2. Nửa glucose trở thành glycerol. Việc này làm đầy một khay hay làm rỗng một khay?
3. Cứ mỗi glycerol thì nấm men có một ethanal, mà không còn khay đầy nào cho nó. Vì sao?
4. Vì sao nấm men làm ra một ít glycerol khi nó xây tế bào mới, một việc làm đầy các khay?
:::

::: figure fig:fer-check-books {fig=b2-06-check-alcohol-books width=1}
Cho @chk:fer-alcohol-books. Một glucose trở thành một glycerol và những sản phẩm khác. Ba ô còn trống.
:::

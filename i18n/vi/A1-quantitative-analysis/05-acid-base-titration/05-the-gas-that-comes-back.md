---
title: Chất khí quay trở lại
source: content/A1-quantitative-analysis/05-acid-base-titration/05-the-gas-that-comes-back.md
source_hash: 1b5c44e0
translator: agent:vi-2026-12
reviewed_by: ""
---

Có người chuẩn độ giấm rất cẩn thận. Một giọt, và cả bình hồng lên. Người ấy ghi con số rồi sang phòng bên uống trà. Mười phút sau, cái bình không còn màu. Điểm cuối có sai không?

Nó đúng. Có thứ gì đó đã vào bình qua cái miệng để hở, và nó là một acid. Nó có trong không khí của mọi căn phòng, và cả trong hơi thở của người ấy.

## Một acid từ không khí {#sec:abt-gas}

Carbon dioxide tan trong nước, và ở đó nó nhận được hai ion hydroxide, hết ion này đến ion kia:

$$ \ce{CO2 + OH- -> HCO3-}, \qquad \ce{HCO3- + OH- -> CO3^2- + H2O} . $$ {#eq:abt-gas}

Các hằng số của acid này là $\mathrm{p}K_{\mathrm{a}1} = 6{,}35$ và $\mathrm{p}K_{\mathrm{a}2} = 10{,}33$ [@harveyacpka2026]. Vậy ở pH 8, nơi phenolphthalein bắt đầu đổi, gần như toàn bộ chất khí đã nhận hydroxide thứ nhất.

Cần bao nhiêu không khí để tắt màu hồng? Trong cái bình của ta, thừa một giọt nghĩa là thừa 5 µmol $\ce{OH-}$. Không khí trong phòng chứa khoảng 400 đến 1000 phần $\ce{CO2}$ trong một triệu phần. Ở mức 400, một lít không khí có 17 µmol. Vậy 0,3 L không khí đủ để dùng hết giọt cuối cùng. Cái đáng kể là màu hồng đầu tiên còn bền, và "bền" nghĩa là khoảng nửa phút chứ không phải mười phút. @fig:abt-gas cho thấy chất khí làm gì.

::: figure fig:abt-gas {fig=a1-05-gas-stays-and-goes width=1}
Hai cái bình sau cùng một giọt. Bên trái, carbon dioxide đã tan đang chờ hydroxide kế tiếp. Bên phải, chất khí đã bị đuổi đi, và hydroxide chỉ gặp chất phân tích.
:::

Điều đó có quan trọng cho kết quả không? Tuỳ vào hai thứ: có bao nhiêu khí, và bạn dừng ở pH nào.

| $\ce{CO2}$ trong cái bình đầy 50 mL, mol/L | Acetic acid, dừng ở pH 8,2, mL | Sai số |
| --- | --- | --- |
| không có | 24,99 | −0,03 % |
| $10^{-5}$, nước đã để ngoài không khí | 25,00 | −0,01 % |
| $10^{-4}$ | 25,04 | +0,2 % |
| $10^{-3}$, nước vừa sủi bọt một phút trước | 25,49 | +2 % |

Với một dung dịch đặc vừa phải, nước để ngoài không khí không gây hại. Với một dung dịch loãng thì có. Một acid mạnh 0,001 mol/L, với $10^{-5}$ mol/L chất khí ấy trong cái bình đầy, cần 25,58 mL để đến pH 8,2, còn không có khí thì cần 25,08 mL.

Còn nếu bạn dừng dưới pH 6? Khi ấy phần lớn chất khí vẫn là khí chứ không phải ion, và nó hầu như chưa lấy base nào [@harveyac92]. Ở pH 6 khoảng 31 phần trăm của nó là ion, và ở pH 5 chỉ có 4 phần trăm. Với nước vừa sủi bọt một phút trước, hàng cuối của bảng, sai số là 0,15 mL ở pH 6 và 0,02 mL ở pH 5. Một acid mạnh cùng methyl đỏ thậm chí không để ý đến không khí.

Vậy có hai cách sống chung với chất khí. Dừng ở một pH thấp, nếu vách đứng đủ cao để làm thế. Hoặc đuổi khí ra: khuấy, đợi, cho một dòng không khí sạch hay nitrogen đi qua, hoặc dùng nước đã đun sôi rồi để nguội. Các phòng thí nghiệm làm cả hai.

Chai chất chuẩn độ cũng có vị khách ấy. Sodium hydroxide lấy carbon dioxide từ không khí và từ từ biến thành sodium carbonate. Mỗi phân tử khí làm mất hai ion hydroxide. Carbonate vẫn nhận được hai proton, nếu bạn chuẩn độ xuống đến pH 4, nên với methyl da cam thì không mất gì. Nhưng ở pH 8,2 nó mới nhận một proton. Khi ấy cùng một chai cũ cho hai nồng độ khác nhau với hai chất màu. Chương 3 bảo bạn chuẩn hoá một base theo đúng cách mà bạn sẽ dùng nó, và đây là thêm một lí do nữa.

## Một vách đứng bị trải ra {#sec:abt-lost-gas}

Bây giờ rắc rối lớn hơn, vì chính chất chuẩn độ mang khí đến. Phòng thí nghiệm ở nhà không có sodium hydroxide, vì nó làm bỏng da và mắt. Nó có trong nhiều loại chất thông cống, và các chai ấy cứ để đóng kín. Nhưng có soda giặt, tức là sodium carbonate, và đó là một base. Với acid của quả chanh, nó sủi bọt:

$$ \ce{2 C6H8O7 + 3 CO3^2- -> 2 C6H5O7^3- + 3 CO2 + 3 H2O} . $$ {#eq:abt-lemon}

Ba proton của acid cần một ion carbonate rưỡi. Phép tính thì dễ.

::: example ex:abt-lemon-by-mass (Nửa gam acid cần bao nhiêu soda giặt?)
Trong cốc có 0,50 g citric acid, $\ce{C6H8O7}$, với khối lượng mol 192,12 g/mol. Bao nhiêu soda giặt dạng tinh thể, $\ce{Na2CO3 . 10 H2O}$, 286,14 g/mol, lấy đi cả ba proton?

Lượng acid là $0{,}50/192{,}12 = 2{,}60$ mmol. Nó cần $1{,}5 \times 2{,}60 = 3{,}90$ mmol carbonate, tức là $3{,}90 \times 10^{-3} \times 286{,}14 = 1{,}12$ g tinh thể. Nếu 5 g tinh thể được hoà tan trong 100 g nước, thì đó là $1{,}12 \times 105/5 = 23$ g dung dịch.
:::

Nhưng chỗ kết thúc ở đâu? Màu đi theo pH, mà bây giờ pH phụ thuộc vào việc bao nhiêu khí đã đi mất. @fig:abt-lost-gas có đoạn kết thúc tính cho bốn trường hợp. Nếu tất cả khí đi hết thì có một vách đứng tốt ở pH 9. Nếu chỉ 1 mmol/L khí ở lại trong nước, vách đứng chỉ còn là một con dốc. Nước chanh có ga đã thôi sủi bọt vẫn chứa nhiều hơn thế rất nhiều.

::: figure fig:abt-lost-gas {fig=a1-05-lost-carbon-dioxide width=1}
Đoạn kết thúc của một phép chuẩn độ chanh bằng soda giặt, với các lượng $\ce{CO2}$ khác nhau còn tan trong nước. 90 phần trăm đầu trông giống nhau. Tính cho 0,50 g citric acid trong 100 mL.
:::

Trước chỗ kết thúc, chất khí ít gây hại, vì ở pH 6,5 phần lớn nó chưa là ion. Ở 90 phần trăm quãng đường, bốn đường cong nằm giữa 6,5 và 6,8. Sau chỗ kết thúc chúng cách nhau hơn bốn đơn vị. Điều này cho ta một ý cho bài thực hành. Đừng tìm chỗ kết thúc. Hãy tìm một chỗ trên đường đi mà lần nào cũng như lần nào, rồi so với một acid đã biết cũng đi đến đúng chỗ ấy.

Đó là một mẹo dùng được ở nhiều nơi, và bạn sẽ gặp lại nó trong tập này: *khi không bỏ được một sai số, hãy mắc nó hai lần, rồi chia.*

## Hai proton, hai chất màu {#sec:abt-two-dyes}

Chất khí cũng có thể là một món quà. Hãy lấy một dung dịch sodium carbonate, 25,00 mL với 0,050 mol/L, và cho hydrochloric acid 0,100 mol/L chảy vào, chậm đến mức không có bọt nào thoát ra. @fig:abt-carbonate-steps cho thấy hai vách đứng. Vách thứ nhất, ở 12,5 mL và pH 8,3, thì thấp. Ở đó mỗi ion carbonate có một proton. Vách thứ hai, ở 25,0 mL và pH 4,0, thuộc về proton thứ hai.

::: figure fig:abt-carbonate-steps {fig=a1-05-two-carbonate-steps width=1}
Sodium carbonate với hydrochloric acid. Bên dưới đường cong là dạng đang có mặt. Tính với toàn bộ khí được giữ lại trong bình. Nếu đun sôi đuổi khí ngay trước chỗ kết thúc thứ hai, vách này cao hơn nhiều.
:::

pH ở bậc thứ nhất gần bằng trung bình của hai hằng số, $(6{,}35+10{,}33)/2 = 8{,}34$. Ở đó đường cong không dốc đứng. Đó là vì hai hằng số chỉ cách nhau bốn đơn vị. Mục sau trở lại chuyện này.

Hai vách đứng cho một chất là một phép kiểm tra. Hai vách đứng cho một *hỗn hợp* là hai phương trình, nên chúng tìm được hai ẩn số.

::: example ex:abt-two-dyes (Trong cái chai cũ có gì?)
Một chai sodium hydroxide để mở suốt một năm. Người ta chuẩn độ một mẫu 25,00 mL bằng hydrochloric acid 0,100 mol/L. Màu hồng của phenolphthalein biến mất ở 20,00 mL. Rồi người ta thêm methyl da cam, và nó đổi ở 25,00 mL. Trong chai có gì? (Các con số do chúng tôi đặt ra.)

*Đến lần đổi thứ nhất*, mỗi hydroxide nhận một proton và mỗi carbonate nhận một:
$$ n(\ce{OH-}) + n(\ce{CO3^2-}) = \qty{20.00}{} \times \qty{0.100}{} = \qty{2.00}{} \text{ mmol}. $$

*Từ lần đổi thứ nhất đến lần thứ hai*, chỉ có hydrogencarbonate nhận proton, mỗi carbonate lúc đầu cho một:
$$ n(\ce{CO3^2-}) = \qty{5.00}{} \times \qty{0.100}{} = \qty{0.50}{} \text{ mmol}. $$

Vậy mẫu có 1,50 mmol hydroxide và 0,50 mmol carbonate. Trong chai là 0,060 mol/L và 0,020 mol/L. Khi còn mới, nó có $0{,}060 + 2 \times 0{,}020 = 0{,}100$ mol/L hydroxide. Mỗi lít đã lấy 0,020 mol $\ce{CO2}$ từ căn phòng, và đó là toàn bộ lượng khí ấy trong 1,2 mét khối không khí.
:::

@fig:abt-two-accounts cho thấy chất màu nào đếm ai.

::: figure fig:abt-two-accounts {fig=a1-05-two-dyes-two-answers width=1}
Hai chất màu là hai cuốn sổ. Chất thứ nhất đếm mỗi hạt một proton, chất thứ hai đếm mọi proton mà các hạt nhận được.
:::

Người ta thử nước sông và nước giếng theo cách này, với một chỗ dừng gần pH 8,3 và một chỗ gần 4,5 [@harveyac92]. Thể tích đến chỗ dừng thứ hai cho biết *độ kiềm* của nước: nó nhận được bao nhiêu acid trước khi trở nên chua. Ở nhiều con sông, thể tích thứ nhất bằng không, vì trong đó có hydrogencarbonate và hầu như không có carbonate. Mưa có acid không làm hại một cái hồ có độ kiềm cao. Một cái hồ trên nền đá granite thì có ít độ kiềm.

::: check chk:abt-stir-or-wait
@fig:abt-check-stir cho thấy pH trong hai cái bình để hở theo thời gian. Ở chỗ mũi tên, một phần base được cho vào, rồi người ta đợi.

1. Trong bình A, pH nhảy lên rồi từ từ quay lại. Cái gì đã vào bình?
2. Trong bình B, pH nhảy lên một chút, rồi tiếp tục lên chậm. Base ấy là một carbonate. Cái gì đã rời bình?
3. Một mẫu nước cần 0,00 mL acid để đến pH 8,3 và 12,4 mL để đến pH 4,5. Trong nó có chất nào trong ba chất: $\ce{OH-}$, $\ce{CO3^2-}$, $\ce{HCO3-}$?
:::

::: figure fig:abt-check-stir {fig=a1-05-check-stir-or-wait width=1}
Cho phần tự kiểm tra. Hai cái bình và pH của chúng theo thời gian. Một hình vẽ, không phải một phép đo.
:::

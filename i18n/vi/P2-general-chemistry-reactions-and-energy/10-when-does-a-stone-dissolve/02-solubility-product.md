---
title: Tích số đứng yên
source: content/P2-general-chemistry-reactions-and-energy/10-when-does-a-stone-dissolve/02-solubility-product.md
source_hash: 0b5ecf94
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ion calcium rời hòn đá khi nước kéo nó ra. Việc ấy không phụ thuộc vào số ion đã có sẵn trong nước. Đường về thì khác. Muốn quay về, một ion calcium và một ion carbonate phải có mặt ở cùng một chỗ trên hòn đá vào gần như cùng một lúc.

Chuyện đó xảy ra thường đến mức nào? Hãy đếm các cặp có thể gặp nhau, như trong @fig:sto-meetings. Tăng calcium trong nước lên gấp đôi, số lần gặp cũng gấp đôi. Tăng carbonate lên gấp đôi, số ấy lại gấp đôi lần nữa. Vậy đường về tỉ lệ với *tích* của hai nồng độ, $[\ce{Ca^2+}] \times [\ce{CO3^2-}]$. Ở trạng thái cân bằng, đường về phải bằng đường đi, mà đường đi thì không bao giờ thay đổi. Cho nên tích ấy cố định. Từng nồng độ thì không.

::: figure fig:sto-meetings {fig=p2-10-meetings width=1}
Mỗi đường nối hai ion có thể đến cùng một chỗ trên hòn đá. Từ trái sang phải, calcium tăng gấp đôi, rồi carbonate tăng gấp đôi. Số đường nối là tích của hai con số.
:::

## Mỗi loại đá một con số {#sec:sto-one-number}

::: law law:sto-ksp (Tích số tan) {lean="none: một định luật của tự nhiên, định luật cân bằng cho một chất rắn và các ion của nó"}
Một muối có $m$ ion $\ce{M}$ và $x$ ion $\ce{X}$ trong mỗi đơn vị công thức thì cân bằng với nước khi
$$ [\ce{M}]^m\,[\ce{X}]^x = K_\mathrm{sp}. $$ {#eq:sto-ksp}
Mỗi nồng độ được chia cho \qty{1}{mol/L}, nhờ vậy $K_\mathrm{sp}$ là một con số không có đơn vị. Nó phụ thuộc vào muối và vào nhiệt độ. Định luật này đúng chừng nào còn một ít chất rắn và dung dịch còn loãng.
:::

Hằng số $K_\mathrm{sp}$ là **tích số tan**. Nó chính là hằng số cân bằng của Chương 5, cho phản ứng trong đó chất rắn nhả các ion của mình ra. Có hai điều ở nó có thể làm bạn ngạc nhiên.

*Chất rắn không có mặt.* Một hòn đá to gấp đôi thả ra số ion gấp đôi, và cũng bắt lại số ion gấp đôi. Độ lớn của nó triệt tiêu. Bạn đã thấy điều này trong trò chơi bút chì.

*Số ion trở thành số mũ.* Với calcium fluoride, $\ce{CaF2}$, một ion calcium và hai ion fluoride phải gặp nhau, vì vậy tích phải lấy là $[\ce{Ca^2+}]\,[\ce{F-}]\,[\ce{F-}]$:
$$ \ce{CaF2(s) <=> Ca^2+(aq) + 2F-(aq)}, \qquad K_\mathrm{sp} = [\ce{Ca^2+}]\,[\ce{F-}]^2. $$

Cách giải thích bằng những lần gặp là một hình ảnh. Lập luận chặt chẽ nằm ở Chương 4 và Chương 5: ở trạng thái cân bằng, năng lượng Gibbs không thể giảm thêm nữa, và điều này cho đúng tích số ấy, dù các ion đi theo con đường nào. Còn các con số thì đến từ thí nghiệm. Bảng dưới đây có vài tích số tan ở 25 °C, lấy từ danh sách mà Cục Khảo sát Địa chất Mỹ lập cho chương trình tính các loại nước trong tự nhiên của mình [@ball1991, Table 2].

| Chất rắn | Công thức | $\log_{10} K_\mathrm{sp}$ | $K_\mathrm{sp}$ |
| --- | --- | --- | --- |
| thạch cao | $\ce{CaSO4.2H2O}$ | $-4{,}58$ | $2{,}6 \times 10^{-5}$ |
| lead(II) iodide | $\ce{PbI2}$ | $-8{,}07$ | $8{,}5 \times 10^{-9}$ |
| calcite (canxit, đá vôi) | $\ce{CaCO3}$ | $-8{,}48$ | $3{,}3 \times 10^{-9}$ |
| silver chloride | $\ce{AgCl}$ | $-9{,}75$ | $1{,}8 \times 10^{-10}$ |
| barium sulfate | $\ce{BaSO4}$ | $-9{,}97$ | $1{,}1 \times 10^{-10}$ |
| calcium fluoride | $\ce{CaF2}$ | $-10{,}60$ | $2{,}5 \times 10^{-11}$ |
| magnesium hydroxide | $\ce{Mg(OH)2}$ | $-11{,}16$ | $6{,}9 \times 10^{-12}$ |
| silver bromide | $\ce{AgBr}$ | $-12{,}27$ | $5{,}4 \times 10^{-13}$ |
| silver iodide | $\ce{AgI}$ | $-16{,}07$ | $8{,}5 \times 10^{-17}$ |

Danh sách ấy viết magnesium hydroxide cùng với acid hoà tan nó, và chúng tôi đã đổi lại dòng ấy nhờ tích số ion của nước. Hai danh sách cũng có thể khác nhau. Từ các năng lượng Gibbs của Cục Tiêu chuẩn Quốc gia Mỹ [@wagman1968], bạn được $5{,}0 \times 10^{-9}$ cho calcite, và Chương 2 đã dùng số này. Hai số ấy khác nhau 1,5 lần, mà muốn vậy thì các năng lượng chỉ cần lệch nhau \qty{1}{kJ/mol}. Vậy khi đọc một tích số tan, hãy tin chữ số đầu tiên, đừng tin đến chữ số thứ ba.

## Một đường cong trên bản đồ {#sec:sto-map}

Một tích cố định là một đường cong. Đặt calcium trên một trục và carbonate trên trục kia, như trong @fig:sto-hyperbola. Cốc nước nào có cả hai ion thì cũng là một điểm trên tấm bản đồ này.

::: figure fig:sto-hyperbola {fig=p2-10-ksp-hyperbola width=1 interactive=ksp-hyperbola}
Bản đồ của calcium và carbonate ở 25 °C, cho calcite. Trên đường cong, tích bằng $K_\mathrm{sp}$. Dưới đường cong đá vôi tan, trên đường cong đá vôi hình thành. Khi đó cả hai ion thay đổi cùng một lượng, nên cốc nước di chuyển theo một đường nghiêng 45 độ.
:::

- Một điểm *nằm trên* đường cong là một dung dịch bão hoà. Dung dịch bão hoà của đá vôi không phải chỉ có một, mà nhiều vô kể. Nước có nhiều calcium và rất ít carbonate là một, và nước có rất ít calcium mà nhiều carbonate cũng là một.
- Một điểm *phía dưới* đường cong còn nhận thêm đá được. Nếu có đá, đá tan cho đến khi điểm ấy chạm đường cong hoặc đá hết.
- Một điểm *phía trên* đường cong có quá nhiều ion. Đá có thể hình thành cho đến khi điểm ấy về lại đường cong.

Trên đường cong có một điểm đặc biệt. Nếu các ion chỉ đến từ hòn đá mà không từ đâu khác, thì có bao nhiêu ion này sẽ có bấy nhiêu ion kia, và điểm nằm trên đường chéo. Đó là cốc nước tinh khiết có một hòn đá bên trong, nếu không có gì khác lấy mất các ion. Với calcite, cả hai sẽ là $\sqrt{3{,}3 \times 10^{-9}} = 5{,}8 \times 10^{-5}$, tức khoảng 6 mg đá trong một lít. @sec:sto-pure sẽ quay lại chữ "nếu" ấy.

## Từ tích số ra số gam {#sec:sto-to-grams}

Bao nhiêu muối tan trong nước tinh khiết? Hãy gọi nó là [độ tan]{.idx} $s$, tính bằng số mol muối trong mỗi lít. Đếm các ion đi ra, thay vào định luật rồi tính.

::: derivation der:sto-solubility (Độ tan trong nước tinh khiết) {lean="none: một căn bậc hai và một căn bậc ba"}
*Một và một.* Từ $s$ mol $\ce{AgCl}$ có $s$ mol $\ce{Ag+}$ và $s$ mol $\ce{Cl-}$ đi ra. Vậy $K_\mathrm{sp} = s \times s$, và
$$ s = \sqrt{K_\mathrm{sp}}. $$ {#eq:sto-s11}
*Một và hai.* Từ $s$ mol $\ce{CaF2}$ có $s$ mol $\ce{Ca^2+}$ và $2s$ mol $\ce{F-}$ đi ra. Trong định luật, fluoride mang số mũ 2, vậy $K_\mathrm{sp} = s\,(2s)^2 = 4s^3$, và
$$ s = \sqrt[3]{K_\mathrm{sp}/4}. $$ {#eq:sto-s12}
Ở đây $s$ là một con số không có đơn vị, là độ tan chia cho \qty{1}{mol/L}. Chúng ta coi như các ion không tác dụng lên nhau, và trong nước không có gì khác lấy chúng đi.
:::

Nhiều người vấp ở con số 2 này. Vì sao nó có mặt hai lần, một lần làm hệ số và một lần làm số mũ? Hai số 2 ấy có hai lí do khác nhau. Hệ số đếm các ion trong nước: ứng với mỗi calcium có hai fluoride. Số mũ đếm những ion phải gặp nhau ở hòn đá: hai fluoride phải đến cùng một chỗ. @fig:sto-count-ions có cả hai cách đếm.

::: figure fig:sto-count-ions {fig=p2-10-count-ions width=1}
Bốn đơn vị của mỗi muối, tan trong cùng một thể tích. Độ tan $s$ như nhau. Số ion thì không, mà tích số lại đếm các ion.
:::

::: example ex:sto-agcl (Silver chloride)
$K_\mathrm{sp} = 1{,}8 \times 10^{-10}$, loại một và một:
$$ s = \sqrt{\qty{1.8}{} \times 10^{-10}} = \qty{1.3}{} \times 10^{-5}. $$
Vậy là \qty{1.3e-5}{mol/L}. Một mol $\ce{AgCl}$ nặng 143,32 g, nên một lít nước giữ được 1,9 mg. Chương 2 đã cho đúng khối lượng này mà không nói nó từ đâu ra. Chương 11 sẽ tìm ra $K_\mathrm{sp}$ này bằng một cái vôn kế.
:::

::: example ex:sto-caf2 (Calcium fluoride)
$K_\mathrm{sp} = 2{,}5 \times 10^{-11}$, loại một và hai:
$$ s = \sqrt[3]{\frac{\qty{2.5}{} \times 10^{-11}}{4}} = \qty{1.8}{} \times 10^{-4}. $$
Với \qty{78.07}{g/mol}, đó là 14 mg trong một lít. Hãy thử lại: $[\ce{Ca^2+}] = 1{,}84 \times 10^{-4}$ và $[\ce{F-}] = 3{,}68 \times 10^{-4}$, và $1{,}84 \times 10^{-4} \times (3{,}68 \times 10^{-4})^2 = 2{,}5 \times 10^{-11}$.
:::

Hãy đặt hai kết quả cạnh nhau. Tích số tan của calcium fluoride *nhỏ hơn* của silver chloride bảy lần. Độ tan của nó lại *lớn hơn* mười bốn lần. Sao lại thế được?

Tích của ba số nhỏ thì nhỏ hơn tích của hai số nhỏ. So như vậy là đem một thể tích so với một diện tích. Hai muối cùng loại thì xếp thứ tự được theo $K_\mathrm{sp}$, hai muối khác loại thì không. @fig:sto-ksp-not-s cho thấy điều đó với mười hai muối.

::: figure fig:sto-ksp-not-s {fig=p2-10-ksp-is-not-solubility width=1}
Mười hai muối xếp theo tích số tan và theo độ tan tính ra từ nó. Các muối loại một và một nằm trên một đường, các muối loại một và hai nằm trên một đường khác. Đường đứt nét đi qua hai muối đổi thứ tự cho nhau. Tính từ @eq:sto-s11 và @eq:sto-s12 với các hằng số của Cục Khảo sát Địa chất Mỹ [@ball1991].
:::

Chữ "không tan" giấu đi những gì, bạn thấy trong @fig:sto-ladder: từ silver iodide đến calcium hydroxide, độ tan khác nhau bốn trăm nghìn lần.

::: figure fig:sto-ladder {fig=p2-10-solubility-ladder width=1}
Cũng mười hai muối ấy, tính bằng miligam trong mỗi lít nước, trên trục logarit, coi như các ion không tác dụng lên nhau. Calcium sulfate ở đây và trong @fig:sto-ksp-not-s là thạch cao.
:::

## Chỗ định luật không còn đúng {#sec:sto-gypsum}

Thạch cao là thứ đá người ta nung lên để làm bột bó tay gãy và đúc tượng. Với nó, định luật cho $s = \sqrt{2{,}6 \times 10^{-5}} = 5{,}1 \times 10^{-3}$, tức \qty{5.1}{mmol/L}. Độ tan đo được là 0,209 g $\ce{CaSO4}$ trong 100 g nước ở 30 °C [@pubchem2026], tức là \qty{15.4}{mmol/L}. Định luật sai đến ba lần.

Phép tính không có lỗi nào. Hai giả thiết của nó đã đổ. Giả thiết thứ nhất là các ion không tác dụng lên nhau. Trong thứ nước này, mỗi ion calcium tụ quanh mình một đám mây ion sulfate, và mỗi ion sulfate một đám mây calcium. Các đám mây giữ ion lại, nên hòn đá bắt được ít ion hơn, và phải tan thêm nữa thì số ion về mới bằng số ion đi. Giả thiết thứ hai là toàn bộ phần muối đã tan đều ở dạng ion. Thật ra có những ion calcium và ion sulfate đi thành từng cặp, $\ce{CaSO4(aq)}$. Một cặp thì không có điện tích, không có mặt trong tích số, mà vẫn là đã tan.

Báo cáo của Cục Khảo sát Địa chất có một công thức cho đám đông các ion và một hằng số cho các cặp [@ball1991]. Tính cả hai thứ ấy, các ion tự do tăng từ 5,1 lên \qty{10.5}{mmol/L}, và các cặp góp thêm 5,2. Tổng là \qty{15.7}{mmol/L}, gần với con số người ta đo được. (Giá trị đo là ở 30 °C, còn các hằng số là ở 25 °C.) @fig:sto-gypsum-gap cộng tất cả lại.

::: figure fig:sto-gypsum-gap {fig=p2-10-gypsum-gap width=1}
Bao nhiêu thạch cao tan được. Định luật đơn giản, rồi thêm đám đông, rồi thêm các cặp, và giá trị đo được [@pubchem2026]. Hai phần bổ sung được tính từ báo cáo của Cục Khảo sát Địa chất Mỹ [@ball1991].
:::

Vậy có thể tin @eq:sto-ksp với nồng độ bình thường đến đâu? Với silver chloride, một lít có $10^{-5}$ mol ion, và đám đông không thay đổi điều gì mà bạn nhận ra được. Với thạch cao, số ion nhiều gấp nghìn lần. Điện tích cũng góp phần. Ở \qty{0.001}{mol/L}, một muối gồm các ion điện tích một lệch đi vài phần trăm, còn một muối gồm các ion điện tích hai lệch khoảng một phần ba. Vì thế trong chương này, chữ số đầu tiên của kết quả là đúng trong nước loãng. Trong nước đông ion thì chỉ độ lớn là đúng. Chương 13 sẽ phải đối mặt với chuyện này ở nước biển.

::: check chk:solubility-product
1. Hãy viết tích các ion cho lead(II) iodide, $\ce{PbI2}$, và cho silver carbonate, $\ce{Ag2CO3}$.
2. $K_\mathrm{sp}$ của barium sulfate là $1{,}1 \times 10^{-10}$. Bao nhiêu mol tan trong một lít nước tinh khiết?
3. Một cốc nước có $[\ce{Ca^2+}] = 10^{-3}$ và $[\ce{CO3^2-}] = 10^{-7}$. Nó nằm dưới đường cong của @fig:sto-hyperbola hay trên?
4. Silver bromide và silver chloride: không cần tính, bạn có nói được chất nào tan nhiều hơn không? Còn silver bromide và lead(II) iodide?
:::

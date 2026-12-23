---
title: Một đám mây quanh một ion
source: content/A1-quantitative-analysis/06-activity/02-a-cloud-round-an-ion.md
source_hash: 411922b3
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần lớn hình vẽ về một dung dịch muối cho thấy một ion với nước ở chung quanh. Đó là một hình tốt cho bước đầu. Nhưng hãy đặt ngón tay lên một ion sodium trong muối ăn 0,1 mol/L và nhìn ra xa hơn lớp nước. Các ion ở đó đứng cách nhau khoảng hai nanomét, bằng bảy phân tử nước xếp hàng. Và quanh ngón tay bạn, số ion dương không bằng số ion âm.

## Một trung bình chứ không phải một lớp vỏ {#sec:act-cloud}

Có hai thứ tác động lên các ion. Điện tích sắp xếp chúng: một ion chloride ở gần một ion sodium có năng lượng thấp hơn khi ở xa, còn một ion sodium khác thì cao hơn. Và nhiệt lại trộn chúng lên, không ngừng. Nếu điện tích thắng, bạn sẽ có một tinh thể. Nếu nhiệt thắng, loại nào cũng có mặt ở khắp nơi với số bằng nhau. Trong một dung dịch, không bên nào thắng. Hãy lấy chỗ cách một ion sodium 0,5 nm trong muối ăn 0,1 mol/L. Lí thuyết đơn giản về đám đông nói rằng ở đó bạn gặp một ion chloride thường xuyên gấp 2,3 lần so với ngẫu nhiên, và một ion sodium khác chỉ bằng 0,4 lần. Ở 2 nm, loại nào cũng chỉ lệch khỏi ngẫu nhiên không quá 5 phần trăm (@fig:act-cloud).

::: figure fig:act-cloud {fig=a1-06-cloud-round-one-ion width=1}
Bên trái: trung bình của nhiều nghìn khoảnh khắc quanh một ion dương, vẽ thành các sắc độ của phần dư ion âm. Bên phải: cũng điều ấy bằng hai đường cong, cho 0,1 mol/L muối có ion mang một điện tích. Giá trị 1 nghĩa là "thường xuyên đúng như ngẫu nhiên". Tính bằng lí thuyết đơn giản nhất, cho những ion không có kích thước.
:::

::: definition def:act-ionic-atmosphere (Khí quyển ion) {lean="none: định nghĩa của một trung bình, không có gì để chứng minh"}
**Khí quyển ion** của một ion là phần dư trung bình của điện tích trái dấu ở quanh nó. Cộng trên mọi khoảng cách, nó lớn đúng bằng điện tích của ion, với dấu ngược lại.
:::

Từ "trung bình" là phần khó của định nghĩa này. Nhìn vào một khoảnh khắc, bạn thường chẳng thấy gì. Một hình cầu bán kính 1 nm quanh ion sodium tính trung bình chứa nửa ion. Vậy trong phần lớn các khoảnh khắc nó trống không. Thỉnh thoảng một ion chloride đi qua, và hiếm hơn thì một ion sodium. @fig:act-film cho thấy mười khoảnh khắc như thế, và bên cạnh là 200 khoảnh khắc đặt chồng lên nhau. Ở một trong mười khoảnh khắc ấy, các ion dương quanh ion ở giữa thậm chí chiếm đa số rõ rệt. Phần dư ion âm chỉ hiện ra trong tổng. Không ion âm nào thuộc về ion dương này, và không ion nào ở lại. @fig:act-space cho thấy thêm một khoảnh khắc, lần này trong không gian.

::: figure fig:act-film {fig=a1-06-film-and-mean width=1}
Mười khoảnh khắc quanh một ion dương, do máy tính vẽ theo các xác suất của lí thuyết đơn giản. Ở bên phải, 200 khoảnh khắc như thế được đặt chồng lên nhau: chúng có 447 ion âm và 346 ion dương. Vòng tròn có bán kính 2 nm. Mô phỏng.
:::

::: figure fig:act-space {fig=a1-06-cloud-in-space interactive=cloud-in-space width=1}
Một khoảnh khắc trong không gian, với 0,1 mol/L muối: một ion dương với 61 láng giềng gần nhất, 31 âm và 30 dương, nhìn từ hai phía. Hình cầu bên trong có bán kính 2 nm. Mô phỏng theo các xác suất của lí thuyết đơn giản.
:::

Hãy so sánh hai phía trong @fig:act-space. Nhìn từ mỗi phía, ion dương có vẻ có một láng giềng gần nhất khác. Rồi hãy đếm bên trong hình cầu nhỏ: ba ion âm và hai ion dương. Trong bản web bạn xoay hình và cho hình cầu nhỏ lớn lên. Ở 3 nm bạn đếm được 6 và 4, ở 4 nm là 19 và 16, và ở 5 nm là 31 và 30. Trong riêng khoảnh khắc này, phần dư lên xuống theo khoảng cách. Chỉ trong trung bình nó mới lớn dần đều đặn đến trọn một điện tích.

## Đám mây vươn xa đến đâu? {#sec:act-size}

Nếu bạn cho thêm muối thì có nhiều ion hơn để chọn, nên điện tích ở giữa được cân bằng trong một khoảng ngắn hơn. Đám mây hẹp lại, chứ không yếu đi. Lí thuyết đưa ra một con số cho bề dày của nó. Hãy cắt đám mây thành những lớp vỏ mỏng như một củ hành: lớp vỏ ở khoảng cách này chứa nhiều phần dư hơn mọi lớp khác. Khoảng một phần tư phần dư nằm bên trong nó, và phần còn lại ở bên ngoài.

$$ \text{bề dày} = \frac{\qty{0.304}{nm}}{\sqrt{I/(\qty{1}{mol/L})}} \qquad \text{(nước, 25 °C)}. $$ {#eq:act-thickness}
Lát nữa ta sẽ nói $I$ là gì. Với muối ăn, nó là nồng độ. Ở 0,001 mol/L, đám mây dày 9,6 nm, hơn 30 phân tử nước xếp hàng. Ở 0,1 mol/L nó dày 0,96 nm, và ở 1 mol/L là 0,30 nm, đúng một phân tử nước (@fig:act-size). Con số cuối cùng ấy là một lời cảnh báo. Một đám mây mỏng bằng một phân tử thì không còn là đám mây nữa, và một lí thuyết nói về đám mây sẽ không đứng vững ở đó. Trong @fig:act-crowd bạn thấy hai đám mây như thế với các ion của chúng.

::: figure fig:act-size {fig=a1-06-size-of-the-cloud width=0.98}
Bề dày của đám mây theo lực ion, và vài thứ có cùng kích thước. Đã được tính.
:::

::: figure fig:act-crowd {fig=a1-06-no-salt-much-salt interactive=crowd-slider width=1}
Cùng một ion trong 0,01 và trong 0,1 mol/L muối có ion mang một điện tích. Vòng nét đứt đánh dấu bề dày của đám mây. Phần dư bên trong được vẽ theo các xác suất của lí thuyết đơn giản. Mô phỏng.
:::

Trong bản web bạn dịch lượng muối của @fig:act-crowd từ 0,001 lên đến 0,5 mol/L. Cái vòng co lại, và ion ở giữa có phần dư của mình ở gần hơn. Trước khi buông tay, hãy nói cái vòng sẽ ở đâu khi muối nhiều gấp bốn.

## Một con số cho đám đông {#sec:act-strength}

Đếm một đám đông thế nào, khi trong đó có những ion mang hai điện tích? Một ion calcium làm hai việc, việc nào cũng gấp đôi. Mỗi điện tích nó gặp đều hút nó mạnh gấp đôi, nên trong một đám mây nó có mặt với phần dư gấp đôi. Và khi đã có mặt, nó mang đến hai điện tích. Hai nhân hai là bốn (@fig:act-squared).

::: figure fig:act-squared {fig=a1-06-charges-count-squared width=1}
Vì sao điện tích được tính bằng bình phương. Một ion có $z$ điện tích đến hăm hở gấp $z$ lần và mang theo $z$ điện tích, nên nó được tính là $z^2$ ô vuông.
:::

Gilbert Lewis và Merle Randall có con số này trước khi bất cứ ai có lí thuyết. Năm 1921 họ thấy rằng các muối xếp thành hàng ngay ngắn khi người ta dùng tổng này [@wikipediaionicstrength2026]:

::: definition def:act-ionic-strength (Lực ion) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Lực ion** $I$ của một dung dịch là một nửa của tổng trên mọi loại ion, mỗi loại lấy nồng độ $c_i$ nhân với bình phương điện tích $z_i$ của nó:
$$ I = \tfrac12 \sum_i c_i z_i^2 . $$ {#eq:act-strength}
:::

Có một phần hai ở đó vì nếu không thì mỗi điện tích sẽ bị đếm hai lần, một lần ở các ion dương và một lần ở các ion âm. Nhờ nó, lực ion của muối ăn bằng đúng nồng độ.

::: example ex:act-ionic-strength (Ba muối, cùng một nồng độ)
Mỗi dung dịch có 0,10 mol/L một muối.

1. Sodium chloride: 0,10 $\ce{Na+}$ và 0,10 $\ce{Cl-}$. Vậy $I = \tfrac12(0{,}10 \times 1 + 0{,}10 \times 1) = 0{,}10$ mol/L.
2. Calcium chloride: 0,10 $\ce{Ca^2+}$ và 0,20 $\ce{Cl-}$. Vậy $I = \tfrac12(0{,}10 \times 4 + 0{,}20 \times 1) = 0{,}30$ mol/L.
3. Magnesium sulfate: 0,10 $\ce{Mg^2+}$ và 0,10 $\ce{SO4^2-}$. Vậy $I = \tfrac12(0{,}10 \times 4 + 0{,}10 \times 4) = 0{,}40$ mol/L.

**Kiểm tra.** Magnesium sulfate có ít ion hơn calcium chloride mà lực ion lại lớn hơn. Đó là do điện tích. (Trong dung dịch thật, một số ion magnesium và sulfate bơi thành cặp, và cặp ấy không có điện tích. Vậy lực ion thật thấp hơn 0,40.)
:::

Bây giờ đến biển. Tập P2 có danh sách các ion của nó, tính bằng mol cho mỗi kilôgam nước. Sodium có 0,486, chloride 0,566 và potassium 0,0106. Magnesium có 0,0547, sulfate 0,0293 và calcium 0,0107 [@ioc2010]. Các ion khác đều ít. Các ion có một điện tích cho $\tfrac12(0{,}486 + 0{,}566 + 0{,}0106) = 0{,}531$. Các ion có hai điện tích cho $\tfrac12 \times 4 \times (0{,}0547 + 0{,}0293 + 0{,}0107) = 0{,}189$. Cộng lại là 0,72 mol/kg. Trong mười ion chưa có đến một ion mang hai điện tích, và số ít ấy làm nên một phần tư lực ion.

@fig:act-bars đặt biển vào một hàng với các loại nước khác. Từ sông Amazon đến nước muối đặc nhất là một khoảng cách mười nghìn lần. Còn máu? Dung dịch muối trong túi truyền của bệnh viện được pha sao cho tế bào máu ở trong đó không phồng lên và cũng không co lại. Nó có 0,154 mol/L sodium chloride [@dailymed2024]. Vậy máu của bạn là một dung dịch muối khoảng 0,15 mol/L, và không acid nào trong đó có đúng hằng số của bảng cho nước tinh khiết.

::: figure fig:act-bars {fig=a1-06-ionic-strength-bars width=0.98}
Lực ion của năm loại nước, trên một trục mà mỗi bậc là mười lần. Tính từ danh sách các ion của chúng. Số liệu: [@hem1985] cho các con sông, [@dailymed2024], [@ioc2010], [@hamer1972].
:::

::: check chk:act-compute-strength
1. Hãy xếp bốn dung dịch của @fig:act-check-strength theo thứ tự, từ lực ion nhỏ nhất đến lớn nhất. Thử lần đầu không dùng máy tính.
2. Người ta hoà tan đường vào dung dịch muối ăn, 0,5 mol/L. Nó làm gì với lực ion?
3. Bạn pha loãng một dung dịch còn một phần tư. Bề dày của đám mây thay đổi mấy lần?
4. Dung dịch của trang đầu có 1 mmol/L $\ce{KH2PO4}$ và 1 mmol/L $\ce{Na2HPO4}$. Hãy chỉ ra rằng trước khi muối ăn đến, lực ion của nó là 4 mmol/L.
:::

::: figure fig:act-check-strength {fig=a1-06-check-compute-strength width=1}
Cho câu hỏi 1. Bốn dung dịch, mỗi cái một lít, với lượng các ion của nó.
:::

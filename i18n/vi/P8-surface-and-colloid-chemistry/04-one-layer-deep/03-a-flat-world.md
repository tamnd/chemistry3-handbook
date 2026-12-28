---
title: Một thế giới phẳng
source: content/P8-surface-and-colloid-chemistry/04-one-layer-deep/03-a-flat-world.md
source_hash: 9803e0a7
translator: agent:vi-2026-12
reviewed_by: ""
---

Các phân tử trong một lớp chạy được theo hai hướng mà không chạy được theo hướng thứ ba. Chúng sống trong một thế giới không có chiều cao. Ở đó, chất khí là gì, chất lỏng là gì, chất rắn là gì? Bạn biết cả ba trong một căn phòng. Ở đây chúng lại có mặt trên một mặt phẳng, và bạn phân biệt được chúng bằng một con số, diện tích cho mỗi phân tử.

## Một chất khí không có chiều cao {#sec:lyr-a-gas-without-height}

Hãy đặt vài phân tử chất béo lên cả một khay nước. Phân tử nào cũng có cái đầu ở lại trong nước, nên nó không bay đi và không chìm. Nó trôi dạt. Thỉnh thoảng nó mới gặp một phân tử khác. Một đám như thế lấp đầy mọi diện tích bạn cho nó, và nó đẩy vào thanh chắn. Chất khí cũng làm như vậy.

::: figure fig:lyr-flat-gas {fig=p8-04-flat-gas width=0.95}
Một khí phẳng nhìn từ trên xuống. Mỗi phân tử có 10 nm² cho riêng mình, khoảng năm mươi lần diện tích mà nó đứng lên. Hình vuông rộng 14 nm. Các vị trí được vẽ ngẫu nhiên.
:::

::: theorem thm:lyr-flat-gas (Định luật của khí phẳng) {lean="none: một định luật giới hạn cho các phân tử không hút nhau"}
Các phân tử trên một chất lỏng, khi ở xa nhau đến mức không cảm thấy nhau, có áp suất màng
$$ \Pi_\mathrm{f} = \frac{kT}{a}, \qquad\text{hay}\qquad \Pi_\mathrm{f}A = nRT, $$ {#eq:lyr-flat-gas}
trong đó $a$ là diện tích cho mỗi phân tử và $n$ là lượng phân tử (tính bằng mol) trên diện tích $A$.
:::

::: proof
Cho $N$ phân tử trôi dạt trên diện tích $A$. Nhiệt độ không đổi. Không phân tử nào cảm thấy phân tử khác, nên năng lượng của lớp không phụ thuộc vào diện tích. Entropy thì có phụ thuộc. Số chỗ mà một phân tử có thể đứng tỉ lệ với $A$. Khi diện tích tăng từ $A$ đến $A+\mathrm{d}A$, entropy của mỗi phân tử tăng $k\,\mathrm{d}A/A$, và của tất cả thì tăng $Nk\,\mathrm{d}A/A$. Vậy năng lượng tự do thay đổi một lượng
$$ \mathrm{d}F = -T\,\mathrm{d}S = -\frac{NkT}{A}\,\mathrm{d}A. $$
Khi rộng ra, lớp có thể sinh công $\Pi_\mathrm{f}\,\mathrm{d}A$ lên thanh chắn, và công này bằng $-\mathrm{d}F$. Vậy $\Pi_\mathrm{f} = NkT/A = kT/a$.
:::

Hãy so sánh với $pV=nRT$. Diện tích đã vào chỗ của thể tích, và ngoài ra không có gì thay đổi. Trong công thức không có loại phân tử. Một chất béo, một protein và một xà phòng đẩy mạnh như nhau, tính cho từng phân tử, chừng nào chúng còn ở xa nhau.

::: example ex:lyr-flat-gas (Một khí phẳng đẩy mạnh bao nhiêu?)
Mỗi phân tử có 10 nm² ở 25 °C. Áp suất màng là bao nhiêu? Còn với 100 nm²?

*Tính.* $\Pi_\mathrm{f} = \dfrac{\qty{4.12e-21}{J}}{\qty{10e-18}{m^2}} = \qty{4.1e-4}{N/m} = \qty{0.41}{mN/m}$. Với diện tích gấp mười, nó là 0,041 mN/m.

*Nhìn lại.* Nước có 72 mN/m. Khí phẳng làm số ấy thay đổi nửa phần trăm, hoặc nửa phần nghìn. Không cái đĩa nào trên một cái cân nhà bếp cho thấy điều đó. Vì vậy Pockels gọi một bề mặt như thế là bình thường.
:::

Hãy dồn một khí như thế lại, và nó phải tuân theo định luật cho đến những diện tích nhỏ. Palmitic acid ở 16 °C phải có $\qty{3.99e-21}{J}/\qty{0.23}{nm^2} = \qty{17}{mN/m}$ khi mỗi phân tử có 0,23 nm². Langmuir thấy chưa đến 0,2 [@langmuir1917]. Định luật khí sai gần một trăm lần. Các phân tử không hề độc lập với nhau. Chúng giữ lấy nhau, cạnh kề cạnh, bằng những cái đuôi dài.

## Ba trạng thái {#sec:lyr-three-states}

Vậy là lớp này làm điều mà hơi nước làm trong một căn phòng lạnh. Nó ngưng tụ. Một số phân tử tụ lại thành những hòn đảo phẳng, và giữa các đảo còn lại một khí loãng.

::: figure fig:lyr-three-states-flat {fig=p8-04-three-states-flat width=1}
Ba trạng thái của một lớp, nhìn từ trên xuống. Trái: một khí, trong đó có một hòn đảo. Giữa: một chất lỏng, chen chúc và không có trật tự. Phải: một chất rắn, phân tử nào ở chỗ nấy. Mỗi vòng tròn xanh lục là một cái đầu, với cái đuôi ở phía trên nó.
:::

Khi đảo và khí còn có mặt cùng nhau, thanh chắn không cảm thấy gì nhiều. Cứ đẩy, và thêm khí nhập vào các đảo. Áp suất giữ nguyên, y như áp suất của hơi nước trên mặt nước giữ nguyên khi bạn đẩy pít-tông. Với palmitic acid ở 16 °C, áp suất không đổi này thấp hơn 0,1 mN/m. Khi ấy khí giữa các đảo có hơn 40 nm² cho mỗi phân tử. Đó là lí do đường cong trong @fig:lyr-push-the-barrier nằm ở 0 suốt một quãng dài đến thế. Khi khe hở cuối cùng khép lại, thanh chắn gặp chính các hòn đảo.

Các đảo là gì, lỏng hay rắn? Độ dốc cho biết. Ở 16 °C, đường cong dốc đến mức các mạch hẳn phải đứng sát nhau như bút chì trong hộp. Langmuir gọi lớp này là chất rắn. Ở 45 °C, sức đẩy bắt đầu từ 0,33 nm² và tăng chậm. Ở đó các mạch chuyển động, chúng đu đưa và uốn cong, và mạch nào cũng cần nhiều chỗ hơn. Đây là một chất lỏng phẳng. Nó không phải là khí: ở 0,33 nm², khí phẳng sẽ đẩy với 13 mN/m, còn giá trị đo được là 1.

::: pitfall pit:lyr-area-too-small (Một diện tích không thể đúng)
Hãy đi theo đường cong 45 °C về bên trái. Nó đi đến 0,10 nm² và cả 0,02. Không mạch nào đứng được trên một chỗ bé như thế. Con số trên trục là diện tích chia cho *mọi phân tử đã được đưa lên mặt nước*. Ở đây nhiều phân tử không còn trong lớp nữa. Bài báo không cho biết chúng đã đi đâu. Vì vậy hãy tin phần bên phải của đường cong này, còn phần bên trái thì coi là dấu hiệu cho thấy lớp bị rò.
:::

## Một diện tích cho tất cả {#sec:lyr-one-area-for-all}

Bây giờ hãy xem lại trang giấy bạn đã giữ. Langmuir đặt chín thứ chất béo và sáp lên khay của ông. Với mỗi chất, ông tìm diện tích mà ở đó lớp đã khép kín. Ông lấy thể tích của một phân tử chia cho diện tích ấy và được chiều cao của nó.

::: figure fig:lyr-chain-of-one-area {fig=p8-04-chain-of-one-area width=1}
Bảng I trong bài báo của Langmuir, vẽ thành hình [@langmuir1917]. Trái: diện tích cho mỗi *mạch*. Phải: chiều cao của lớp. Ba acid mạch thẳng và chất béo mạch thẳng đứng trên diện tích gần như nhau, nhưng chiều cao của chúng khác nhau. Ba chất có một liên kết đôi trong mỗi mạch cần diện tích gấp đôi.
:::

| Phân tử | Số nguyên tử carbon trong một mạch | Diện tích, nm² | Diện tích cho mỗi mạch, nm² | Chiều cao, nm |
| --- | --- | --- | --- | --- |
| palmitic acid | 16 | 0,21 | 0,21 | 2,40 |
| stearic acid | 18 | 0,22 | 0,22 | 2,50 |
| cerotic acid | 26 | 0,25 | 0,25 | 3,10 |
| tristearin, một chất béo | 18, ba lần | 0,66 | 0,22 | 2,50 |
| oleic acid | 18, một liên kết đôi | 0,46 | 0,46 | 1,12 |
| triolein, một thứ dầu | 18, ba lần, mỗi mạch một liên kết đôi | 1,26 | 0,42 | 1,30 |

Từ acid thứ nhất đến acid thứ ba, mạch dài thêm mười nguyên tử carbon, tức là hơn một nửa. Diện tích tăng một phần năm. Vậy câu trả lời C là tốt nhất, tuy mấy chữ "rộng gần bằng nhau" che đi một phần dư nhỏ. Điều này nói gì về các phân tử? Nếu chúng nằm bẹt trên nước thì phân tử dài hơn phải cần nhiều mặt nước hơn. Nó không cần. *Chúng đứng.* Nước chỉ thấy các đầu, và các đầu thì giống nhau.

::: figure fig:lyr-stand-or-lie {fig=p8-04-stand-or-lie width=0.95}
Cùng một phân tử stearic acid vẽ hai lần, đúng tỉ lệ. Khi nằm, nó phủ khoảng 1,1 nm² mặt nước. Khi đứng, nó chỉ phủ một phần năm chừng ấy. Diện tích đo được là 0,22 nm².
:::

Còn một phép thử thứ hai, và nó không dùng gì của cái khay. Trong tập E1, cái đuôi mười hai nguyên tử carbon của một xà phòng có thể tích 0,350 nm³ và khi duỗi thẳng thì dài 1,67 nm. Hãy chia: $0{,}350/1{,}67 = \qty{0.21}{nm^2}$. Một mạch duỗi thẳng to chừng ấy. Lớp trên khay cho cùng con số này. Vậy các mạch đứng, chúng duỗi thẳng, và giữa chúng không còn chỗ trống nào.

Còn chất béo có ba mạch thì đứng trên diện tích gấp ba. Nó cho cả ba cái đuôi hướng lên trên. Cái đầu chỉ có một, nhưng chính các đuôi quyết định giá của mảnh đất.

::: example ex:lyr-stearic (Một lớp nặng bao nhiêu?)
Stearic acid có 284,5 g/mol và khối lượng riêng 0,94 g/cm³. Trong một lớp được dồn chặt, mỗi phân tử có 0,20 nm². Một mét vuông của lớp này có khối lượng bao nhiêu, và nó cao bao nhiêu?

*Đếm.* $\dfrac{\qty{1}{m^2}}{\qty{0.20e-18}{m^2}} = 5{,}0\times10^{18}$ phân tử, tức là 8,3 µmol.

*Khối lượng.* $\qty{8.3e-6}{mol}\times\qty{284.5}{g/mol} = \qty{2.4e-3}{g} = \qty{2.4}{mg}$.

*Chiều cao.* Một phân tử có thể tích $\dfrac{284{,}5}{0{,}94\times6{,}02\times10^{23}}\,\text{cm}^3 = \qty{0.50}{nm^3}$. Trên 0,20 nm², nó cao $0{,}50/0{,}20 = \qty{2.5}{nm}$.

*Nhìn lại.* Một tờ giấy to bằng ấy nặng 80 g. Lớp này có khối lượng bằng một phần mười hạt gạo. Và nó cao bằng chiều dài của một phân tử duỗi thẳng, 2,3 nm, cộng thêm cái đầu.
:::

## Chỗ gập cần thêm chỗ {#sec:lyr-a-kink-needs-room}

Stearic acid và oleic acid (axit oleic) có số nguyên tử carbon như nhau. Chúng khác nhau ở một liên kết đôi giữa mạch. Stearic acid là một chất rắn trắng như sáp nến, còn oleic acid là một thứ dầu. Trên mặt nước, oleic acid cần diện tích gấp đôi.

::: figure fig:lyr-kink-in-the-chain {fig=p8-04-kink-in-the-chain width=0.95}
Mạch thẳng đứng sát nhau. Một mạch có chỗ gập giữ láng giềng ở xa, và còn lại những khe hở. Các khe được vẽ hơi đều quá. Trong một lớp thật, các mạch gập chuyển động suốt.
:::

Một liên kết đôi loại này tạo một chỗ gập trong mạch (@fig:lyr-kink-in-the-chain). Các mạch gập không xếp khít cạnh nhau. Đó là một lí do hay, và bạn sẽ gặp nó trong mọi quyển sách sinh học, vì cũng nhờ nó mà màng tế bào mềm.

Nhưng hãy nhìn lại bảng của Langmuir, vì trong đó có một cái bẫy cho người đọc vội. Trielaidin là chất béo có cùng những liên kết đôi ấy ở dạng kia, dạng mà mạch vẫn thẳng. Theo lí do về chỗ gập, nó phải đứng trên 0,66 nm² như tristearin. Nó cần 1,20, gần bằng triolein với những chỗ gập của nó. Vậy ở điểm mà sức đẩy vừa bắt đầu, chỗ gập chưa phải là cả câu chuyện. Langmuir có một ý khác: nước hút nhẹ chính liên kết đôi, nên mạch hạ phần giữa của nó xuống mặt nước. Một lí do giải thích được một dòng của bảng là một khởi đầu tốt. Nó còn phải giải thích được cả dòng tiếp theo.

::: figure fig:lyr-check-lie {fig=p8-04-check-lie width=0.9}
Một phân tử dẹt, dài 0,9 nm, rộng 0,7 nm và dày 0,35 nm. Nó có thể nằm trên nước, hoặc đứng trên một trong các cạnh của nó.
:::

::: check chk:a-flat-world
1. Phân tử trong @fig:lyr-check-lie tạo một lớp khép kín với 0,31 nm² cho mỗi phân tử. Nó đứng như thế nào?
2. Một protein có 60 000 g/mol và một xà phòng có 300 g/mol đều là khí phẳng với 50 nm² cho mỗi phân tử. Chất nào có áp suất màng lớn hơn? Áp suất ấy ở 25 °C là bao nhiêu?
3. Trên một khay, thanh chắn đi chậm vào trong, từ 5 nm² đến 1 nm² cho mỗi phân tử. Áp suất màng giữ ở 0,08 mN/m suốt quãng ấy. Trên mặt nước có gì?
4. Một mạch dài thêm bốn nguyên tử carbon. Diện tích và chiều cao của lớp khép kín thay đổi thế nào?
:::

Tất cả các phân tử này được đặt lên mặt nước từ phía trên, và chúng không tan được. Một xà phòng thì tan được. Nó tự do chọn giữa bên trong và bề mặt. Vậy có bao nhiêu phân tử của nó đậu ở trên? Không ai đặt chúng lên đó, nên cũng chưa ai đếm chúng.

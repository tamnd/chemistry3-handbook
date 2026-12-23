---
title: Những đám mây nghiêng
source: content/P1-general-chemistry-the-structure-of-matter/14-sticky-molecules/02-clouds-that-lean.md
source_hash: ffe6c655
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong không khí của phòng bạn, cứ 100 hạt thì có khoảng một hạt là nguyên tử argon. Nó là kẻ sống một mình. Lớp vỏ của nó đã đầy, nó không tạo liên kết nào, và đám mây electron của nó tròn nên nó không có lưỡng cực. Khó mà nghĩ ra thứ gì có ít chỗ để bám hơn thế.

Làm lạnh argon đến 87 K thì nó thành chất lỏng. Các nguyên tử của nó giữ lấy nhau. Vậy phải có một lực hút không cần liên kết, không cần điện tích và không cần lưỡng cực. Nguyên tử nào, phân tử nào cũng phải có lực hút ấy.

## Một thung lũng nông

<!-- chb:allow W006 the depth of a valley is a number in kJ/mol -->
Trong @sec:bon-where-the-pull bạn đã theo dõi hai nguyên tử hydrogen tiến lại gần nhau. Năng lượng đi xuống một thung lũng sâu 458 kJ/mol. Hai nguyên tử argon cũng có một thung lũng. @fig:sti-shallow-valley cho thấy cả hai.

::: figure fig:sti-shallow-valley {fig=p1-14-shallow-valley width=1}
Trái: năng lượng của hai nguyên tử theo khoảng cách giữa hai hạt nhân, của hydrogen và của argon trên cùng một thang. Phải: đường cong của argon, với thang năng lượng kéo giãn 200 lần. Đường cong của argon là mô hình ở @eq:sti-well.
:::

Trên thang của một liên kết hoá học, đường cong của argon trông phẳng lì, trừ bức tường. Kéo giãn thang 200 lần thì thung lũng hiện ra. Những phép tính cẩn thận nhất đặt điểm thấp nhất của nó ở 376 pm và ở 1,19 kJ/mol dưới số không [@patkowski2010]. Hãy so với một liên kết. Hai nguyên tử này đứng xa nhau gấp năm lần hai nguyên tử trong $\ce{H2}$, và muốn tách chúng ra thì cần ít năng lượng hơn gần 400 lần.

Ở nhiệt độ phòng, $RT$ là 2,48 kJ/mol. Số này lớn hơn cả độ sâu của thung lũng. Vì vậy hai nguyên tử argon gặp nhau trong không khí thì rơi vào, bị hích một cái, rồi lại ra ngoài. Ở 87 K, là điểm sôi, $RT$ chỉ còn 0,73 kJ/mol. Lúc này thung lũng giữ được chúng.

::: model mod:sti-well (Một thung lũng nông giữa hai phân tử) {lean="none: a model of measured and computed energies, with no statement to prove"}
Năng lượng của hai phân tử nhỏ và tròn ở khoảng cách $r$ được mô tả khá đúng bằng
$$ E(r) = \varepsilon\left[\left(\frac{r_0}{r}\right)^{12} - 2\left(\frac{r_0}{r}\right)^{6}\right]. $$ {#eq:sti-well}
Trong đó $r_0$ là khoảng cách ở điểm thấp nhất, còn $\varepsilon$ là độ sâu của thung lũng. Với argon, $r_0 = \qty{376}{pm}$ và $\varepsilon = \qty{1.19}{kJ/mol}$. Số hạng thứ nhất là bức tường: đám mây của hai phân tử đã chứa hết số electron có thể chứa thì không đi xuyên qua nhau. Số hạng thứ hai là lực hút.
:::

Công thức này mang tên John Lennard-Jones. Hãy thử nó ở một điểm. Khi $r = r_0$, cả hai ngoặc đều bằng 1, nên $E = \varepsilon(1 - 2) = -\varepsilon$. Đó là đáy. Bây giờ hãy đi ra xa gấp đôi. Lực hút mang hệ số $2\times(1/2)^6 = 1/32$. Chỉ còn lại 3 phần trăm độ sâu. Vậy một phân tử cảm thấy những láng giềng mà nó chạm vào, và gần như không cảm thấy những phân tử khác.

Nhờ đó, ta có thể làm một phép thử táo bạo. Trong argon rắn, mỗi nguyên tử chạm vào 12 nguyên tử khác, như một quả cam trong một chồng cam xếp khít. Thế là mỗi nguyên tử có 12 thung lũng. Nhưng mỗi thung lũng thuộc về hai nguyên tử, nên mỗi nguyên tử chỉ được tính sáu. Để tách rời một mol nguyên tử, năng lượng cần có phải vào khoảng $6 \times \qty{1.19}{kJ/mol} = \qty{7.1}{kJ/mol}$. Làm sôi chất lỏng tốn 6,5 kJ/mol [@rossini1952, p. 544]. Trong chất lỏng, chồng cam hơi lỏng, và thiếu vài láng giềng. Thung lũng của hai nguyên tử giải thích được sự sôi của cả một nồi.

::: simulation sim:sti-sticky-balls (Một thung lũng và cả một chất khí) {sim=sticky-balls}
Chương trình cho các nguyên tử argon thung lũng ở @eq:sti-well, rồi để chúng ở chung một chiếc hộp. Ở mỗi nhiệt độ, nó ghi $pV/(RT)$, là con số ở @sec:real-gases, bằng 1 khi định luật đơn giản đúng. Bên cạnh là phần mà lực đẩy thêm vào và phần mà lực hút lấy đi.

- Chạy chương trình mà không đổi gì. Ở gần nhiệt độ nào thì lực đẩy và lực hút bù trừ nhau? Rồi cho chất khí nhiều chỗ hơn bằng `-room 2`, và ít chỗ hơn bằng `-room 0.1`. Nhiệt độ ấy có thay đổi không?
- Ở 200 K, lực hút lấy đi nhiều hơn hẳn so với ở 700 K, mà thung lũng thì vẫn là một. Điều gì đã thay đổi?
- Trong một chất khí loãng, chương trình cho chúng bù trừ nhau ở 489 K. Argon đo thật thì ở gần 406 K [@webbook2026, argon, isobar at 1 bar]. Hãy thử một thung lũng có hình khác, `-depth 0.990 -bottom 381.5`. Một công thức có thể đúng điều gì ở đáy thung lũng mà vẫn sai điều gì khác?
:::

## Một nguyên tử trung hoà hút bằng cách nào?

Bây giờ ta biết lực hút mạnh đến đâu. Ta chưa biết nó từ đâu đến. Một nguyên tử argon có 18 electron và 18 proton, và nhìn từ xa thì chúng triệt tiêu nhau.

Nhưng hãy nghĩ về đám mây như những electron mà lúc nào cũng phải ở một chỗ nào đó. Tính trung bình, chúng trải đều quanh hạt nhân. Vào một khoảnh khắc nào đó, có thể bên trái có nhiều hơn bên phải một chút. Khi ấy, trong khoảnh khắc đó, nguyên tử có một phía âm và một phía dương. Nó là một lưỡng cực, một lưỡng cực tí hon vừa có đã mất, rồi lại đến theo hướng khác.

Láng giềng của nó làm gì? Hãy nhìn @fig:sti-clouds-lean, và lấy ngón tay che nguyên tử bên phải của mỗi cặp. Đám mây bên trái nghiêng sang trái, nên phía phải của nó trống và dương. Phía này hút các electron của láng giềng. Giờ hãy nhấc ngón tay lên: đám mây của láng giềng cũng nghiêng sang trái. Dương đối diện với âm, và hai nguyên tử hút nhau.

::: figure fig:sti-clouds-lean {fig=p1-14-clouds-lean width=1 interactive=clouds-lean}
Ba khoảnh khắc của hai nguyên tử không mang điện tích. Chấm đen là hạt nhân, còn đĩa tròn là đám mây electron. Độ nghiêng được vẽ quá lớn so với thật rất nhiều. Khi một đám mây nghiêng thì đám mây kia nghiêng theo, và các mũi tên chỉ lực hút.
:::

Thế nếu đám mây bên trái nghiêng về phía kia? Khi ấy phía âm của nó đối diện với láng giềng và đẩy các electron ở đó ra xa. Láng giềng nghiêng sang phải, và lại dương đối diện với âm. Hướng nghiêng không quan trọng. Nếu hai đám mây nghiêng mà không để ý đến nhau, thì chúng sẽ đẩy nhau cũng nhiều như hút nhau. Nhưng láng giềng nghiêng theo, nên lần nghiêng nào cũng kết thúc bằng một lực hút.

Khoảng cách được tính hai lần. Tác động của một lưỡng cực nhỏ lên một đám mây yếu đi tám lần khi khoảng cách tăng gấp đôi. Vậy láng giềng nghiêng ít đi tám lần. Rồi độ nghiêng ấy phải tác động ngược lại qua cùng khoảng cách, và thế là mất thêm một thừa số tám nữa. Năng lượng giảm $8 \times 8 = 64 = 2^6$ lần. Luỹ thừa sáu trong @eq:sti-well từ đó mà ra.

Lực hút giữa những đám mây cùng nghiêng gọi là **lực phân tán**. Phép tính cẩn thận được làm bằng cơ học lượng tử, và ở đó không ai hỏi đám mây nào nghiêng trước. Hai đám mây là một hệ, và hệ ấy có ít năng lượng hơn một chút khi các electron của chúng chuyển động nhịp nhàng với nhau.

## Nhiều electron hơn, lực hút mạnh hơn

Một đám mây lớn có nhiều electron, trong đó một số ở xa hạt nhân, thì dễ bị xô lệch. Một đám mây nhỏ bám sát hạt nhân thì không. Vậy lực hút phải tăng dần từ trên xuống dưới trong bảng tuần hoàn. Bạn có thể thấy điều đó sau cửa kính một chiếc tủ ở trường: chlorine là chất khí, bromine là chất lỏng, iodine là chất rắn. Cả ba đều là phân tử gồm hai nguyên tử giống nhau, không có lưỡng cực. @fig:sti-halogens-line có các con số, cùng với các khí hiếm ở bên cạnh.

::: figure fig:sti-halogens-line {fig=p1-14-halogens-line width=1}
Điểm sôi ở áp suất của không khí ở mực nước biển, của những hạt không có lưỡng cực nào. Giá trị lấy từ [@rossini1952], neon từ [@webbook2026], bromine và iodine tính từ áp suất hơi trong [@linstrom2026].
:::

Cả hai đường đều đi lên suốt. Helium nằm dưới cùng, với hai electron ở sát hạt nhân. Nó sôi ở 4,2 K, thấp hơn mọi chất khác trong cuốn sách này. Fluorine và argon đều có 18 electron, và chúng sôi ở 85 K và 87 K. Trông như thể chỉ cần biết số electron là đủ.

Không phải vậy. Krypton có 36 electron và sôi ở 120 K. Chlorine chỉ có 34, mà sôi ở 239 K, cao gấp đôi. Trong chlorine, các electron ngoài bị giữ lỏng hơn, và phân tử thì dài. Nó có thể áp cả sườn vào một láng giềng. Vì vậy, chỉ đếm electron khi so các phân tử cùng loại. Trong cùng một họ, quy tắc này chắc chắn. Giữa các họ khác nhau, nó là một lời đoán đầu tiên.

## Chạm vào nhau cũng có giá trị

Có thử riêng được bề mặt chạm nhau, trong khi giữ nguyên số electron không? Tự nhiên đã làm sẵn phép thử ấy cho ta. Có ba phân tử cùng công thức $\ce{C5H12}$.

::: example ex:sti-pentanes (Cùng số nguyên tử, khác hình dạng)
Cả ba phân tử trong @fig:sti-three-pentanes đều có 5 nguyên tử carbon, 12 nguyên tử hydrogen và $5\times6 + 12 = 42$ electron. Không phân tử nào có lưỡng cực đáng kể. Điểm sôi của chúng là 36,1 °C, 27,9 °C và 9,5 °C [@rossini1947, p. 132]. Số nào ứng với phân tử nào?

Mạch dài có thể nằm dọc theo một mạch dài khác, và hai mạch chạm nhau trên suốt chiều dài. Phân tử tròn chỉ chạm láng giềng ở vài điểm, như hai quả bóng chạm nhau. Bề mặt chạm nhau càng nhiều thì càng nhiều phần của các đám mây đủ gần để cùng nghiêng. Vì vậy mạch dài sôi cao nhất và quả bóng sôi thấp nhất. Trong một căn phòng 20 °C, chất đầu là chất lỏng còn chất cuối là chất khí.
:::

::: figure fig:sti-three-pentanes {fig=p1-14-three-pentanes width=1}
Pentane, 2-methylbutane và 2,2-dimethylpropane, cùng với điểm sôi. Từ trái sang phải, phân tử tròn dần.
:::

Làm mạch dài thêm thì cả hai thứ cùng tăng, số electron và bề mặt. Bạn biết kết quả từ đời sống hằng ngày. @fig:sti-chain-length đi từ khí thiên nhiên đến xăng.

::: figure fig:sti-chain-length {fig=p1-14-chain-length width=1}
Điểm sôi của các mạch thẳng từ $\ce{CH4}$ đến $\ce{C9H20}$ [@rossini1947, pp. 132 to 135]. Những điểm rỗng là chất khí ở 20 °C.
:::

Mỗi nguyên tử carbon thêm vào đều nâng điểm sôi lên. Nhưng các bước ngắn dần: 73 độ khi đi từ một carbon lên hai, 25 độ từ tám lên chín. Mắt xích thứ mười thêm cho một mạch dài ít hơn mắt xích thứ hai thêm cho một mạch ngắn. Đi tiếp đến hai mươi nguyên tử carbon và hơn nữa, bạn có sáp của cây nến. Cầm trong tay, nó là chất rắn, và các phân tử của nó được giữ lại với nhau chỉ nhờ những đám mây nghiêng.

Vậy một lực hút yếu có thể thành mạnh, nếu nó tác dụng ở nhiều chỗ cùng một lúc. Không con vật nào cho thấy điều đó rõ hơn con tắc kè. Nó chạy lên tường kính và treo mình trên trần nhà. Trên bàn chân nó không có keo. Các ngón chân mang những hàng lông mảnh, và mỗi sợi lông chẻ thành những đầu nhỏ rộng khoảng 0,2 µm (@fig:sti-gecko-foot).

::: figure fig:sti-gecko-foot {fig=p1-14-gecko-foot width=1}
Từ ngón chân của con tắc kè đến những phân tử chạm vào tường. Hình vẽ dựa theo lời văn của [@autumn2002]. Hình dạng và kích thước không theo tỉ lệ.
:::

Năm 2002, một nhóm quanh Kellar Autumn đã đo lực hút của một sợi lông [@autumn2002]. Nó vào khoảng 40 µN, bằng trọng lượng của 4 mg. Họ cũng hỏi lực hút ấy từ đâu ra. Nếu nhờ một màng nước mỏng, thì lông phải bám tốt hơn trên bề mặt mà nước làm ướt được. Nhưng lông bám trên một bề mặt đẩy nước cũng tốt như thế. Vậy còn lại lực phân tán. Một sợi lông riêng lẻ gần như chẳng giữ được gì, nhưng con vật có rất nhiều sợi.

Thế thì tại sao xếp chồng hai cái cốc lên nhau, chúng không dính vào nhau? Vì chúng chỉ chạm nhau ở vài điểm. Dưới kính hiển vi, bề mặt nào cũng có đồi và thung lũng, và ở chỗ khe hở rộng vài nanomét thì lực hút gần như không còn gì. Lông của con tắc kè thì uốn mình vào các thung lũng.

::: model mod:sti-dispersion (Những đám mây cùng nghiêng) {lean="none: a model in words, tested by boiling points"}
Hai phân tử nào cũng hút nhau, vì các đám mây electron của chúng cùng xê dịch. Năng lượng của lực hút này giảm theo luỹ thừa sáu của khoảng cách. Nó lớn hơn khi các phân tử có nhiều electron hơn, khi các electron ấy bị giữ lỏng, và khi các phân tử chạm nhau trên một bề mặt lớn hơn. Hình ảnh một đám mây nghiêng chỉ giúp ta suy nghĩ. Lực hút mạnh đến đâu thì phải đo hoặc tính.
:::

Lực hút này luôn có mặt. Bất cứ thứ gì khác tác dụng giữa hai phân tử đều cộng thêm vào nó. Ở nhiều chất, nó là phần lớn nhất, ngay cả khi các phân tử có lưỡng cực. Sao lại thế được? Mục tiếp theo đem hai thứ ra cân với nhau.

::: check chk:clouds-that-lean
1. Chất nào sôi cao hơn, $\ce{SiH4}$ hay $\ce{CH4}$? Hãy nêu một lí do, và nhìn vào số electron.
2. Hai phân tử theo mô hình ở @eq:sti-well đứng cách nhau gấp ba lần khoảng cách $r_0$. Còn lại bao nhiêu phần của độ sâu?
3. "Các nguyên tử helium không hút nhau, vì helium không có điện tích." Câu này sai ở đâu, và con số nào cho thấy điều đó?
4. Butane sôi ở $-0{,}5$ °C. Đồng phân $\ce{(CH3)3CH}$ của nó có cùng số electron. Chất này sôi cao hơn hay thấp hơn?
5. Vì sao con tắc kè cần nhiều sợi lông mảnh, chứ không phải một miếng đệm dày?
:::

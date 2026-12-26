---
title: Một tỉ số cho hai chiếc hộp
source: content/E2-environmental-chemistry/02-will-it-move-will-it-last/01-one-ratio-for-two-boxes.md
source_hash: 460a3a17
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cái chai có hai phòng {#sec:mvl-two-rooms}

Một chai nước có ga đứng trong bếp. Bạn đã uống một nửa rồi vặn chặt nắp. Một lúc sau, trong chai không còn gì chuyển động. Không một bọt khí nào nổi lên. Bên dưới là nước, bên trên là khí, và carbon dioxide có ở cả hai.

Chỗ nào có nhiều hơn: một lít nước hay một lít khí?

Phần đông trả lời: trong nước, vì thế mới gọi là nước có ga. Câu trả lời đúng là hai bên gần như bằng nhau. Ở nhiệt độ phòng, một lít khí chứa carbon dioxide gấp 1,2 lần một lít nước bên dưới. Lúc đầu nạp mạnh hay nhẹ cũng không thay đổi điều đó. Nếu bạn xả một nửa lượng khí rồi lại đợi, cả hai con số đều nhỏ đi, còn *tỉ số* của chúng vẫn là 1,2 như trước.

Làm sao cái chai biết được một con số như thế? Hãy nhìn mặt nước bằng đôi mắt thấy được phân tử (@fig:mvl-equal-traffic).

::: figure fig:mvl-equal-traffic {fig=e2-02-equal-traffic width=1}
Một cái chai đóng kín sau một thời gian dài. Trong mỗi khoảnh khắc, bao nhiêu phân tử rời khỏi nước thì bấy nhiêu phân tử trở về, nên các mũi tên to bằng nhau. Số phân tử trong hai phòng thì khác nhau. Hình vẽ, các con số là tự nghĩ ra.
:::

Phân tử khí va vào mặt nước suốt, và một số ở lại trong nước. Phân tử trong nước cũng lên đến mặt nước suốt, và một số thoát ra ngoài. Mỗi giây có bao nhiêu phân tử đi xuống? Điều đó tuỳ thuộc bên trên có bao nhiêu: bên trên nhiều gấp đôi thì số lần va cũng gấp đôi. Bao nhiêu phân tử đi lên? Điều đó tuỳ thuộc bên dưới có bao nhiêu. Cuối cùng hai dòng bằng nhau. Khi ấy các con số đứng yên, còn các phân tử thì không.

Giả sử mỗi giây, trong số phân tử của một lít không khí có một tỉ lệ $a$ đi xuống, và trong số phân tử của một lít nước có một tỉ lệ $w$ đi lên. Khi hai dòng bằng nhau thì

$$ a\,c_\mathrm{air} = w\,c_\mathrm{water}, \qquad \text{do đó} \qquad \frac{c_\mathrm{air}}{c_\mathrm{water}} = \frac{w}{a}. $$ {#eq:mvl-traffic}

Vế phải không có một lượng chất nào. Tỉ số không phụ thuộc vào việc bạn cho vào bao nhiêu. Nó phụ thuộc vào việc phân tử rời phòng này dễ đến đâu và rời phòng kia dễ đến đâu. Đây là một hằng số cân bằng như trong P2, cho một "phản ứng" chẳng làm gì ngoài việc đưa một phân tử qua cửa.

::: definition def:mvl-partition-coefficient (Hệ số phân bố) {lean="none: một định nghĩa"}
**Hệ số phân bố** (partition coefficient) của một chất giữa hai hộp 1 và 2 là tỉ số hai nồng độ của nó khi không còn gì thay đổi nữa:
$$ K_{12} = \frac{c_1}{c_2}. $$ {#eq:mvl-partition}
Với những lượng nhỏ và những lượng nhỏ hơn nữa, nó có cùng một giá trị. Nó thay đổi theo nhiệt độ.
:::

Hãy đọc nó bằng một câu: *$K = 10$ nghĩa là trong mỗi lít của hộp 1 có nhiều gấp mười lần trong mỗi lít của hộp 2.* Điều quan trọng nằm ở mấy chữ "trong mỗi lít". Bỏ chúng đi thì bạn sẽ sai một nửa số lần. Lát nữa ta sẽ nói đến chuyện này.

Và hãy để ý hộp nào nằm ở tử số. $K_{12}$ và $K_{21}$ là cùng một sự thật: khi số này là 10 thì số kia là 0,1. Trong tập này, chữ thứ nhất luôn là hộp nằm trên vạch phân số. $K_\mathrm{aw}$ là không khí (air) trên nước (water).

::: figure fig:mvl-three-views {fig=e2-02-three-views-between-two-boxes width=1}
Một sự việc dưới ba cách nhìn. Trái: cái bạn thấy, một cái chai trong đó không có gì chuyển động. Giữa: các hạt, đi theo cả hai chiều. Phải: các kí hiệu. Hình vẽ.
:::

*Vì sao tỉ số không phụ thuộc vào lượng chất?* Vì ta đã nghĩ đến những phân tử không gặp nhau. Trong một lít nước sông bẩn, cứ một tỉ phân tử nước mới có một phân tử chất bẩn. Quanh nó chỉ có nước, và nó không biết trong sông có hai hay ba phân tử cùng loại. Trong tập này, hầu như thứ gì cũng loãng như thế. Trong một thùng dung môi nguyên chất thì khác, và ở đó tỉ số không còn đúng.

## Bao nhiêu, chứ không chỉ đậm đến đâu {#sec:mvl-size-counts}

::: figure fig:mvl-ratio-ten {fig=e2-02-ratio-ten width=1}
Cả hai hình đều có $K = 10$: trong mỗi ô vuông của phòng trên có nhiều phân tử gấp mười lần. Bên trái, hai phòng to bằng nhau, và phần lớn phân tử ở trên. Bên phải, phòng dưới to gấp hai mươi lần, và phần lớn phân tử ở dưới. Hình vẽ, các chấm được đếm.
:::

Hãy nhìn @fig:mvl-ratio-ten. Trong cả hai hình, tỉ số là 10, vậy mà ở hình bên phải, phần lớn chất lại nằm trong phòng có hỗn hợp *loãng* hơn. Chỉ vì phòng ấy rộng hơn rất nhiều.

Vậy câu hỏi "nó ở đâu?" có hai phần. Tỉ số cho biết hộp này đậm gấp mấy lần hộp kia. Thể tích cho biết mỗi hộp rộng đến đâu. Lượng chất là nồng độ nhân với thể tích:

$$ \frac{\text{lượng trong 1}}{\text{lượng trong 2}} = \frac{c_1V_1}{c_2V_2} = K_{12}\,\frac{V_1}{V_2}. $$ {#eq:mvl-amounts}

Có một cách nghĩ rất hay về chuyện này. Một lít của hộp 1 chứa bằng $K_{12}$ lít của hộp 2. Vậy bạn có thể *đổi* hộp 1 lấy một hộp có thể tích $K_{12}V_1$ đựng đầy thứ của hộp 2. Đổi xong, cả thế giới chỉ còn một thứ, và trong cùng một thứ thì chất chia nhau theo thể tích. Ta sẽ gọi thể tích ấy là *lượng nước chứa được bằng ấy*. Ở cuối chương, nó cho ta cả Trái Đất trong ba dòng.

::: example ex:mvl-benzene-glass (Benzene trong một cái chai kín)
Benzene là một chất lỏng lấy từ dầu mỏ, và cũng có trong khói của đám cháy. Ở 25 °C, tỉ số không khí-nước của nó là $K_\mathrm{aw} = 0{,}22$; @sec:mvl-kaw cho thấy con số này từ đâu ra. Một cái chai kín một lít chứa nước đến một nửa, trong nước có một chút benzene. Bao nhiêu phần của benzene nằm trong không khí của chai?

Trước hết hãy đoán: trong mỗi lít không khí có bằng một phần năm trong mỗi lít nước, vậy có lẽ là một phần năm.

Phép tính: đổi nửa lít không khí. Nó chứa bằng $0{,}224 \times 0{,}5 = 0{,}112$ L nước. Thế giới bây giờ là $0{,}112 + 0{,}5 = 0{,}612$ L nước, và phần của không khí là $0{,}112/0{,}612 = 0{,}18$.

*Điều này có nghĩa là:* 18 phần trăm của benzene ở phía trên mặt nước. Khi có người mở chai, phần này đi ra. Đóng chai lại rồi đợi: 18 phần trăm của chỗ còn lại lại ở phía trên. Sau năm lần mở, trong nước chỉ còn 36 phần trăm. Vì thế một mẫu nước sông cần đo benzene được đựng trong một cái chai đầy đến miệng, dưới nắp không có chút không khí nào.
:::

::: figure fig:mvl-bottle {fig=e2-02-bottle-of-benzene width=1}
Cái chai của @ex:mvl-benzene-glass với hai phần của nó, và cũng cái chai ấy khi đầy đến miệng. Tính từ hằng số trong Sander 2023 [@sander2023].
:::

::: check chk:mvl-ratio
@fig:mvl-check-ratio cho thấy một chiếc hộp có hai phòng sau một thời gian dài.

1. Hãy đếm các chấm. Tỉ số $K$ của phòng trên so với phòng dưới là bao nhiêu?
2. Phòng dưới được làm to gấp đôi, rồi bạn đợi. $K$ có thay đổi không? Phần phân tử ở phòng trên có thay đổi không?
3. Một người bạn nói: "$K = 1$ nghĩa là mỗi phòng có một nửa chất." Khi nào thì bạn ấy đúng?
:::

::: figure fig:mvl-check-ratio {fig=e2-02-check-ratio width=1}
Dùng cho @chk:mvl-ratio. Mỗi ô vuông của lưới là một lít. Các chấm là tự nghĩ ra, và bạn có thể đếm chúng.
:::

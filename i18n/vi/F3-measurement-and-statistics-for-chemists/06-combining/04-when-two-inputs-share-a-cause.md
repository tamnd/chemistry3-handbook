---
title: Khi hai đại lượng đầu vào chung một nguyên nhân
source: content/F3-measurement-and-statistics-for-chemists/06-combining/04-when-two-inputs-share-a-cause.md
source_hash: cd602945
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cần 75 mL một dung dịch, và bạn có một pipet 25 mL. Hãng làm pipet cho phép sai số 0,03 mL. Bạn lấy đầy pipet ba lần và rót tất cả vào một bình. Bạn biết 75 mL ấy rõ đến đâu?

Trông thì dễ. Giới hạn 0,03 mL cho độ không đảm bảo đo chuẩn $0{,}03/\sqrt{3} = 0{,}017$ mL, theo @eq:bud-flat. Trong tổng có ba thể tích, vậy các bình phương cộng lại: $\sqrt{3} \times 0{,}017 = 0{,}030$ mL.

Nhưng chỉ có *một* cái pipet. Vạch vòng của nó nằm hơi cao hoặc hơi thấp, ta không biết là bên nào. Giữa lần lấy đầy thứ nhất và lần thứ ba, vạch ấy không nhúc nhích.

## Ba lần cùng một vạch {#sec:prp-one-pipette}

Nếu vạch cao hơn 0,02 mL thì cả ba lần lấy đầy đều dư 0,02 mL, và tổng dư 0,06 mL. Không lần nào bù được cho lần khác. Vậy độ không đảm bảo này không lớn theo $\sqrt{3}$. Nó lớn gấp 3 (@fig:prp-pipettes).

::: figure fig:prp-pipettes {fig=f3-06-pipettes width=0.9}
Ba lần lấy đầy rót vào một bình, làm ở tám phòng thí nghiệm. (a) Ba cái pipet, mỗi cái có sai số riêng: thường cái này bù cho cái kia. (b) Một cái pipet, ba lần: lần nào sai số của nó cũng trở lại. Các sai số là số mô phỏng, với $u = 0{,}017$ mL cho mỗi pipet, và được vẽ lớn hơn các thể tích 300 lần.
:::

::: example ex:prp-pipette (75 mL từ một cái pipet)
*Vạch vòng.* Một nguyên nhân cho cả ba lần lấy đầy: $3 \times 0{,}0173 = 0{,}052$ mL.

*Bàn tay.* Mỗi lần bạn dừng ở vạch hơi khác một chút. Cho rằng các lần lấy đầy lặp lại phân tán 0,010 mL. Lần nào cũng là may rủi mới: $\sqrt{3} \times 0{,}010 = 0{,}017$ mL.

*Tất cả.* Vạch vòng và bàn tay không biết gì về nhau: $\sqrt{0{,}052^2 + 0{,}017^2} = 0{,}055$ mL, tức 0,07 phần trăm của 75 mL.

Nếu coi vạch có ba sai số riêng rẽ thì ta đã nói 0,035 mL.
:::

Bạn có thấy ta đã làm gì không? Ta hỏi về từng *nguyên nhân*, chứ không hỏi về từng lần lấy đầy. Vạch vòng có một dòng, bàn tay có một dòng. Sau đó mọi thứ như cũ.

## Số hạng không chịu biến đi {#sec:prp-shared}

Hãy trở lại @der:prp-squares. Tất cả treo vào một bước: tích $e_x e_y$ dương cũng thường như âm, nên trung bình của nó bằng không. Trong bốn ô của @fig:prp-four-boxes, hai tích là $+1$ và hai tích là $-1$.

Nếu hai đại lượng đầu vào có cùng một nguyên nhân thì hai trong bốn ô không bao giờ xảy ra được. Nếu $e_x$ là $+1$ thì $e_y$ cũng là $+1$.

::: derivation der:prp-shared (Hai đại lượng đầu vào với một sai số) {lean="none: trường hợp hai sai số bằng nhau trong đồng nhất thức eq:prp-cross"}
1. Cho hai sai số có một nguyên nhân, nên lần nào $e_y = e_x$.
2. Khi đó sai số của tổng là $2e_x$, và sai số của hiệu là $e_x - e_x = 0$.
3. Vậy các độ không đảm bảo là
$$ u(x + y) = 2u(x) \qquad\text{và}\qquad u(x - y) = 0. $$ {#eq:prp-shared}
4. Ở giữa hai trường hợp, trung bình của $e_x e_y$ không bằng không, cũng không lớn hết mức. Khi đó góc trong @fig:prp-right-angle không vuông mà cũng không duỗi thẳng.
:::

Hai đại lượng đầu vào có sai số cùng lên cùng xuống thì có **độ không đảm bảo tương quan**. Trong một tổng, đó là điều rủi, còn trong một hiệu, đó là món quà (@fig:prp-shared-and-separate). Bạn đã dùng món quà này nhiều lần. Cân theo hiệu trên cùng một cái cân, và số không bị sai của nó biến mất, như ở @eq:val-difference. So nước muối với nước trong cùng một cái ca, và cái vạch biến mất (@sec:bud-cancel).

::: figure fig:prp-shared-and-separate {fig=f3-06-shared-and-separate width=0.95}
Hai đại lượng đầu vào, mỗi đại lượng có $u = 1$ g. Khi nguyên nhân riêng rẽ, tổng và hiệu chưa chắc chắn như nhau. Khi có một nguyên nhân, tổng nhận nó hai lần, còn hiệu chẳng nhận gì.
:::

Bản hướng dẫn có một ví dụ với mười điện trở. Tất cả đều được so với một điện trở chuẩn 1000 Ω, có độ không đảm bảo 0,1 Ω. Mắc nối tiếp, chúng có 10 000 Ω với độ không đảm bảo 1 Ω. Ai cộng các bình phương thì được 0,32 Ω, và bản hướng dẫn gọi cách ấy là không đúng [@jcgm2008, 5.2.2].

## Mỗi nguyên nhân một ô {#sec:prp-one-cell}

Làm sao tìm ra những cặp như thế? Có một công thức cho chúng, mỗi cặp đại lượng đầu vào thêm một chữ mới. Bạn cần đến nó khi chỉ biết các con số mà không biết chúng từ đâu ra. Còn nếu biết chúng từ đâu ra thì có cách đơn giản hơn. Hãy nhìn các đại lượng đầu vào, và hỏi mỗi cặp ba câu:

1. Có phải cùng một dụng cụ đo cả hai không?
2. Đằng sau cả hai có cùng một dung dịch, một chuẩn hay một bảng tra không?
3. Có phải cùng một phỏng đoán dùng cho cả hai không, chẳng hạn nhiệt độ của căn phòng?

Với mỗi câu "có", hãy viết nguyên nhân chung thành một đại lượng đầu vào riêng. Trong bảng tính của @fig:prp-sheet nó có một ô, và mọi đại lượng cần đến nó đều nhìn vào ô ấy. Rồi dịch ô ấy một lần. Bước dịch đi qua cả công thức, trên mọi con đường cùng một lúc, và cái gì triệt tiêu được sẽ tự triệt tiêu. Bản hướng dẫn cũng khuyên như vậy [@jcgm2008, 5.2.4].

::: example ex:prp-one-cell (Hai lần cân trên một cái cân)
Một cái cốc nặng 100 g, và khi có muối nó nặng 105 g. Số hiện có bước 0,1 g, vậy mỗi số đọc có $u = 0{,}029$ g. Hệ số của cân là 1 với $u = 0{,}01$. Có bao nhiêu muối?

*Bảng tính sai.* Cho mỗi lần cân một hệ số riêng: 1 phần trăm của 105 g là 1,05 g, và 1 phần trăm của 100 g là 1,00 g. Các bình phương cho 1,45 g với 5 g muối. Như thế là 29 phần trăm.

*Bảng tính đúng.* Một ô cho hệ số $q$, và công thức $(D_2 - D_1)/q$. Dịch $q$ đi 0,01, và kết quả dịch đi 0,05 g. Hai số đọc góp thêm $\sqrt{2} \times 0{,}029 = 0{,}041$ g. Tất cả là 0,06 g, tức 1,3 phần trăm.
:::

## Một đám mây gồm các cặp {#sec:prp-cloud}

Đôi khi chẳng ai nói cho bạn biết hai dãy số chung một nguyên nhân, nhưng chính các con số cho thấy điều đó. Ở Chương 4, Rayleigh cân quả cầu của ông lúc rỗng và lúc đầy trong ba tuần (@sec:tru-globe). Hãy lấy mỗi lần cân đầy đi với trung bình của lần cân rỗng ngay trước và ngay sau nó, như ông đã làm. (Lần cuối không có lần rỗng nào ở sau.) Như thế được bảy cặp, và mỗi cặp là một điểm trong @fig:prp-cloud-of-pairs.

::: figure fig:prp-cloud-of-pairs {fig=f3-06-cloud-of-pairs width=0.95}
Bảy cặp lần cân của một quả cầu. (a) Khi quả cầu rỗng cần nhiều quả cân hơn thường lệ thì quả cầu đầy cũng vậy, và các điểm đi theo một đường. (b) Hiệu của mỗi cặp, so với trung bình của các hiệu và vẽ cùng tỉ lệ. Nó phân tán ít hơn năm lần. Số liệu: [@rayleigh1893].
:::

Các lần cân rỗng phân tán 0,78 mg, các lần cân đầy 0,81 mg. Quy tắc cho nguyên nhân riêng rẽ nói trước rằng các hiệu phân tán $\sqrt{0{,}78^2 + 0{,}81^2} = 1{,}13$ mg. Thật ra chúng phân tán 0,16 mg. Mỡ mới trên khoá, và một cái cân không chịu đứng yên, đã đẩy cả hai con số về cùng một phía.

Vậy đây là phép thử. Nếu có những cặp lặp lại, đừng gộp hai độ phân tán. Hãy tính hiệu *cho từng cặp*, rồi lấy độ phân tán của các hiệu. Các con số biết về nguyên nhân của chúng nhiều hơn bạn.

## Lại viên kim cương {#sec:prp-diamond-again}

Giờ ta trả lời được một câu hỏi đã bỏ ngỏ. Ở @ex:prp-diamond ta được $1{,}896 \pm 0{,}106$ kJ/mol cho bước từ than chì lên kim cương. Các tác giả có cùng giá trị ấy với ±0,085. Họ tính nhầm chăng?

Họ không dùng hai lượng nhiệt riêng rẽ. Kim cương và than chì được đốt trong cùng một nhiệt lượng kế, nên thí nghiệm cho *tỉ số* của hai lượng nhiệt, $1{,}004820 \pm 0{,}000216$ [@prosen1944]. Mọi thứ sai ở nhiệt lượng kế này đều có mặt trong cả hai, và triệt tiêu. Nhiệt của kim cương trong bảng của ta được tính từ tỉ số ấy và từ nhiệt của than chì, $H$:
$$ H_\mathrm{diamond} - H_\mathrm{graphite} = (\qty{1.004820}{} - 1)\,H_\mathrm{graphite}. $$

Trong công thức này, diamond là kim cương và graphite là than chì.

::: example ex:prp-diamond-again (Một ô cho than chì)
*Dịch tỉ số.* $0{,}000216 \times 393{,}447 = 0{,}085$ kJ/mol.

*Dịch nhiệt của than chì.* $0{,}004820 \times 0{,}045 = 0{,}0002$ kJ/mol.

*Tất cả.* $1{,}896 \pm 0{,}085$ kJ/mol, đúng như các tác giả ghi.
:::

Dấu ± của than chì gần như biến mất, vì nó có mặt trong cả hai. Thế còn 0,096 của kim cương là gì? Nó là $\sqrt{0{,}085^2 + 0{,}045^2}$. Điều chưa chắc của than chì đã nằm sẵn bên trong. Khi gộp 0,096 với 0,045, ta đã trả tiền cho than chì hai lần (@fig:prp-diamond-roads).

::: figure fig:prp-diamond-roads {fig=f3-06-diamond-roads width=0.9}
Hai bảng tính cho một kết quả. (a) Khi cả hai lượng nhiệt là đại lượng đầu vào riêng, độ không đảm bảo của than chì bị tính hai lần. (b) Khi dùng tỉ số và một lượng nhiệt, nó gần như biến mất. Các thanh tính bằng kJ/mol. Số liệu: [@prosen1944].
:::

Vậy có một bảng số tốt vẫn chưa đủ. Bạn còn phải biết các số ấy đã được làm ra thế nào. Trước khi trừ hai giá trị trong cùng một bảng, hãy xem chúng có đứng trên cùng một cái chân không.

::: check chk:when-two-inputs-share-a-cause
1. Bạn đặt mười quả cân 10 g lên một cái cân. Mỗi quả đúng đến 1 mg. Độ không đảm bảo của 100 g là bao nhiêu nếu mười sai số riêng rẽ? Còn nếu cả mười quả được so với một quả cân chuẩn mà chính nó có độ không đảm bảo 1 mg?
2. Một thể tích là hiệu của hai số đọc trên cùng một buret. Buret được làm đầy một lần, và mọi vạch của nó đều thấp hơn 0,02 mL. Điều đó làm gì với thể tích?
3. Bạn tìm khối lượng riêng bằng một cái thước: chiều dài, chiều rộng và chiều cao của một khối. Thước dài hơn mức đúng 0,5 phần trăm. Thể tích lệch bao xa?
4. Vì sao đám mây các cặp của Rayleigh không nói được các lần cân chung nguyên nhân *nào*?
:::

---
title: Ai đã nói cho cái chai biết?
source: content/A1-quantitative-analysis/03-standards/01-who-told-the-bottle.md
source_hash: a7969b62
translator: agent:vi-2026-12
reviewed_by: ""
---

Một viên thuốc phải có 500 mg một acid. Phòng thí nghiệm hoà tan nó, thêm dung dịch sodium hydroxide cho đến khi toàn bộ acid đã phản ứng, rồi đọc thể tích. Sau đó có người tính:

$$ \text{lượng acid} = \text{thể tích base} \times \text{nồng độ base.} $$

Thể tích được đọc ở đây, hôm nay. Nồng độ được đọc trên một cái nhãn. Nếu nhãn sai 2 phần trăm thì viên thuốc sai 2 phần trăm, dù bạn đọc burette giỏi đến đâu.

## Con số nào cũng dựa vào một con số khác {#sec:std-chain}

Vậy ta hỏi cái nhãn câu hỏi của một em bé: sao bạn biết? Nó trả lời: "Từ một loại muối tên là potassium hydrogen phthalate (kali hiđrophtalat). Có người đã cân nó, và tôi phải khớp với nó." Thế sao muối ấy biết? "Từ tờ giấy đi kèm với lọ của tôi." Tờ giấy nói rằng 99,9934 phần trăm khối lượng là muối này. Còn tờ giấy thì sao mà biết?

@fig:std-chain có cả cuộc trò chuyện. Mỗi mắt xích là một phép so sánh. Ở đây, thứ bên trái được đo *so với* thứ bên phải.

::: figure fig:std-chain {fig=a1-03-chain-to-the-unit width=1}
Một chuỗi so sánh, từ viên thuốc đến các đơn vị. Dưới mỗi mắt xích là việc người ta đã làm, và con số đáng tin đến mức nào. Các con số là của chương này.
:::

Tập F3 đã gặp một chuỗi như thế với cái cân và các quả cân (@sec:man-chain). Ở đó mỗi mắt xích là một khối lượng, và chuỗi đi ngược về một định nghĩa của kilôgam. Ở đây ta đi từ một khối lượng đến một lượng chất, và bước ấy cần đến hoá học: một chất rắn mà bạn biết công thức, và nó đúng là thứ mà công thức nói.

Có hai điều về chuỗi đáng để dừng lại một chút. Điều thứ nhất là nỗi ngờ lớn dần dọc đường. Trong chuỗi của chúng ta, tờ giấy chắc đến 0,004 phần trăm, cái chai đến 0,12 phần trăm, và viên thuốc không thể tốt hơn cái chai. Không mắt xích nào cho được nhiều hơn những gì nó đã nhận.

Điều thứ hai còn tệ hơn, vì nó không gây tiếng động nào. Giả sử ở một chỗ trong chuỗi, không ai so sánh gì cả. Có người ghi "0,1 mol/L" lên chai vì đã cân 4 g sodium hydroxide cho một lít, mà một phần trong 4 g ấy là nước. Trong @fig:std-breaks, mắt xích này là một phỏng đoán. Giờ thì mọi thứ ở bên trái nó cũng là phỏng đoán. Các phép chuẩn độ khớp nhau đến chữ số thứ ba, và bản báo cáo trông vẫn đẹp như mọi khi.

::: figure fig:std-breaks {fig=a1-03-chain-breaks width=1}
Một mắt xích là phỏng đoán. Mọi kết quả dựa vào nó đều là phỏng đoán, vậy mà chúng vẫn khớp với nhau. Các con số do chúng tôi đặt ra.
:::

::: pitfall pit:std-four-digits (Bốn chữ số không phải là một phép so sánh)
"0,1000 mol/L" trên nhãn cho bạn biết người ta đã in nó cẩn thận đến đâu. Hãy hỏi thêm ba điều: nó đã được so với cái gì, vào ngày nào, và con số chắc đến đâu? Một cái nhãn trả lời đủ ba điều thì vẫn ngắn: "0,1006 mol/L, không chắc 0,0001 mol/L, so với phthalate, ngày 3 tháng 3". Nếu nhãn không có câu trả lời thì con số là một lời hứa của người bán, hoặc một niềm hi vọng.
:::

## Mắt xích cuối cùng của hoá học {#sec:std-current}

Chuỗi dừng ở đâu? Không phải ở thứ muối tinh khiết nhất thế giới, vì tờ giấy của nó cũng phải biết con số từ đâu đó. Nó dừng khi ta không còn so sánh chất này với chất khác nữa.

Viện đo lường quốc gia của Hoa Kỳ, NIST, lấy một phần muối phthalate, hoà tan nó, rồi để dòng điện tạo ra base (@fig:std-current-and-clock). Ở một điện cực, nước nhận electron:

$$ \ce{2 H2O + 2 e- -> H2 + 2 OH-} $$

::: figure fig:std-current-and-clock {fig=a1-03-current-and-clock width=1}
Một dòng điện tạo ra base, và cái đồng hồ nói nó chạy trong bao lâu. Số electron bằng số proton. Đây là sơ đồ của ý tưởng, không phải một thiết bị có thật. Dòng điện ở đây là một ví dụ.
:::

Mỗi electron tạo ra một ion hydroxide, và mỗi ion hydroxide lấy một proton của muối. Vậy lượng acid bằng lượng electron, và lượng electron là điện tích chia cho hằng số Faraday (@law:cor-faraday):

$$ n = \frac{I\,t}{F} . $$ {#eq:std-current}

Hãy nhìn xem những gì không còn ở đó nữa. Không burette, không chai và không một chất nào khác. Một dòng điện, một thời gian, một khối lượng và một hằng số đã thế chỗ chúng. Với nửa gam muối, tức 2,448 mmol, điện tích là $0{,}002448 \times 96\,485 = 236$ culông. Dòng điện 0,100 A cần 39 phút cho việc đó. Các nhà hoá học gọi phương pháp này là [phép đo điện lượng]{.idx}, và ở đây nó có nghĩa là đếm electron.

Tờ giấy của muối nói điều đó trong một câu khô khan. Con số đi ngược về các đơn vị qua hằng số Faraday, khối lượng mol, và các đơn vị của dòng điện, thời gian và khối lượng [@srm84l]. Một chuỗi so sánh kết thúc ở các đơn vị, với độ không đảm bảo đo đã biết ở mỗi mắt xích, được gọi là [liên kết chuẩn]{.idx}. Còn bản thân một đơn vị được làm ra thế nào thì đó là chuyện của Tập A11.

Vậy đây là câu trả lời cho câu hỏi ai đã nói cho cái chai: một loại muối đã nói, và muối ấy được một ampe, một giây và một kilôgam nói cho biết. Phải cần cả một phòng thí nghiệm mới làm được việc đó, một lần. Sau đó thì ai mua một lọ muối cũng có đầu cuối của chuỗi trên giá nhà mình, và chỉ cần một cái cân cho phần còn lại.

::: check chk:std-order
@fig:std-check-order có sáu mắt xích xếp sai thứ tự.

1. Hãy xếp chúng lại, từ kết quả đến đơn vị.
2. Mắt xích nào là mắt xích cuối cùng mà bạn cầm được trong tay?
3. Một trong số chúng không ghi độ không đảm bảo đo. Điều này làm gì với những mắt xích ở bên trái nó?
:::

::: figure fig:std-check-order {fig=a1-03-check-order-the-chain width=1}
Cho phần tự kiểm tra. Sáu mắt xích của một chuỗi, bị xáo trộn. Các con số do chúng tôi đặt ra.
:::

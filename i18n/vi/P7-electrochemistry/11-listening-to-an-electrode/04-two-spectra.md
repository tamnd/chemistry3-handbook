---
title: Hai phổ
source: content/P7-electrochemistry/11-listening-to-an-electrode/04-two-spectra.md
source_hash: b221797a
translator: agent:vi-2026-12
reviewed_by: ""
---

Đã đến lúc trở lại với cái vỏ thép. Ta có một bảng cho biết một điện trở, một lớp và một việc tự đi trông thế nào. Bây giờ ta có viết được tên bên cạnh đường cong ở trang đầu không?

## Một pin, từng điểm một {#sec:imp-the-cell}

Pin là một hình trụ, đường kính 21 mm và cao 70 mm. Nó đang giữ 30 phần trăm điện tích của mình. Một dụng cụ gửi vào nó 44 sóng, từ 10 000 Hz xuống đến 0,05 Hz, và các tác giả đưa số đọc cho mọi người dùng [@moertelmaier2025]. Họ đo 54 pin cùng một loại, và ta lấy pin đầu tiên. Mọi con số đều tính bằng ôm cho cả pin, vì không ai cho ta biết các điện cực bên trong lớn bao nhiêu.

::: figure fig:imp-measured-cell-named {fig=p7-11-measured-cell-named width=1}
Pin đầu tiên của bộ số liệu, với những cái tên khớp với nó. Vòng khuyên đánh dấu chỗ cắt trục. Các điểm ở tận bên trái, dưới trục, đến từ những sóng nhanh nhất. Số liệu từ [@moertelmaier2025].
:::

*Ở bên trái*, đường cong bắt đầu *dưới* trục. Ở đó, dòng điện đi sau điện áp. Không lớp nào làm thế. Một cuộn dây thì làm thế, và sợi dây nào cũng làm thế một chút, vì một từ trường phải được dựng lên rồi hạ xuống. Phần này lớn dần theo tần số. Ở 10 000 Hz, nó trông như $9\times10^{-8}$ henry, bằng chừng mười xentimét dây. Vậy các điểm này nói về dây nhiều hơn là về hoá học.

*Sau đó*, đường cong cắt trục, ở gần 1550 Hz. Tại đó, phần của dây và phần của các lớp vừa khử nhau, và cái còn lại gần bằng điện trở của chất lỏng, của các lá kim loại và của các chỗ tiếp xúc.

*Ở giữa* có một cái cung. Đó là một bước qua, hoặc vài bước qua, song song với lớp của chúng.

*Ở bên phải*, một vạch đi lên. Có thứ gì đó phải tự đi: ion lithium trong chất lỏng, và lithium trong các hạt của điện cực.

::: example ex:imp-cell (Ba con số từ một cái vỏ thép)
Bảng có các điểm sau: 13,94 miliôm ở 1587 Hz với $-Z'' = -0{,}04$; 14,14 ở 1190 Hz với 0,37; đỉnh ở 211,6 Hz với 1,39; chỗ thấp nhất giữa cái cung và vạch ở 2,8 Hz, với $Z' = 18{,}15$ miliôm. Hãy đọc chỗ cắt, bề rộng và điện dung.

*Lời giải.* Chỗ cắt nằm giữa hai điểm đầu, sát điểm thứ nhất: 13,96 miliôm, gần 1550 Hz. Cái cung chạy từ đó đến 18,15, nên nó rộng 4,2 miliôm. Theo @eq:imp-top
$$ C = \frac{1}{2\pi \times \qty{211.6}{} \times \qty{4.2}{}\times10^{-3}} = \qty{0.18}{F}. $$

*Đó có phải là một lớp không?* Với 20 µF/cm², nó cần 9000 cm² ranh giới, hay 0,9 m². Trong một cái vỏ chứa những lá kim loại dài cuộn lại và phủ hạt, điều đó không vô lí. Nó cũng không phải là bằng chứng.
:::

::: example ex:imp-tail (Cái đuôi dốc bao nhiêu?)
Ở 0,158 Hz, điểm nằm ở 18,97 và 1,06 miliôm, và ở 0,05 Hz, nằm ở 19,83 và 1,96. Vạch có nghiêng 45° không?

*Lời giải.* Theo chiều ngang: $19{,}83 - 18{,}97 = 0{,}86$ miliôm. Theo chiều đứng: $1{,}96 - 1{,}06 = 0{,}90$ miliôm. Hai con số gần bằng nhau, và góc là 46°.

*Các pin khác.* Với cả 54 pin, góc nằm giữa 45° và 51°. Điều này hợp với một việc tự đi.
:::

## Quá dẹt cho một vòng tròn {#sec:imp-too-flat}

Bây giờ hãy nhìn chiều cao. Một cái cung rộng 4,2 phải cao 2,1. Cái đo được cao 1,39, bằng hai phần ba. Vậy nó *không* phải là một nửa vòng tròn. Điều đó cho ta biết gì?

Một nửa vòng tròn có một điện trở và một lớp, nên nó có *một* thời gian, $R_\mathrm{ct}C_\mathrm{d}$. Một điện cực thật là một đám đông hạt. Hạt này lớn, hạt kia nhỏ, hạt này nằm gần phía trước, hạt kia nằm sâu trong các lỗ ướt, và trong vỏ có đến hai điện cực. Mỗi hạt có thời gian riêng của mình. Cộng nhiều nửa vòng tròn có thời gian khác nhau lại, bạn được một cái cung rộng và dẹt.

::: figure fig:imp-flat-circle {fig=p7-11-flat-circle width=1}
Cái cung đo được, và ba cách thử mô tả nó. Một nửa vòng tròn thì trượt khỏi các điểm. Ba nửa vòng tròn thì gặp chúng. Một đám đông thời gian liền mạch cũng gặp chúng. Cả ba cách đều cộng thêm dây và việc tự đi. Các đường khớp của chúng tôi với số liệu từ [@moertelmaier2025].
:::

Chúng tôi cho máy tính tìm các con số tốt nhất. Với một nửa vòng tròn, trung bình các điểm nằm cách đường cong 0,21 miliôm. Với ba nửa vòng tròn thì là 0,027 miliôm, và với một đám đông thời gian liền mạch thì là 0,028.

Hãy dừng ở đây, vì đây là dòng quan trọng nhất của chương. Ba nửa vòng tròn có thể là ba bước, và người ta có thể đặt cho chúng ba cái tên: một lớp vỏ, điện cực này, điện cực kia. Trong một đám đông thời gian liền mạch thì chẳng có ba thứ nào cả. *Vậy mà cả hai khớp tốt như nhau.* Phổ không thể cho bạn biết cái nào đúng.

Chúng còn không thống nhất với nhau về các con số. Chất lỏng và các lá kim loại có 13,6 miliôm theo ba nửa vòng tròn và 13,4 miliôm theo đám đông. Nếu đọc chỗ cắt bằng mắt, bạn được 14,0. Tệp số liệu có nhiều chữ số hơn mức ta dùng được.

::: figure fig:imp-two-circuits-one-curve {fig=p7-11-two-circuits-one-curve width=1}
Hai mạch có các bộ phận khác nhau và các con số khác nhau. Phổ của chúng như nhau ở *mọi* tần số, nên không phép đo nào ở hai đầu phân biệt được chúng. Hình tính ra.
:::

Ở hình vừa rồi còn tệ hơn. Ở đó, hai đường cong không chỉ gần nhau. Chúng là một, và đại số chứng tỏ điều ấy (@exr:imp-two-equal-circuits). Với mạch điện trở và tụ điện nào cũng có những mạch khác mà không ai phân biệt được với nó khi chỉ đo ở hai đầu.

## Cái gì giúp được {#sec:imp-what-helps}

Vậy phương pháp này vô dụng sao? Không. Nhưng một cái tên cần một lí do thứ hai, một lí do không đến từ chính đường cong ấy.

- *Thay đổi một điều.* Trong một pin ấm hơn, bước qua trở nên nhanh hơn, còn lá kim loại hầu như không đổi. Với diện tích gấp đôi, kích thước thay đổi, còn tần số thì không. Trong một chất lỏng được khuấy, chỉ có vạch dời đi.
- *Bên cạnh có một con số đã biết.* Một lớp có 5 đến 50 µF/cm². Nếu phép khớp của bạn nói 5000 thì đó không phải là một lớp phẳng nhẵn.
- *Một chỗ tiếp xúc thứ ba.* Người làm pin thử nghiệm đặt vào một điện cực so sánh, và khi ấy họ thấy riêng một trong hai điện cực (@sec:sit-rulers).
- *Một sóng cao bằng một nửa.* Nếu đường cong đổi theo thì sóng thứ nhất đã quá lớn.
- *Đo lại các điểm chậm.* Nếu chúng không rơi vào các điểm cũ thì pin đã thay đổi trong lúc đo.

Mọi việc này đều là việc của phòng thí nghiệm. Không ai hâm nóng hay mở một pin mua ở cửa hàng.

::: figure fig:imp-what-a-fit-proves {fig=p7-11-what-a-fit-proves width=1}
Từ các điểm đến một điều khẳng định về bên trong pin. Một đường khớp tốt đưa bạn qua hai bậc đầu. Bậc thứ ba cần một thứ đến từ bên ngoài đường cong.
:::

Trong đám đông 54 pin cũng có tin tốt. Ở tất cả, chỗ cắt nằm trong khoảng 13,3 đến 14,3 miliôm, và các cung cao 1,22 đến 1,68 miliôm. Ta không biết các cung có nghĩa gì, nhưng ta nói được rằng cung cao nhất cao hơn cung thấp nhất 38 phần trăm. Dùng làm *dấu vân tay* thì phổ rất tuyệt. Người phân loại pin có thể dùng nó trước khi có ai thống nhất được về các tên.

## Một tụ điện có trái tim chậm {#sec:imp-the-capacitor}

Phổ thứ hai đến từ tụ điện lớn của @sec:lay-good-for. Trên nhãn của nó ghi 3400 F, và trong nó không có gì phản ứng. Theo bảng của ta, nó phải là một vạch đứng thẳng. Có đúng thế không?

::: figure fig:imp-capacitor-spectrum {fig=p7-11-capacitor-spectrum width=1}
Trái: phổ của tụ điện, từ 37 Hz xuống đến 0,1 Hz. Nó bắt đầu như một con dốc và chỉ dựng đứng ở cuối. Phải: điện dung mà mỗi điểm nói lên. Ở những điểm đầu, dây cũng góp một phần. Tính từ số liệu trong [@danzer2024].
:::

::: example ex:imp-capacitor (Những fara đến muộn)
Ở 19,3 Hz, tụ điện có $-Z'' = 0{,}0114$ miliôm, và ở 0,10 Hz, nó có 0,588 miliôm. Từ mỗi điểm, bạn đọc ra điện dung nào?

*Lời giải.* Từ @eq:imp-three-parts, $C = 1/(\omega\,|Z''|)$. Ở 19,3 Hz, đó là $1/(121{,}3 \times 1{,}14\times10^{-5}) = 723$ F. Ở 0,10 Hz, đó là $1/(0{,}628 \times 5{,}88\times10^{-4}) = 2700$ F.

*So sánh.* Nhãn nói 3400 F. Sóng chậm nhất tìm thấy bốn phần năm số ấy, và sóng nhanh hơn tìm thấy một phần năm.
:::

Những fara còn lại ở đâu? Chúng nằm sâu trong các lỗ. Chất lỏng trong một cái lỗ là một sợi dây dài và mảnh. Sóng đi vào thì phải nạp đầy lớp ở miệng lỗ trước, và nó yếu dần dọc đường. Khi điện áp đổi chiều, đầu sâu vẫn chưa nghe thấy gì.

::: figure fig:imp-pores-answer-late {fig=p7-11-pores-answer-late width=1}
Một cái lỗ trong carbon và ba sóng. Sóng nhanh chỉ nạp đầy miệng lỗ. Sóng chậm đến được cuối lỗ. Độ sâu đi theo căn bậc hai của thời gian một dao động. Vẽ từ công thức cho một cái lỗ dài, với kích thước do chúng tôi đặt ra.
:::

Một cái lỗ là một hàng điện trở nhỏ, và bên cạnh mỗi điện trở có một lớp nhỏ. Quy tắc cho điện áp của nó có cùng dạng với định luật Fick thứ hai. Vậy một cái lỗ dài cũng trả lời muộn một phần tám vòng, và cũng làm ra một vạch 45°. Ở đó, một điện áp kéo các ion. Không có chênh lệch nồng độ nào đẩy chúng, và không có gì phản ứng. Vậy hãy cẩn thận với cái vạch trong phổ của pin. "Nó nghiêng 45°, nên đó là khuếch tán" là một lời đoán có nhiều khả năng đúng chứ không phải là một số đọc.

::: check chk:two-spectra
1. Đường cong của pin bắt đầu dưới trục. Điều đó nói gì về dòng điện, và phần nào của bộ đo có lẽ gây ra nó?
2. Một cái cung rộng 6,0 miliôm và cao 2,1 miliôm. Nó có phải là một nửa vòng tròn không? Hãy nêu hai lí do có thể làm cho nó như vậy.
3. Một người bạn khớp ba nửa vòng tròn vào một phổ rồi viết: "Pin có ba lớp." Bạn hỏi gì?
4. Vì sao tụ điện cho thấy ít fara hơn ở 19 Hz so với ở 0,1 Hz?
:::

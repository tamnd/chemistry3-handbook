---
title: Năm cái hộp
source: content/A3-instrumental-analysis/01-inside-the-box/01-five-boxes.md
source_hash: f02c464a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái máy đo màu đắt bằng một chiếc xe đạp, còn một cái nhiệt kế nhà bếp chỉ bằng một bữa trưa. Cái cân trên quầy của một cửa hàng thì chưa bao giờ thấy phòng thí nghiệm. Ba thứ này có thể có gì chung? Hãy mở nắp từng thứ, trên giấy thôi, và cả ba đều hiện ra cùng một hàng bộ phận.

## Cắt làm năm {#sec:ins-cut}

Hãy bắt đầu với máy đo màu. Có một cái *đèn*. Ánh sáng đi qua một cái *cốc* đựng nước màu. Rồi nó gặp một *tấm lọc* màu, chỉ cho một loại ánh sáng đi qua và chặn phần còn lại. Sau tấm lọc là một miếng nhỏ sẫm màu, một *điốt*, cho dòng điện khi có ánh sáng rơi vào. Cuối cùng, một con chip và một *màn hình* biến dòng điện này thành một con số.

Cái máy đo nào trong tập sách này cũng có năm phần ấy. Ta đặt cho chúng những cái tên hợp với mọi cái máy, và cho mỗi phần một màu, trang nào cũng như nhau (@fig:ins-five-boxes).

::: figure fig:ins-five-boxes {fig=a3-01-five-boxes width=1}

Năm cái hộp của một máy đo, bên dưới là máy đo màu. Mũi tên là đường đi của tín hiệu.

:::

- *Nguồn* phát ra một thứ gì đó: ánh sáng, ngọn lửa, một dòng điện nhỏ, một dòng khí.
- *Mẫu* làm thứ ấy thay đổi. Ở đây, và chỉ ở đây, chất cần đo có cơ hội lên tiếng.
- *Bộ chọn* quyết định cái gì được đi tiếp: một màu, một khối lượng, một khoảnh khắc.
- *Đầu dò* biến thứ đi tới thành điện.
- *Con số* được làm ra ở cuối, nhờ một bộ số hoá và một chương trình.

Thứ chạy từ hộp này sang hộp kia cũng cần một cái tên, vì dọc đường nó thay đổi bản chất.

::: definition def:ins-signal (Tín hiệu) {lean="none: một định nghĩa"}

**Tín hiệu** là bất cứ thứ gì mang câu trả lời từ hộp này sang hộp kế tiếp của máy đo: ánh sáng, dòng điện, điện áp, một số nguyên. Điều màn hình hiện ra ở cuối là *số đọc*, kí hiệu là $y$.

:::

::: definition def:ins-detector (Đầu dò và bộ chuyển đổi tín hiệu) {lean="none: một định nghĩa"}

**Đầu dò** là phần của máy đo trả lời cho những gì bộ chọn để lọt qua, và câu trả lời của nó là một tín hiệu điện. Một bộ phận biến loại tín hiệu này thành loại tín hiệu khác là **bộ chuyển đổi tín hiệu**. Vậy đầu dò là một bộ chuyển đổi tín hiệu đứng ở một chỗ đặc biệt.

:::

Cái loa cũng là một bộ chuyển đổi tín hiệu, từ điện áp thành âm thanh, nhưng không ai gọi nó là đầu dò. Cái điốt trong máy đo màu thì là cả hai.

Giờ bạn có thể nói cẩn thận hơn điều mà phần mở đầu đã nói một cách lỏng lẻo. *Chất cần đo* chỉ tác động trong một cái hộp. Bốn hộp kia không bao giờ gặp nó. Chúng chuyển tiếp những gì chúng nhận được, và mỗi hộp làm việc ấy theo cách riêng.

## Nhiệt kế và cân {#sec:ins-kitchen}

Hãy lấy cái nhiệt kế nhà bếp có que kim loại nhọn. Ở đầu que có một hạt nhỏ, điện trở của nó giảm khi nó ấm lên [@wikipediathermistor2026]. Một cục pin đưa một dòng điện nhỏ qua hạt, và một con chip đọc điện áp.

*Năm cái hộp ở đâu?* Cục pin là nguồn, cái hạt là đầu dò, và màn hình ở cuối. Mẫu là món súp. Nhưng ai chọn? Không có gì trong cái que phân biệt được sức nóng của món súp với sức nóng của bàn tay bạn. Nếu bạn cầm đầu que trong mấy ngón tay thì nó chỉ nhiệt độ ngón tay bạn. **Thiếu bộ chọn**, nên việc này đến tay bạn: bạn quyết định đầu que chạm vào đâu, và bạn chờ bao lâu.

Cái cân còn lạ hơn nữa. Dưới đĩa cân, một miếng kim loại cong đi một chút, và một sợi dẫn mỏng dán trên nó đổi điện trở khi nó cong [@wikipedialoadcell2026]. Các cân của phòng thí nghiệm thì giữ đĩa cân bằng một dòng điện, rồi đọc xem cần dòng điện bao nhiêu [@wikipediaanalyticalbalance2026]. Cả hai loại đều trả lời cho một lực. Nguồn của lực này là Trái Đất đang kéo quả táo. Người làm cân không phải làm ra nguồn, và bạn không tắt được nguồn này. Và lần này cũng không ai chọn. Đĩa cân cân quả táo, cái bát dưới quả táo, bụi, và cả ngón tay đang tì lên mép.

::: figure fig:ins-kitchen {fig=a3-01-five-boxes-of-a-kitchen width=1}

Năm cái hộp của nhiệt kế nhà bếp và của cân. Ở cả hai, hộp của bộ chọn để trống, và một người phải làm việc của nó.

:::

Đây là ích lợi đầu tiên của năm cái hộp. Khi thiếu một hộp, việc của nó vẫn còn đó, và phải có ai làm. Với cái cân, bạn đặt cái bát không lên đĩa rồi bấm nút "zero". Đó là một bộ chọn làm bằng thói quen.

Sức kéo của Trái Đất mỗi nơi khác nhau một chút. Vì thế một cái cân tốt được chuyển sang thành phố khác thì phải chỉnh lại bằng một khối lượng đã biết [@wikipediaanalyticalbalance2026]. Dọc đường không có gì trong cân bị hỏng. *Nguồn* của nó đã thay đổi.

## Dưới nắp một máy quang phổ {#sec:ins-lid}

@fig:ins-open vẽ cái máy có mặt ở gần như mọi phòng thí nghiệm hoá học, với nắp đã mở. Hãy lấy bút chì đi theo dải ánh sáng. Chỉ làm trên giấy thôi: không ai mở nắp một cái máy thật. Dưới nắp có điện áp của ổ cắm, một cái đèn nóng và, ở nhiều máy, tia tử ngoại làm hại mắt.

::: figure fig:ins-open {fig=a3-01-open-spectrophotometer width=1}

Một máy quang phổ không có nắp, nhìn từ trên xuống. Ánh sáng trắng từ đèn đi qua khe thứ nhất. Một cách tử xoè các màu của nó ra, và khe thứ hai cắt lấy một màu. Màu này đi qua cốc rồi rơi vào đầu dò. Góc giữa các màu được vẽ quá rộng. Đây là hình vẽ, không phải bản thiết kế để lắp theo.

:::

Ở đây bộ chọn có ba phần: một khe, một cách tử và thêm một khe nữa. Cách tử là một cái gương có rất nhiều vạch mảnh, và nó đưa mỗi bước sóng đi theo một hướng riêng (@sec:lin-a-row-of-slits). Khi cách tử quay, một màu khác rơi vào khe thứ hai. Ở Chương 4 của tập này, bạn dựng một cái nhỏ từ một chiếc hộp.

Bạn có thấy thứ tự ở đây không giống trong @fig:ins-five-boxes không? Ánh sáng gặp bộ chọn *trước* mẫu. Như thế có được không? Với một chất lỏng trong và có màu thì được. Cái cốc lấy đi cùng một phần của ánh sáng xanh lam, dù các màu khác bị bỏ đi trước cốc hay sau cốc.

::: figure fig:ins-turn {fig=a3-01-turn-the-box interactive=turn-the-box width=1}

Các bộ phận của một máy quang phổ nhỏ trong không gian. Trên trang web, bạn xoay chúng. Hãy xoay đến khi đầu dò che khuất cái cốc: lúc ấy bạn nhìn dọc theo tia sáng xanh lục, ngược chiều nó đi.

:::

## Từng màu một, hay tất cả cùng lúc {#sec:ins-order}

Dù vậy, thứ tự vẫn quyết định một điều, và đó là thời gian (@fig:ins-order).

*Bộ chọn đứng trước.* Máy nhìn một màu, quay cách tử một chút, rồi nhìn màu tiếp theo. Với 200 màu, mỗi màu nửa giây, nó cần 100 giây.

*Bộ chọn đứng sau cùng.* Ánh sáng trắng mang mọi màu của nó đi qua cốc. Sau cốc là một cách tử không bao giờ nhúc nhích, ném cả dải cầu vồng lên một hàng gồm nhiều đầu dò nhỏ. Mỗi đầu dò đọc màu của mình, tất cả vào cùng một lúc. Cái máy đầu tiên thuộc loại này mà người ta mua được ra đời năm 1979 [@wikipediaspectrophotometry2026].

::: figure fig:ins-order {fig=a3-01-selector-before-or-after width=1}

Hai thứ tự của các hộp. Trên: mỗi lần chỉ một màu đi qua cốc. Dưới: mọi màu cùng đi qua một lúc rồi mới tách nhau ở phía sau.

:::

Vậy cách thứ hai tốt hơn? Nó nhanh hơn. Nếu màu của mẫu thay đổi trong vòng mười giây thì bạn cần nó. Nhưng khi ấy toàn bộ ánh sáng của đèn rơi vào mẫu suốt thời gian đo, mà có những chất màu phai dưới ánh sáng mạnh. Và nếu chính mẫu phát sáng thì ánh sáng của nó rơi vào hàng đầu dò cùng với ánh sáng của đèn. *Thứ tự nào cũng có cái giá của nó.* Bạn chọn thứ tự theo câu hỏi của mình, và Chương 14 của tập này chỉ làm mỗi việc ấy.

::: example ex:ins-which-box (Hộp nào bị ốm?)

Buổi sáng, một máy quang phổ đọc 0,412 cho một cái cốc. Sau bữa trưa, vẫn cái cốc ấy, nó đọc 0,431. Buổi tối nó đọc 0,450. Hãy kể ba hộp có thể gây ra điều này, và với mỗi hộp, một phép thử có thể minh oan cho nó.

*Lời giải.* *Nguồn*: đèn đã yếu đi. Phép thử: đọc một cốc nước. Nếu số đọc của nước cũng tăng đúng chừng ấy thì ánh sáng đã thay đổi, không phải mẫu. *Mẫu*: nước đã bay vào không khí, hoặc chất màu đang phản ứng. Phép thử: đọc một cốc mới rót từ chính cái chai ấy. Nếu nó cho 0,412 thì máy vẫn khoẻ. *Đầu dò*: nó đã ấm lên, và câu trả lời của nó đã trôi. Phép thử: chặn đường của ánh sáng và đọc mức tối. Số ấy phải vẫn như buổi sáng.

*Kiểm tra.* Không phép thử nào là "đọc lại cái cốc ấy một lần nữa". Làm thế chỉ cho bạn biết rằng con số đã khác, mà điều này thì bạn biết rồi. Một phép thử tốt thay đổi *một* hộp và để nguyên bốn hộp kia.

:::

::: check chk:five-boxes

1. @fig:ins-check-boxes có năm lời than phiền về cùng một cái máy đo màu. Hãy gán mỗi lời cho một hộp.
2. Một cái micrô đặt sát một cái loa. Cái nào là đầu dò? Những cái nào là bộ chuyển đổi tín hiệu?
3. Một máy ảnh trên đường phố đọc biển số xe vào ban đêm. Hãy gọi tên năm cái hộp của nó.
4. Một cái cân chỉ \qty{0.003}{g} khi không có gì trên đĩa và mọi cửa sổ đều mở. Thiếu hộp nào, và hôm nay ai làm việc của hộp ấy?

:::

::: figure fig:ins-check-boxes {fig=a3-01-check-which-box width=1}

Năm lời than phiền về cùng một cái máy đo màu. Dùng cho phần tự kiểm tra.

:::

---
title: Mỗi lần một chất tham gia
source: content/O3-physical-organic-chemistry/05-rate-laws-and-hidden-steps/01-one-partner-at-a-time.md
source_hash: ba9a2bef
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người khiêng một chiếc ghế dài lên cầu thang, và họ đi chậm. Ai là người chậm? Khi cả hai cùng đổi tốc độ thì bạn không biết được. Vậy bạn nhờ một người giữ nguyên tốc độ. Đó là mẹo cũ nhất trong nghiên cứu tốc độ, và trong chương này thí nghiệm nào cũng bắt đầu bằng mẹo ấy.

## Làm cho một chất tham gia trở nên nhàm chán {#sec:hid-excess}

Cho tốc độ là $r = k_2[\ce{A}][\ce{B}]$. Trong một lần chạy, cả hai chất đều vơi đi, và vơi cùng một lúc. Bây giờ hãy lấy B nhiều gấp hai mươi lần A. Khi A đã hết sạch, B mới mất một phần hai mươi. Nó gần như vẫn nguyên. Nhìn từ phía A thì chẳng có gì thay đổi ngoài chính A.

::: figure fig:hid-in-large-excess {fig=o3-05-in-large-excess width=1}
Lúc đầu, lúc giữa và lúc cuối của một lần chạy có B dư rất nhiều. Số A giảm từ bốn xuống không còn hạt nào. Số B đi từ tám mươi xuống bảy mươi sáu.
:::

Hãy đếm hai loại hạt trong @fig:hid-in-large-excess. Các hạt sẫm vơi dần, còn các hạt rỗng thì trông như nhau trong cả ba hộp. Vậy $k_2[\ce{B}]$ gần như là hằng số, và tốc độ là
$$ r = k_\mathrm{obs}[\ce{A}], \qquad k_\mathrm{obs} = k_2[\ce{B}]. $$ {#eq:hid-kobs}

Bây giờ một lần chạy cho ta một đường cong bậc một gọn gàng và đúng một con số, $k_\mathrm{obs}$. Kí hiệu này có nghĩa là "hằng số quan sát được" (tiếng Anh: *observed*). Tập P4 có phương pháp này cùng bảng giá của nó (@def:fad-isolation, @sec:fad-how-large). Điều mới ở đây là việc ta làm với *nhiều* lần chạy như thế. Mỗi lần có một lượng B khác, và mỗi lần cho một điểm. Các điểm làm thành một đồ thị, và hình dáng của đồ thị ấy chính là thứ chương này đọc.

::: example ex:hid-excess (Nhàm chán đến đâu thì đủ?)
B có mặt nhiều gấp hai mươi lần A. Trong một lần chạy, $k_\mathrm{obs}$ thay đổi bao nhiêu, nếu một A lấy một B?

*Lời giải.* Gọi lượng A lúc đầu là một phần. Khi ấy B có 20 phần lúc đầu và 19 phần lúc cuối. Hằng số của những phân tử cuối cùng bằng $19/20 = 0{,}95$ hằng số của những phân tử đầu tiên. Vậy nó đổi nhiều nhất 5 %.

Khi làm thật, bạn mất ít hơn. Bạn theo dõi một lần chạy trong khoảng ba chu kì bán huỷ, và đến lúc ấy 88 % của A đã phản ứng. B đi từ 20 xuống 19,1 phần, tức là 4,4 %. Một đường cong vẽ qua mọi điểm tìm ra một hằng số nằm giữa hai đầu.

*Kiểm tra.* Với B nhiều gấp mười lần thì độ đổi là 10 %, với một trăm lần thì là 1 %. Lượng dư và sai số là nghịch đảo của nhau. @fig:hid-five-percent có cả đường thẳng ấy.
:::

::: figure fig:hid-five-percent {fig=o3-05-five-percent-of-the-partner width=1}
Chất tham gia có dư mất bao nhiêu khi hết một lần chạy, vẽ theo lượng dư. Cả hai trục đi theo luỹ thừa của mười, và đường này có được nhờ tính toán.
:::

Sao không lấy luôn gấp một nghìn lần? Có ba điều cản lại. Có thể B không tan nhiều đến thế. Phản ứng có thể trở nên quá nhanh so với đồng hồ của bạn. Và một lượng lớn như thế của một chất thứ hai làm đổi chính chất lỏng: muối và alcohol làm dời tốc độ mà chẳng cần tham gia vào phản ứng. Chương 11 có nhiều chuyện để nói về điều này.

## Đồ thị của nhiều lần chạy {#sec:hid-many-runs}

Đây là sáu lần chạy của một mô hình. Lần nào A cũng là 0,0010 mol/L, còn B đi từ 0,020 đến 0,120 mol/L.

::: figure fig:hid-many-runs {fig=o3-05-many-runs-one-line width=1}
Mô hình. Bên trái là ba trong sáu lần chạy trên thang logarit: mỗi lần là một đường thẳng với độ dốc riêng. Bên phải, mỗi lần chạy là một điểm, và các điểm nằm trên một đường thẳng đi qua gốc toạ độ.
:::

Hãy đọc @fig:hid-many-runs từ trái sang phải. Độ dốc của một lần chạy là $k_\mathrm{obs}$. Ở bên phải, độ dốc của đường thẳng qua các điểm là $k_2$, và ở đây nó bằng 0,040 L/(mol s). Bậc theo A đến từ *hình dáng* của một lần chạy. Bậc theo B đến từ việc *so sánh* các lần chạy. Nếu chỉ khớp một lần chạy, bạn chưa biết gì về B cả.

Điều gì sẽ cho thấy @eq:hid-kobs là sai? Một đường thẳng không đi qua gốc toạ độ, hoặc một đường không thẳng. Cả hai đều xảy ra, và cả hai đều kể nhiều hơn trường hợp đơn giản.

## Tung độ gốc nói gì {#sec:hid-intercept}

::: figure fig:hid-intercept {fig=o3-05-what-an-intercept-says width=1}
Mô hình. Các điểm nằm trên một đường thẳng, nhưng đường ấy cắt trục đứng ở $\qty{1.5e-3}{s^{-1}}$. Không có chút B nào, phản ứng vẫn chạy.
:::

Trong @fig:hid-intercept, đường này thẳng, nhưng nó không xuất phát từ gốc toạ độ. Hãy đi đến điểm có $[\ce{B}] = 0$. Trong bình không có B, vậy mà A vẫn vơi đi. Thế thì phải có một đường thứ hai không cần đến B:
$$ k_\mathrm{obs} = k_0 + k_2[\ce{B}]. $$ {#eq:hid-two-ways}

Kẻ tình nghi thường gặp là dung môi. Nó lúc nào cũng có mặt, và nhiều đến mức không ai để ý là nó đang bớt đi. Kẻ tình nghi thứ hai là một giai đoạn do một mình A làm. Đường thẳng này không phân biệt được hai kẻ ấy, vì cả hai đều là bậc một theo A và không có B. Bạn đã gặp hai đường chạy song song trong @sec:sub-streams: một bromide vừa phản ứng với chất tham gia của nó, vừa phản ứng với dung môi trong cùng một lúc.

Trước khi tin một tung độ gốc, hãy hỏi sai số của nó. Tung độ gốc trong hình là $(1{,}5 \pm 0{,}1)\times 10^{-3}$ mỗi giây, tức là gấp mười lăm lần sai số. Một tung độ gốc $0{,}1 \pm 0{,}1$ thì chẳng nhắn gì cả. Còn một cái bẫy nữa: chỗ cong bắt đầu ở rất xa về bên trái. Nếu lượng B nhỏ nhất của bạn đã nằm trong chỗ cong thì đường thẳng vẽ qua các điểm sẽ trượt khỏi gốc toạ độ, và bạn bịa ra một đường thứ hai không hề có. Cách chữa là một lần chạy không có chút B nào. Nó tốn một giờ, và nó là một điểm mà không phép khớp nào phải đoán.

::: check chk:one-partner-at-a-time
1. Bạn lấy 0,0020 mol/L A và 0,030 mol/L B. Cho đến khi hết A, $k_\mathrm{obs}$ có thể đổi bao nhiêu?
2. @fig:hid-check-which có hai lần chạy của cùng một phản ứng. Lần nào có B dư nhiều? Bạn nhìn ra điều ấy bằng cách nào?
3. Đường thẳng của $k_\mathrm{obs}$ theo $[\ce{B}]$ có độ dốc 0,25 L/(mol s) và tung độ gốc 0,0050 mỗi giây. Ở $[\ce{B}]$ nào thì hai đường gánh phần bằng nhau?
4. Từ một lần chạy có B dư nhiều, bạn biết được gì về bậc theo B?
:::

::: figure fig:hid-check-which {fig=o3-05-check-which-in-excess width=1}
Dành cho câu tự kiểm tra 2. Hai lần chạy của một phản ứng, trên thang logarit. Mô hình.
:::

Cho đến giờ, đường nào cũng thẳng. Ở mục sau nó cong đi, và không thể đổ lỗi cho cây thước được.

---
title: Phương pháp này cần gì
source: content/P6-statistical-thermodynamics/07-equilibrium-from-spectra/06-what-the-method-needs.md
source_hash: c2320e98
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba phản ứng, và ba câu trả lời tốt. Nghĩ rằng phương pháp lúc nào cũng chạy tốt như thế thì sai. Chúng tôi đã chọn phân tử nhỏ, khí loãng và liên kết chắc. Dưới đây là những gì hỏng ở các trường hợp khác, và cách nhận ra trước khi bạn tin một con số.

## Cái sàn đứng trên số mũ {#sec:keq-exponent}

Một cái tổng sai 5 % làm $K$ sai chừng 5 %. Một cái sàn sai 5 % có thể làm $K$ thành vô dụng.

::: figure fig:keq-exponent {fig=p6-07-error-in-the-exponent width=1}
Một sai số trong $\Delta E_0$ làm gì với $K$: thừa số cho 1, 2 và 5 kJ/mol theo nhiệt độ.
:::

@fig:keq-exponent vẽ thừa số $\mathrm{e}^{\delta E/(RT)}$ cho một sai số $\delta E$ của sàn. Ở 298 K, 1 kJ/mol làm $K$ thay đổi 1,5 lần, và 5 kJ/mol làm thay đổi 7,5 lần. Khi nóng thì nhẹ hơn: ở 1000 K, 5 kJ/mol cho 1,8. *Vậy câu hỏi đầu tiên với một hằng số tính ra bao giờ cũng là: biết cái sàn chính xác đến đâu?* Với HD, người ta biết nó đến chừng mười joule. Với một phân tử có mười nguyên tử thì có thể chỉ đến vài kilojoule, và khi ấy không ai nên in ra hai chữ số của một hằng số ở nhiệt độ phòng.

Hoá học lượng tử cũng tính được các sàn. Q2 nói cách làm, và bạn tin được chúng đến đâu. Điều bạn học ở đây vẫn y nguyên: các tổng biến một cái sàn thành một hằng số.

## Những phần lỏng lẻo {#sec:keq-loose-parts}

Hai nhóm $\ce{CH3}$ của ethane (etan) quay được so với nhau. Có ba chỗ trũng giống nhau và ba cái bướu ở giữa chúng, mỗi bướu cao 12,2 kJ/mol [@cccbdbrotation2022]. Đó là loại chuyển động gì? Khi lạnh, nó là dao động chậm trong một chỗ trũng. Khi rất nóng, nó là chuyển động quay tự do. Ở nhiệt độ phòng thì chẳng phải cái nào trong hai cái ấy.

::: figure fig:keq-loose {fig=p6-07-loose-parts width=1 interactive=loose-parts}
Trái: ethane, nhìn dọc theo liên kết ở giữa. Phải: cái tổng cho chuyển động quay của hai nhóm so với nhau. Đường liền: từ các mức giữa những cái bướu, do chúng tôi tính. Đường gạch: một cái lò xo, và một chuyển động quay tự do. Trong hình động, bạn xoay nhóm phía trước và chọn nhiệt độ.
:::

@fig:keq-loose vẽ cái tổng từ các mức thật, và bên cạnh nó là hai công thức đơn giản. Ở 298 K, lò xo cho 1,33, chuyển động quay tự do cho 2,68, còn các mức cho 1,38. Ở đây lò xo là đủ tốt. Ở 1000 K, nó thấp hơn 11 %. Các mạch dài có nhiều liên kết lỏng lẻo, và khi ấy các sai số 10 % nhân với nhau. Khi một chương trình coi chuyển động nào cũng là lò xo, hãy nhìn các tần số thấp nhất của nó trước.

## Những phân tử ảnh hưởng đến nhau {#sec:keq-feel}

Mọi cái tổng trong chương này là cho *một* phân tử đứng riêng. Trong một chất khí ở 1 bar, thế là tốt. Trong chất lỏng, mỗi phân tử chạm vào mười phân tử khác, và không cái thang nào còn là của riêng ai. Khi ấy bạn phải đếm trạng thái của cả đám đông. Đó là một phép đếm khó hơn, và Chương 10 với Chương 11 bắt đầu làm việc ấy. Với một phản ứng trong nước, các thang của chất khí chỉ cho nửa đầu của câu trả lời.

::: figure fig:keq-needs {fig=p6-07-what-the-method-needs width=1}
Bốn câu hỏi trước khi bạn tin một hằng số tính ra. Với mỗi câu: hỏi thế nào, và câu trả lời tồi thì phải trả giá gì.
:::

::: pitfall pit:keq-no-clock (Hằng số không có đồng hồ)
Một hằng số tính ra nói phản ứng sẽ dừng ở đâu. Nó không nói gì về đường đi đến đó. Hydrogen lỏng lạnh "lẽ ra" phải gần như toàn là para, vậy mà phải mất nhiều tuần mới đến được đó (@sec:oph-bottle). Một hỗn hợp có thể không bao giờ đến nơi. Một $K$ lớn cũng không nói gì về an toàn. Phản ứng nhanh đến đâu là câu hỏi của Chương 14.
:::

## Từ ánh sáng đến các bảng số {#sec:keq-tables}

Có thể bạn nghĩ rằng nhiệt và entropy là số đo, còn phổ dùng để giải thích chúng. Với các chất khí nhỏ, phần lớn là ngược lại.

::: figure fig:keq-to-table {fig=p6-07-from-spectrum-to-table width=1}
Một con số của một chất khí nhỏ vào bảng bằng cách nào: phổ cho cái thang, cái tổng cho entropy và các nhiệt, còn một nhiệt của phản ứng cho cái sàn.
:::

Entropy của $\ce{HI}$ trong bảng số đã được *tính* từ cái thang của nó, như ở @sec:stp-table-or-test. Vậy nếu bạn tính $K$ từ các tổng của chúng tôi, rồi "thử" nó bằng $\Delta G^\circ$ lấy từ chính bảng ấy, thì bạn đang so một con số với chính nó. @exr:keq-is-it-a-test cho thấy việc này trông đẹp đến mức nào. Một phép thử cần một cái bình: các bình của Bodenstein, hoặc bình thạch anh năm 1910.

Thế thì điều này dùng để làm gì? Chỉ cần một phổ, đo ở một nhiệt độ. Khi ấy các tổng cho $K$ ở *mọi* nhiệt độ, kể cả những nhiệt độ mà không cái bình nào còn nguyên. Không khí ở nơi nóng nhất và chất khí của một ngôi sao là hai trường hợp như thế, và cả hai đều có trong phần bài tập.

Và hãy nhìn các điểm của HD một lần nữa. Hằng số là 4 khi nóng và giảm khi lạnh, theo cách mà bạn tính được. Vậy phần $\ce{HD}$ trong một chất khí là một cái *nhiệt kế*. Nó vẫn dùng được khi chất khí đã rời nơi nóng của mình từ lâu, miễn là các cặp nguyên tử của nó đã bị giữ cứng như lúc ấy. Những cặp nguyên tử nhẹ và nặng khác cũng làm như thế, với các bậc nhỏ hơn nhiều. E10 dùng cách này để đọc độ ấm của những vùng biển xưa.

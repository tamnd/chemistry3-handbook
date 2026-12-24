---
title: Nơi nó hỏng
source: content/P4-chemical-kinetics/08-over-the-pass/06-where-it-breaks.md
source_hash: 0498bc5d
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy trở lại chỗ ngồi của bạn trên đèo. Bạn đếm những người bước khỏi đoạn đường phẳng ở phía bên phải, và ghi họ là "đã qua". Bây giờ là buổi tối, và bạn so sổ ghi chép với một người ở thung lũng bên phải. Các con số không khớp. Chuyện gì có thể đã xảy ra?

Có ba chuyện. Một số người của bạn quay lại sau khúc quanh đầu tiên và trở về. Một số người đến được bên dưới mà chưa từng đi ngang chỗ bạn ngồi. Và về chiều tối, thung lũng bên trái cho ít người lên hơn bạn nghĩ. Mỗi chuyện này đều xảy ra với các phân tử.

## Những phân tử quay lại {#sec:pas-come-back}

Trong một chất lỏng, một phân tử ở trên đèo không được tự do. Dung môi đẩy nó từ mọi phía. Nó đi qua, bị đẩy một cái, quay lại, bị đẩy thêm một cái, lại đi qua. Phép đếm của bạn nói "ba lần đi qua", mà chỉ có một phân tử đến nơi.

Đó là việc của $\kappa$ trong @eq:pas-eyring. Nó là phần những lần đi qua có tác dụng, và nó không bao giờ lớn hơn một với những người đi bộ tuân theo Newton. Nó có thể nhỏ đến đâu? Chúng tôi cho 60 000 người đi bộ xuất phát từ đỉnh một ngọn đồi trơn tru, với ma sát và những cú đẩy ngẫu nhiên của một chất lỏng ấm (@fig:pas-those-that-come-back). Với ma sát nhỏ, $\kappa$ là 0,95. Với một ma sát hãm người đi bộ nhanh cỡ ngọn đồi đẩy người ấy đi, $\kappa$ là 0,62. Với ma sát gấp bốn lần như thế, nó là 0,23.

::: figure fig:pas-those-that-come-back {fig=p4-08-those-that-come-back width=1}
Bên trái, đường đi của vài người đi bộ tính được, xuất phát ở đỉnh và đi sang phải. Hai người trong số họ quay lại. Bên phải, phần $\kappa$ theo ma sát, tính bằng đơn vị là lực của ngọn đồi. Chấm: mỗi chấm 60 000 người đi bộ. Đường: một công thức của Kramers. Hình tính ra, với một ngọn đồi tự đặt ra.
:::

Vậy $\kappa$ làm hằng số thật *nhỏ hơn* phép đếm. Chừng nào nó còn lớn hơn một phần mười, ở nhiệt độ phòng nó dời độ cao chưa đến 6 kJ/mol. Với những người đi bộ như thế, phép đếm là một giới hạn trên. Nếu bạn chọn chỗ ngồi không tốt, không phải trên đèo mà ở bên cạnh nó, thì có nhiều người đi ngang vạch của bạn mà không đến nơi. Chỗ tốt nhất là chỗ có ít người đi ngang nhất. P14 dựng cả một phương pháp từ câu này.

## Những phân tử không hề trèo lên {#sec:pas-tunnel}

Một nguyên tử hydrogen không phải là một quả bóng. Nó nhẹ đến mức cơ học lượng tử trải nó ra trên một chiều dài. Trong phép đếm của chúng ta, một trạng thái của chuyển động dọc theo con đường cần một chiều dài $h/\sqrt{2\pi mk_\mathrm{B}T}$. Với một nguyên tử hydrogen ở 25 °C, đó là 100 pm. Đỉnh của con đèo $\ce{H3}$ không dài hơn chừng ấy bao nhiêu. Vậy có khả năng tìm thấy nguyên tử ở phía bên kia mà nó chưa từng có năng lượng của đỉnh. Đó là một *đường hầm*. Với một nguyên tử carbon, chiều dài ấy là 29 pm, và đường hầm quan trọng ít hơn nhiều.

::: figure fig:pas-through-the-hill {fig=p4-08-through-the-hill width=1}
Đường Arrhenius của $\ce{H + H2}$. Phép đếm cho một đường gần như thẳng. Đường lượng tử cong đi và nằm ngang dần ở vùng lạnh, vì đường hầm không cần hơi ấm [@lique2014]. Chấm: Schulz và Le Roy, đo năm 1965, như trong @fig:pas-computed-and-measured.
:::

Chương 5 cho thấy một đường nằm ngang ở vùng lạnh (@sec:war-flat). Ở đây bạn thấy được đường hầm làm ra bao nhiêu phần của điều đó. Trong một bảng các hằng số, nó để lại ba dấu vết.

- *Đường Arrhenius cong đi* và nằm ngang dần ở vùng lạnh. Từ các hằng số lượng tử giữa 200 và 300 K, bạn đọc được $E_\mathrm{a} = \qty{25}{kJ/mol}$. Con số này *nhỏ hơn* ngưỡng 12. Giữa 1000 và 1500 K, nó là 39.
- *Entropy trông kì lạ.* Một đường thoải gặp cái trục xa ở chỗ quá thấp. Một giai đoạn có đường hầm cho thấy một $\Delta H^\ddagger$ nhỏ và một $\Delta S^\ddagger$ nhỏ hơn 0 rất nhiều, dù con đèo không chặt.
- *Hydrogen nặng chậm hơn nhiều.* Một nguyên tử deuterium có khối lượng gấp đôi và đi xuyên qua ít hơn hẳn. @exr:pas-heavy-hydrogen để bạn tính xem nó chậm hơn bao nhiêu khi không có đường hầm nào. Phần bạn tìm thấy nhiều hơn thế là một gợi ý.

Đường hầm làm hằng số thật *lớn hơn* phép đếm. Với $\ce{H + H2}$ ở 300 K, đó là một thừa số khoảng năm.

## Những phân tử không được thay {#sec:pas-not-in-balance}

Ván cược thứ ba là cân bằng. Các trạng thái cao phải được lấp đầy lại nhanh như chúng trống đi qua đỉnh. Trong một chất lỏng, mỗi phân tử bị đẩy liên tục, và gần như lúc nào thế cũng đủ. Còn lại hai trường hợp.

*Một chất khí loãng.* Nếu một phân tử hiếm khi gặp phân tử khác thì không ai nâng nó lên lại. Những phân tử có đủ năng lượng thì ra đi, và đám đông ở gần đỉnh thưa dần (@fig:pas-not-in-balance). Khi ấy hằng số giảm theo áp suất. Đó là đề tài của Chương 9.

*Một con đèo thấp.* Nếu một giai đoạn nhanh bằng tốc độ hơi ấm có thể được đưa tới thì chẳng còn đám đông nào, và từ "độ cao" mất ý nghĩa. Trong nước, hai hạt không thể gặp nhau nhanh hơn chúng có thể bơi đến với nhau. Một hằng số $\qty{7.4e9}{L/(mol.s)}$ sẽ có "độ cao" 16,7 kJ/mol trong @eq:pas-height. Đó không phải là độ cao của con đèo nào. Đó là sự chậm chạp của nước (Chương 12).

::: figure fig:pas-not-in-balance {fig=p4-08-not-in-balance width=1}
Đám đông ở mỗi độ cao, trong thung lũng và lên đến đỉnh. Bên trái, cân bằng. Bên phải, một chất khí loãng: những phân tử ở trên đỉnh ra đi và không được thay. Hình vẽ minh hoạ.
:::

## Và chính tấm bản đồ {#sec:pas-the-map-itself}

Tất cả những điều này giả định rằng tấm bản đồ đúng. Với ba nguyên tử hydrogen, nó đúng đến vài phần mười kJ/mol. Với một phân tử lớn hơn trong một chất lỏng, rất dễ sai 5 hoặc 10 kJ/mol. Theo @ex:pas-heights-and-times, đó là một thừa số khoảng 8, hoặc hơn 50, trong thời gian. Vậy khi một tốc độ tính được bị sai, hãy xem độ cao trước, và xem $\kappa$ sau.

Một số giai đoạn hoàn toàn không có con đèo nào trên bản đồ. Khi ethane vỡ ra, năng lượng chỉ tăng, lên đến tận cao nguyên, và không có đỉnh nào. Phép đếm vẫn dùng được, nhưng bạn phải tìm nơi mà $\Delta G$ cao nhất, chứ không phải năng lượng. Nơi này dời đi khi ấm lên (@exr:pas-a-pass-that-moves).

@fig:pas-where-it-breaks gom lại các giả định, chiều của mỗi sai số, và nơi nó được sửa.

::: figure fig:pas-where-it-breaks {fig=p4-08-where-it-breaks width=1}
Bốn ván cược, chuyện gì xảy ra khi thua mỗi ván, và cách sửa được kể ở đâu.
:::

::: check chk:where-it-breaks
1. Một hằng số đo được bằng một nửa hằng số tính được. Trong ba câu chuyện của mục này, câu chuyện nào giải thích được điều đó, và câu chuyện nào thì không?
2. Một giai đoạn của một proton có $E_\mathrm{a} = \qty{20}{kJ/mol}$ và $A = \qty{1e6}{1/s}$ ở gần 25 °C. Bạn có hai cách giải thích nào cho giá trị $A$ nhỏ ấy?
3. Vì sao $\kappa$ do những người đi bộ quay lại không bao giờ lớn hơn một?
4. Có người tính một độ cao với sai số ± 6 kJ/mol rồi tranh luận xem $\kappa$ là 0,8 hay 0,9. Bạn nói gì?
:::

Lí thuyết đến giờ đã được khen và bị trách. Đến lượt bạn dùng nó, trên cái bảng lâu đời nhất mà tập này có.

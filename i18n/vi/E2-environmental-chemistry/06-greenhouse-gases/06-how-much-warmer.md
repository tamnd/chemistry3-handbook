---
title: Ấm hơn bao nhiêu?
source: content/E2-environmental-chemistry/06-greenhouse-gases/06-how-much-warmer.md
source_hash: ed644d4f
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nếu không có gì khác thay đổi {#sec:ghg-no-feedback}

Bây giờ phải đổi cú đẩy ra độ. Có người nói đến đây thì vật lí hết và cãi nhau bắt đầu. Không phải vậy. Bước đầu tiên là một phép tính ngắn.

Trái Đất nhận vào nhiều hơn gửi ra. Nó ấm lên cho đến khi phần gửi ra thêm lớn bằng cú đẩy. Ở gần 255 K, một vật ấm thêm một độ thì phát ra thêm bao nhiêu oát? Câu trả lời là độ dốc của $\sigma T^4$, tức là $4\sigma T^3$ (@eq:ghg-balance).

::: example ex:ghg-no-feedback (Một độ trơ trọi)
Trái Đất ấm thêm bao nhiêu do một W/m², và do CO₂ tăng gấp đôi, nếu không có gì khác thay đổi?

Trước hết hãy đoán: một lần gấp đôi đẩy 3,7 W/m², tức là 1,5 phần trăm của 240. Vậy là 1,5 phần trăm của 255 K, khoảng 4 độ?

Phép tính.
$$ 4\sigma T^3 = 4 \times \qty{5.67e-8}{} \times 255^3 = \qty{3.76}{}\ \mathrm{W\,m^{-2}\,K^{-1}}. $$
Vậy 1 W/m² cho $1/3{,}76 = 0{,}27$ K, và một lần gấp đôi cho $3{,}71/3{,}76 = 1{,}0$ K.

*Điều này có nghĩa là:* lời đoán đã quên luỹ thừa bậc bốn. Ấm lên một chút là gửi ra nhiều ánh sáng, và điều đó giữ cho Trái Đất ổn định. Một độ cho một lần gấp đôi là câu trả lời của riêng vật lí. Một phép tính đầy đủ, với không khí thật, cho 3,2 W/m² mỗi độ thay vì 3,76 [@sherwood2020], và như vậy là 1,2 độ.
:::

Nếu chỉ có thế thì chương này kết thúc được ở đây. Nhưng Trái Đất không phải một quả cầu sắt. Khi nó ấm lên, những thứ khác cũng thay đổi, và trong đó có những thứ cũng biết đẩy.

## Nước đi theo {#sec:ghg-water}

Hơi nước hấp thụ nhiều ánh sáng hồng ngoại hơn CO₂. Vậy sao ta không đổ cho nước?

Vì nước không khởi đầu được chuyện gì cả. Lượng hơi trong không khí có một giới hạn, và giới hạn ấy tuỳ vào nhiệt độ. Nếu bạn đưa vào không khí nhiều hơi hơn giới hạn cho phép, nó rơi xuống thành mưa. Thời gian lưu của nó là khoảng chín ngày [@vanderent2017]. Nếu bạn lấy bớt hơi ra, biển sẽ trả lại. Vậy hơi nước của không khí *đi theo* nhiệt độ. CO₂ không rơi xuống thành mưa. Nó dẫn đầu được.

Nhưng đi theo cũng đáng kể. Cứ thêm một độ, giới hạn tăng 6 đến 7 phần trăm. Đó là đồ thị áp suất hơi rất dốc của nước. Vậy khi CO₂ làm không khí ấm lên một chút, thêm nước đi vào không khí, nước hấp thụ thêm ánh sáng hồng ngoại, và không khí lại ấm hơn nữa. Rồi lại thêm một ít nước, và cứ thế, mỗi bước nhỏ hơn bước trước. Người ta gọi đó là *phản hồi* (@fig:ghg-water-follows).

::: figure fig:ghg-water-follows {fig=e2-06-water-follows width=1}
CO₂ dẫn đầu và nước đi theo. Thêm CO₂ là một cú đẩy. Không khí ấm lên, chứa được nhiều hơi nước hơn, và hơi nước lại đẩy thêm. Vòng sau nhỏ hơn vòng trước, nên chuỗi này có điểm dừng. Ở hàng dưới, nước được đưa vào trước: chỉ trong vài ngày nó rơi xuống thành mưa, và mọi thứ lại như cũ. Hình vẽ.
:::

Nếu không có CO₂ và những chất khí khác không rơi xuống theo mưa, chuỗi này sẽ chạy ngược. Không khí lạnh đi, mất nước, rồi lạnh hơn nữa. Vậy hơi nước làm phần lớn công việc, còn CO₂ là bàn tay trên núm vặn.

Còn những phản hồi khác:

- *Băng.* Tuyết và băng ít đi thì hắt trở lại ít ánh sáng hơn. Mặt đất tối hơn và nhận vào nhiều hơn. Điều này đẩy về cùng một phía.
- *Không khí trên cao.* Khi không khí ấm lên, không khí trên cao ở vùng nhiệt đới ấm lên nhiều hơn mặt đất. Không khí ấm ở trên đó gửi nhiều ánh sáng hơn ra vũ trụ. Điều này kìm lại một phần việc của hơi nước, nên người ta tính hai thứ ấy chung với nhau.
- *Mây.* Mây làm cả hai việc (@fig:ghg-clouds). Một đám mây thấp và dày thì trắng khi nhìn từ trên và có đỉnh ấm. Nó hắt ánh sáng Mặt Trời trở lại và để Trái Đất gửi ra gần như nhiều bằng trước, nên nó làm lạnh. Một đám mây cao và mỏng để ánh sáng Mặt Trời đi vào và có đỉnh lạnh, nên nó làm ấm. Điều đáng kể là loại mây nào nhiều lên và loại nào ít đi.

::: figure fig:ghg-clouds {fig=e2-06-clouds-both-ways width=1}
Hai đám mây làm hai việc ngược nhau. Trái, một đám mây thấp và dày hắt trở lại nhiều ánh sáng Mặt Trời, và đỉnh ấm của nó phát ra nhiều ánh sáng hồng ngoại. Phải, một đám mây cao và mỏng để Mặt Trời chiếu qua, và đỉnh lạnh của nó phát ra ít. Các con số là nhiệt độ của đỉnh mây, tự nghĩ ra nhưng thường gặp. Hình vẽ.
:::

## Khoảng giá trị cho một lần gấp đôi {#sec:ghg-range}

::: definition def:ghg-climate-sensitivity (Độ nhạy khí hậu) {lean="none: một định nghĩa"}
**Độ nhạy khí hậu** là mức ấm lên của nhiệt độ trung bình ở mặt đất do CO₂ tăng gấp đôi, khi Trái Đất đã trở lại thế cân bằng.
:::

Năm 2020, một nhóm 25 người, đứng đầu là Steven Sherwood, đặt mọi thứ họ tìm được cạnh nhau [@sherwood2020]. Họ dùng ba nhóm bằng chứng không dựa vào nhau: từng phản hồi hoạt động ra sao, Trái Đất đã ấm lên thế nào từ thế kỉ 19, và nó ấm đến đâu trong những thời kì lạnh và ấm của quá khứ. Đây là nhóm bằng chứng thứ nhất của họ, viết như một cuốn sổ thu chi:

| Khi ấm thêm một độ | Ánh sáng rời đi thay đổi bao nhiêu, W/m² |
| ------------------------------------ | ---: |
| Trái Đất ấm hơn thì gửi ra nhiều hơn | 3,2 |
| nhiều hơi nước hơn, và không khí ấm trên cao | −1,15 |
| ít băng và tuyết hơn | −0,30 |
| mây | −0,45 ± 0,33 |
| cộng lại | 1,30 ± 0,44 |

Trong cách tính của họ, một lần gấp đôi đẩy 4,0 ± 0,3 W/m². Vậy nhóm bằng chứng thứ nhất cho $4{,}0/1{,}30 = 3{,}1$ K. Hãy xem con số ấy hình thành thế nào. Vật lí của ánh sáng cho 3,2, và những gì đến sau lấy đi hơn một nửa. Khi ấy một sai lệch nhỏ ở mây thành một sai lệch lớn ở cuối, vì ta chia cho phần còn lại.

Với cả ba nhóm bằng chứng cùng nhau, nhóm ấy được 2,6 đến 3,9 K. Theo cách tính của họ, con số thật nằm trong khoảng này với cơ hội hai phần ba. Khi họ thay đổi những thứ đã đưa vào, kết quả vẫn nằm giữa 2,3 và 4,5 K. Dưới 2 K thì không khớp tốt với nhóm bằng chứng nào cả, và trên 4,5 K thì khá khó xảy ra [@sherwood2020] (@fig:ghg-feedback).

::: figure fig:ghg-feedback {fig=e2-06-without-and-with-feedback width=1}
CO₂ tăng gấp đôi thì cho bao nhiêu độ. Trên cùng là phép tính không có phản hồi nào. Bên dưới là bốn câu trả lời: Arrhenius 1896, Plass 1956, Manabe và Wetherald 1967, và nhóm năm 2020 với khoảng của họ. Nét đậm chứa con số thật với cơ hội hai phần ba, còn nét mảnh là điều họ nhận được khi thay đổi các giả định [@arrhenius1896; @plass1956; @manabe1967; @sherwood2020].
:::

Hãy để ý câu hỏi này đã lâu đời đến đâu. Svante Arrhenius, người bạn đã biết từ tốc độ phản ứng (@law:war-arrhenius), làm phép tính bằng tay năm 1896. Ông dùng số liệu của một người khác, người đã đo các tia nhiệt của Mặt Trăng cho một mục đích khác, và ông được 5 đến 6 độ [@arrhenius1896]. Thế là quá nhiều, nhưng câu hỏi thì đúng. Năm 1967, Syukuro Manabe và Richard Wetherald cho hơi nước đi theo nhiệt độ và được khoảng 2 [@manabe1967]. Hơn năm mươi năm sau, khoảng ấy là 2,6 đến 3,9. Vậy con số không trở nên sắc nét. Nhưng nó cũng không chạy đi đâu cả.

## Đến nay {#sec:ghg-so-far}

Các nhiệt kế đã tìm thấy gì? Hãy lấy trung bình của 1850 đến 1900 làm 0. Mười năm từ 2016 đến 2025 ấm hơn 1,26 °C, với khoảng tin cậy từ 1,13 đến 1,36, và riêng năm 2025 là 1,39 ± 0,13 °C [@forster2026] (@fig:ghg-so-far).

::: figure fig:ghg-so-far {fig=e2-06-warming-so-far width=1}
Nhiệt độ trung bình ở mặt đất của cả Trái Đất, so với trung bình của 1850 đến 1900. Chấm: từng năm, theo phép đo. Đường liền: phần được tính là do con người. Những răng cưa của các chấm là thời tiết của biển và bụi của núi lửa. Số liệu: Indicators of Global Climate Change [@forster2026].
:::

Nhiệt kế không nói *vì sao*. Điều đó được tính ra, theo ba cách, và cả ba đều so diễn biến của sự ấm lên với điều mà từng nguyên nhân sẽ gây ra. Với năm 2025, chúng cho 1,37 °C do con người, với khoảng tin cậy từ 1,1 đến 1,7. Riêng các khí nhà kính cho 1,52, còn màn mù và những thứ khác lấy đi 0,28. Mặt Trời và núi lửa cùng nhau cho 0,04 [@forster2026]. Vậy câu trả lời tốt nhất cho câu hỏi "bao nhiêu phần là do ta?" là: gần như tất cả.

Giờ hãy đặt hai bên cạnh nhau. Cưỡng bức của năm 2025 là 3,10 W/m². Nếu Trái Đất đã cân bằng với nó, ở mức 1,30 W/m² mỗi độ, thì nó phải ấm thêm $3{,}10/1{,}30 = 2{,}4$ độ. Đo được 1,4. Phần còn lại ở đâu? Biển rất lớn, và cần nhiều thời gian để ấm lên. Nó vẫn đang nhận nhiệt vào. Vậy một phần của sự ấm lên đã được mua rồi mà chưa giao đến. Bao nhiêu phần sẽ đến là tuỳ các chất khí từ nay về sau, và tuỳ màn mù: nếu màn mù tan, tác dụng làm lạnh của nó cũng đi theo.

Điều chương này *không* nói với bạn là một độ làm gì với một mùa gặt, với một hòn đảo hay với một đứa trẻ trong thành phố nóng. Trung bình trên cả Trái Đất là một bức tranh nghèo nàn về bất cứ nơi nào. Đất liền đã ấm lên 1,81 °C và biển 1,03, đều là trung bình của 2016 đến 2025 [@forster2026]. Và không phổ nào nói được con người nên làm gì. Hoá học nói được mỗi lựa chọn làm thay đổi điều gì trong phép tính. Còn lựa chọn là việc của tất cả chúng ta.

::: check chk:ghg-feedback
1. Độ nhạy sẽ là bao nhiêu nếu mây không thay đổi chút nào? Hãy lấy 4,0 W/m² cho một lần gấp đôi và bảng của @sec:ghg-range.
2. Có người nói: "Hơi nước là khí nhà kính mạnh nhất, vậy CO₂ không quan trọng." Trong câu này điều gì đúng, và điều gì còn thiếu?
3. Loại mây nào phải nhiều lên thì Trái Đất ấm lên ít hơn?
:::

---
title: Sự khác nhau ấy có thật không?
source: content/T3-green-chemistry/11-a-fair-comparison/04-is-the-difference-real.md
source_hash: ef45bab6
translator: agent:vi-2026-12
reviewed_by: ""
---

"A tính 1,0 kg, còn B tính 1,1 kg. Vậy A tốt hơn." Mỗi con số trong một câu như thế có một đám mây bao quanh. Có người đã đoán nước giặt ấm đến đâu, và một người khác lấy hệ số từ một cái bảng đã năm tuổi. Nếu các đám mây rộng thì câu ấy có thể sai, dù cả hai con số đều thành thật.

## Hai ngọn đồi {#sec:fpr-two-hills}

Chương 10 đã cho các con số đầu vào của một bảng cân đối dao động và vẽ ra một ngọn đồi các kết quả (@sec:lca-hill). Bây giờ có hai ngọn đồi. Cho điểm giữa của B bằng 1,5 lần điểm giữa của A. Cả hai có độ rộng 0,30, tính trên logarit. Nghĩa là cứ ba lần rút thì hai lần nằm trong phạm vi hệ số 1,35 quanh điểm giữa.

::: figure fig:fpr-hills {fig=t3-11-two-hills width=1}
Bốn nghìn lần rút cho mỗi bảng cân đối. Hai điểm giữa cách nhau xa, mà hai ngọn đồi vẫn có chung nhiều đất.
:::

Hãy rút một con số từ ngọn đồi A và một con số từ ngọn đồi B, rồi xem số nào lớn hơn. Hãy làm nhiều lần. Khi ấy câu hỏi "B có lớn hơn không?" trở thành một phép đếm: *trong một trăm cặp thì B lớn hơn ở bao nhiêu cặp?*

::: example ex:fpr-how-sure (B lớn hơn thường xuyên đến đâu?)
Cả hai kết quả có độ rộng 0,30 trên logarit, và chúng không có gì chung. B lớn hơn thường xuyên đến đâu, nếu điểm giữa của nó bằng 1,1; 1,5 hoặc 2 lần điểm giữa của A?

*Hiệu của hai logarit* có điểm giữa $\ln 1{,}1 = 0{,}095$. Độ rộng của nó là $\sqrt{0{,}30^2 + 0{,}30^2} = 0{,}424$, vì các độ rộng không có gì chung thì cộng theo bình phương.

*Lấy độ rộng làm đơn vị,* điểm giữa nằm ở $0{,}095/0{,}424 = 0{,}225$. Phần của một ngọn đồi chuẩn nằm phía trên số 0 khi ấy là 0,589, vậy 59 trong 100.

*Hai tỉ số còn lại.* Với 1,5 thì được $0{,}405/0{,}424 = 0{,}956$, và 83 trong 100. Với 2 thì được $0{,}693/0{,}424 = 1{,}634$, và 95 trong 100.

*Nhìn lại.* Với tỉ số 1,1, ta chẳng khá hơn tung đồng xu bao nhiêu. Từ dành cho chuyện này là "ngang nhau". Chúng tôi đã đếm 200 000 cặp số ngẫu nhiên cho mỗi tỉ số, và tìm được đúng những phần ấy.
:::

::: figure fig:fpr-wins {fig=t3-11-fpr-how-often-wins-b interactive=fpr-how-often-wins-b width=1}
Trong 100 cặp thì B lớn hơn ở bao nhiêu cặp? Các con trượt thay đổi tỉ số của hai điểm giữa, độ rộng, và phần độ rộng mà hai bảng cân đối có chung.
:::

## Những gì cả hai có chung {#sec:fpr-in-common}

Trong nhiều cuộc so sánh, cùng một đám mây phủ lên cả hai con số. Hai chiếc cốc được rửa bằng cùng một nguồn điện. Hai chiếc túi được xách về từ cùng một cửa hàng. Nếu hệ số của điện quá lớn thì nó quá lớn cho cả hai, và thứ hạng không cảm thấy gì. Đó là quy tắc về các sai số có chung nguyên nhân ở tập F3 (@eq:prp-shared, @fig:prp-shared-and-separate).

::: figure fig:fpr-common {fig=t3-11-errors-in-common width=1}
Mỗi chấm là một cặp lần rút, với điểm giữa của B bằng 1,1 lần điểm giữa của A. Phía trên vạch thẳng thì B lớn hơn. Bên trái, hai con số không có gì chung. Bên phải, bốn phần năm phương sai là chung. Vài chấm của đồ thị bên trái nằm ngoài khung.
:::

Ở bên trái, các chấm lấp đầy một đám mây tròn. Ở bên phải, chúng nằm dọc theo vạch thẳng. Không bảng cân đối nào tốt lên, và mỗi con số, đứng riêng, vẫn không chắc chắn như trước. Nhưng *hiệu* thì chắc hơn. Bây giờ B lớn hơn ở 69 trong 100 cặp, chứ không phải ở 59. (300 chấm của mỗi đồ thị cho 67 và 55 trong 100. Một mẫu nhỏ như thế thì lệch đi vài cặp.)

Chuyện này cũng đúng theo chiều ngược lại. Hãy lấy con số của A từ một báo cáo và con số của B từ một báo cáo khác. Khi ấy không có gì chung cả, không chung bảng, không chung năm, không chung đường ranh giới. Hiệu trở nên kém hơn hiệu trong bất cứ báo cáo nào của hai báo cáo ấy. Vậy hãy so sánh bên trong cùng một bảng cân đối khi có thể.

## Một trường hợp với 20 000 lần rút {#sec:fpr-dryers}

Một báo cáo thật làm việc này như thế nào? Năm 2011, một phòng thí nghiệm của một trường đại học ở Hoa Kỳ đã so sánh bảy cách làm khô một đôi tay [@montalbo2011]. Chúng tôi lấy từ đó hai chiếc máy sấy tay chạy điện loại nhanh. Với chiếc thứ nhất bạn đưa tay vào trong máy, còn với chiếc thứ hai bạn giơ tay ở dưới máy. Con số cho một đôi tay khô là 4,6 g CO₂e ở chiếc thứ nhất và 8,1 g ở chiếc thứ hai.

Các tác giả cho máy tính rút các con số đầu vào 20 000 lần: dòng điện, số đôi tay trong đời mỗi cái máy, thời gian làm khô. Điểm giữa của các lần rút là 3,2 g cho chiếc thứ nhất và 5,7 g cho chiếc thứ hai, và cả hai ngọn đồi đều rộng. (Các điểm giữa nằm dưới 4,6 và 8,1, vì nhiều lần rút có lưới điện sạch hơn hoặc thời gian ngắn hơn.) Trên hình, hai ngọn đồi đè lên nhau một phần lớn. Chiếc thứ hai thấp hơn chiếc thứ nhất thường xuyên đến đâu?

- *Nếu không có gì chung* thì sẽ là 21 trong 100 cặp. Đó là phép tính của chính chúng tôi, từ hai ngọn đồi trơn có cùng những điểm giữa ấy và những độ rộng ấy. Các ngọn đồi thật không trơn như thế. Khi chúng tôi rút lại các con số đầu vào của báo cáo, mỗi máy sấy ở một lưới điện riêng, chúng tôi được 26.
- *Trong báo cáo*, là 1,3 trong 100 cặp. Trong mỗi lần rút, cả hai máy sấy đứng trong cùng một phòng rửa tay, dùng cùng một lưới điện. Thời gian làm khô của chúng cũng được buộc vào nhau: khi máy này lâu thì máy kia cũng lâu.
- *Khi thời gian làm khô được tự do*, là 4,5 trong 100 cặp. Các tác giả đã thử cả cách này.
- *Khi người ta bỏ đi lúc thấy đủ*, là 37 trong 100 cặp. Ở đây thời gian do con người chứ không do cái máy, và hai thời gian không buộc vào nhau.

Bốn phép đếm thành thật cho một cặp máy: 21; 1,3; 4,5 và 37. Báo cáo in ba con số sau kèm điều kiện của chúng, và vài con số nữa. Giữa 1,3 và 37 không cái máy nào thay đổi, chỉ có bức tranh về những người đứng trước máy là thay đổi. Ai trích một trong các con số ấy thì nên trích cả điều kiện của nó.

## Những từ để nói {#sec:fpr-words}

Bạn viết gì dưới một cuộc so sánh? Chúng tôi đề nghị ba bậc. Đó là thói quen của chúng tôi chứ không phải luật.

| B lớn hơn ở | Hãy viết |
| -------------------- | ------------------------------------------------------------ |
| ít hơn 75 trong 100 cặp | "Với những gì chúng ta biết, A và B ngang nhau." |
| 75 đến 95 trong 100 cặp | "B có lẽ lớn hơn." Hãy nói tên con số đầu vào có thể lật ngược điều đó. |
| hơn 95 trong 100 cặp | "B lớn hơn, với đơn vị này, đường ranh giới này và những khoảng này." |

Ngay cả câu cuối cũng giữ cái đuôi của nó. Các lần rút chỉ biết những đám mây mà có người đã đưa vào. Nếu đơn vị không công bằng hoặc thiếu một phần của vòng đời thì cả 20 000 lần rút cùng sai, và ngọn đồi vẫn hẹp và đẹp như trước. Máy tính tìm ra độ rộng. Nó không tìm ra thứ mà chưa ai nghĩ tới.

Và "ngang nhau" cũng là một kết quả. Nó cho bạn biết rằng bạn có thể chọn theo một thứ khác: giá tiền, tiếng ồn, đôi tay của người phải lau dọn căn phòng.

::: figure fig:fpr-check-same {fig=t3-11-check-same-or-not width=1}
Ba cặp kết quả. Vạch mảnh đi từ giá trị thấp nhất đến giá trị cao nhất của 95 phần trăm lần rút ở giữa.
:::

::: check chk:fpr-same (Tự kiểm tra)
1. Ở cặp nào của @fig:fpr-check-same bạn sẽ viết "ngang nhau"? Ở cặp nào bạn gần như chắc chắn?
2. Các khoảng của cặp thứ ba đè lên nhau. Dù vậy các tác giả của nó vẫn chắc về thứ tự. Họ phải biết điều gì mà hình không cho thấy?
3. Có người tìm được 4,6 g cho một máy sấy trong một báo cáo và 5,0 g cho một máy sấy khác trong một báo cáo khác. Hãy nêu hai lí do để không viết "tốt hơn 8 phần trăm".
:::

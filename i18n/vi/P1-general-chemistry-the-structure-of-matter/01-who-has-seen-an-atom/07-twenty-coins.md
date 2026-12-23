---
title: Hai mươi đồng xu
source: content/P1-general-chemistry-the-structure-of-matter/01-who-has-seen-an-atom/07-twenty-coins.md
source_hash: 7ed59578
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lập bài thực hành này trên giấy và bằng một chương trình nhỏ. Chưa ai tung những đồng xu này cho cuốn sách, nên mọi số liệu in ở đây đều là số mô phỏng.

## Câu hỏi {#sec:ato-lab-walk-question}

Trong @sec:grains-that-never-rest, một hạt bị các cú va từ mọi phía đẩy đi, và đồng xu đóng vai các cú va. Phần suy dẫn nói rằng trung bình của bình phương khoảng cách bằng số bước. Bạn có tin không? Có chứng minh thì tốt, có một bảng đầy những đồng xu của chính mình thì còn tốt hơn.

Hãy viết dự đoán trước khi bắt đầu. Sau 4 đồng xu, tôi sẽ cách chỗ xuất phát chừng ______ bước, sau 16 đồng xu chừng ______ bước, vì ______.

::: lab lab:ato-random-walk (Một hạt làm bằng đồng xu) {kind=home kit=kitchen materials="coin 20 pieces"}

Bạn cần 20 đồng xu cùng loại, một cái bàn, giấy và bút chì. Bài thực hành mất chừng 30 phút. Bạn tự làm được, không cần ai giúp.

::: safety {}

- **Đồng xu có thể mắc trong họng trẻ nhỏ.** Vì vậy hãy làm bài này ở nơi không có trẻ dưới sáu tuổi trong phòng, và không ai cho đồng xu vào miệng. Nếu có người đã nuốt đồng xu, hãy gọi ngay số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ______
- **Tay:** đồng xu đã qua tay rất nhiều người. Làm xong hãy rửa tay, và không ăn ở bàn này.
- **Mắt:** ở đây không cần kính bảo hộ, vì không có gì bắn hay văng ra được.
- **Vứt bỏ:** không có gì phải bỏ vào thùng rác hay bồn rửa. Cuối buổi hãy đếm lại đồng xu. Phải còn đủ 20, vì đồng xu rơi trên sàn sẽ bị trẻ nhỏ nhặt được. Rồi cất chúng lại vào ví.

:::

1. Chụm cả 20 đồng xu trong hai lòng bàn tay, lắc thật kĩ rồi đặt chúng lên bàn.
2. Đẩy chúng thành một hàng mà *không lựa*. Lấy đồng xu gần nhất, rồi đồng kế tiếp. Nếu bạn nhặt hết các đồng ngửa trước thì chính bạn đã làm ra kết quả.
3. Bắt đầu ở vị trí 0 và đọc hàng từ trái sang phải. Mặt ngửa là một bước sang phải, tức cộng 1. Mặt sấp là một bước sang trái, tức trừ 1. @fig:ato-lab-sheet là một hàng làm mẫu.
4. Ghi vị trí của bạn sau 4, 9, 16 và 20 đồng xu.
5. Làm như vậy 20 lần.
6. Bình phương từng vị trí. Với mỗi cột trong bốn cột, tính trung bình của 20 bình phương, rồi tính cả trung bình của 20 vị trí.

::: figure fig:ato-lab-sheet {fig=p1-01-lab-sheet width=1}
Hàng mô phỏng thứ nhất, N là ngửa và S là sấp. Vạch gấp khúc bên dưới đi theo vị trí. Bốn số nằm trong vòng tròn là bốn số ghi vào bảng.
:::

Có một cách để phát hiện chỗ đếm nhầm. Sau một số chẵn đồng xu thì vị trí là số chẵn, sau chín đồng xu thì là số lẻ. Từ 16 đến 20 đồng xu, vị trí chỉ thay đổi nhiều nhất là 4.

| Lượt | Sau 4, mô phỏng | Sau 9 | Sau 16 | Sau 20 | Của bạn, 4 | 9 | 16 | 20 |
| ------------ | ------------ | --------- | --------- | --------- | --------- | ------ | ------ | ------ |
| 1 | 4 | 3 | 6 | 6 | | | | |
| 2 | 0 | 3 | 6 | 8 | | | | |
| 3 | $-2$ | $-3$ | $-2$ | 2 | | | | |
| 4 | 0 | $-3$ | $-4$ | $-4$ | | | | |
| 5 | 2 | 1 | 2 | 2 | | | | |
| 6 đến 20 | | | | | | | | |
| Vị trí trung bình | 0,2 | $-0{,}7$ | $-1{,}0$ | $-0{,}8$ | | | | |
| Trung bình của bình phương | 4,0 | 7,0 | 17,2 | 24,0 | | | | |

:::

## So sánh {#sec:ato-lab-walk-compare}

Định luật cho 4, 9, 16 và 20. Lần chạy mô phỏng cho 4,0; 7,0; 17,2 và 24,0. Như vậy là tốt hay dở? Bạn chỉ nói được khi biết trung bình của 20 lượt có thể lệch bao nhiêu do ngẫu nhiên.

Chúng tôi cho một chương trình làm cả bài thực hành này hàng nghìn lần. Cứ ba lần thì hai lần trung bình của bình phương rơi vào dải tô màu của @fig:ato-lab-walk-results. Dải ấy rộng chừng 30 phần trăm về mỗi phía. Sau 16 đồng xu, nó đi từ 11 đến 21. Vậy 24,0 ở 20 đồng xu không phải là lỗi, và các con số của bạn có thể trông còn xấu hơn của chúng tôi.

::: figure fig:ato-lab-walk-results {fig=p1-01-lab-walk-results width=1}
Trung bình của bình phương vị trí sau 4, 9, 16 và 20 đồng xu. **Số mô phỏng.** Đường thẳng là định luật. Chấm to là lần chạy trong bảng, chấm nhỏ là bốn lần chạy khác, mỗi lần 20 lượt. Cứ ba lần chạy thì hai lần rơi vào dải tô màu.
:::

Có một điều hầu như không bao giờ sai. Trung bình của bình phương sau 16 đồng xu lớn hơn sau 4 đồng xu, và lớn hơn nhiều. Nếu người đi cứ thế đi xa dần như ô tô, nó sẽ lớn gấp 16 lần, chứ không phải 4 lần. Đồng xu của bạn chọn đằng nào?

Bạn muốn câu trả lời rõ hơn mà không phải tung thêm? Các hàng của bạn chứa nhiều hơn những gì bạn đã dùng. Hãy cắt mỗi hàng 20 đồng thành năm đoạn, mỗi đoạn 4 đồng. Mỗi đoạn là một chuyến đi riêng bắt đầu từ 0, như trong @fig:ato-one-row-five-walks. Bây giờ bạn có 100 chuyến đi 4 bước thay vì 20, và trung bình của bình phương chỉ còn lệch chừng 12 phần trăm. Trong lần chạy của chúng tôi, nó là 4,4. Chúng tôi cũng đã làm như thế với vết đi của hạt Perrin.

::: figure fig:ato-one-row-five-walks {fig=p1-01-one-row-five-walks width=1}
Hàng mô phỏng thứ nhất, cắt thành năm chuyến đi, mỗi chuyến bốn đồng xu. Chuyến nào cũng bắt đầu lại từ 0. Năm bình phương là 16, 0, 0, 4 và 0, trung bình là 4. Chỉ một hàng mà gần định luật đến thế là do may.
:::

## Ít đồng xu hơn, bước dài hơn {#sec:ato-lab-walk-pairs}

Bây giờ đến phần quan trọng đối với nguyên tử. Chỉ lấy mười đồng xu, và cho mỗi đồng tính là hai bước. Một hàng mười đồng vẫn có tất cả 20 bước. Hãy đoán trước: người đi có đi xa bằng lúc trước không?

Tung 20 lượt rồi lấy trung bình của các bình phương. Với mười bước, định luật cho 10. Mỗi bước dài gấp đôi, nên mỗi bình phương lớn gấp bốn, và trung bình là $4 \times 10 = 40$. Với 20 đồng tính từng bước một, nó là 20. Chuyến đi có cùng số bước như trước, vậy mà trung bình của bình phương lớn gấp đôi.

Vậy người đi cho bạn biết mỗi suất to chừng nào. Hãy nghĩ đến mưa trên mái tôn. Mưa phùn nghe rì rào đều đều, còn mưa nặng hạt thì lộp độp, dù cùng một lượng nước rơi xuống. Nếu nước trơn mịn, chẳng chia thành suất nào, thì các lực đẩy lên hạt sẽ triệt tiêu hoàn toàn và hạt đứng yên. Hạt không đứng yên. Từ độ rộng điệu nhảy của nó, bạn tính ngược ra được độ lớn của mỗi suất. Perrin đã làm thế với các hạt của ông, và bạn sẽ tự làm trong @sec:what-could-be-wrong.

Bạn đã đạt mục tiêu khi nói được hai điều về bảng của chính mình. Trung bình của bình phương tăng thế nào theo số đồng xu? Và kết quả của 20 lượt có thể lệch bao nhiêu?

## Bạn thấy gì, bên trong có gì, kí hiệu nói gì {#sec:ato-lab-walk-three}

**Bạn thấy:** một hàng đồng xu và một vị trí lên lên xuống xuống. Không hàng riêng lẻ nào cho thấy một định luật.

**Bên trong:** trong nước quanh một hạt, mỗi cú va là một phân tử. Hạt thật nhận nhiều cú va hơn số đồng xu của bạn rất nhiều, và nó đi được theo mọi hướng.

**Các kí hiệu:** trung bình của $x^2$ bằng số bước, như trong @eq:ato-mean-square.

Có một điểm đồng xu của bạn đơn giản hơn hạt. Các bước của bạn dài như nhau và nối tiếp nhau. Hạt thì bị va mạnh có, nhẹ có, và từ nhiều phía cùng lúc. Định luật vẫn thế, vì trong phần suy dẫn chỉ một điều là quan trọng: bước kế tiếp không biết gì về các bước trước nó.

## Không thành công?

Chưa có bạn đọc nào gửi kết quả về. Đây là những nguyên nhân mà chúng tôi dự kiến.

- **Trung bình của bình phương quá nhỏ ở mọi cột.** Hàng đã bị lựa. Nếu bạn cố làm cho công bằng, bạn sẽ xếp ngửa, sấp, ngửa, sấp, và người đi như thế chẳng bao giờ đi xa được. Hãy nhìn vào mặt bàn trong lúc ngón tay nhặt đồng xu.
- **Trung bình của bình phương quá lớn.** Tìm lượt nào có vị trí từ 12 trở lên và cộng lại hàng ấy. Chỉ một vị trí sai cũng kéo cả cột lên, vì nó bị bình phương.
- **Vị trí trung bình xa 0.** Sau 20 đồng xu, lệch đến khoảng 2 bước vẫn có thể là ngẫu nhiên. Nếu hơn, hãy lắc lâu hơn. Đồng xu nằm bẹp giữa hai bàn tay thì không lật.
- **Các lượt giống nhau.** Vẫn những đồng xu ấy hiện cùng một mặt. Hãy vừa lắc vừa đếm đến mười.

## Thay đổi một điều

- Cho mặt ngửa tính hai bước sang phải và mặt sấp một bước sang trái. Bây giờ người đi bị trôi. Khi thêm đồng xu, cái nào tăng nhanh hơn: sự trôi hay sự toả rộng?
- Lấy hai hàng cùng lúc. Một hàng cho các bước trái phải, hàng kia cho các bước tới lui. Đó là chuyến đi trên mặt phẳng, như của hạt Perrin. Sau 16 bước, trung bình của bình phương khoảng cách là bao nhiêu, và bạn cần định lí nào?
- Gộp bảng của bạn với bảng của bốn bạn cùng lớp. Trung bình của 100 lượt lệch bao nhiêu?

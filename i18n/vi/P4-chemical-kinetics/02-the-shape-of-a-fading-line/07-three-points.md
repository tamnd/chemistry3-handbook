---
title: Ba điểm
source: content/P4-chemical-kinetics/02-the-shape-of-a-fading-line/07-three-points.md
source_hash: 2f8a8efe
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần năm con số và một máy tính bỏ túi, hoặc một bảng tính. Một chương trình đã đọc các con số từ trang của bài báo, và không ai gõ chúng bằng tay.

## Câu hỏi

Ba điểm nói được bao nhiêu? Thuốc nhuộm ở @sec:fad-dye mất màu nhanh hơn khi có nhiều hydroxide hơn. Hằng số tuân theo một luỹ thừa, hay một đường thẳng có tung độ gốc? Và nếu bạn được thêm *một* lần chạy nữa, bạn sẽ xin lần nào?

::: lab lab:fad-three-points (Ba điểm và hai định luật) {kind=data data=crystal-violet-2020}

Mọi việc ở đây chỉ làm với các con số. Đừng tìm mua thuốc nhuộm hay hydroxide để làm bài này: thuốc nhuộm có hại, và hydroxide gây bỏng da và mắt.

**Các hằng số** [@salahudeen2020, Table 1]. Trong mỗi lần chạy, lúc đầu thuốc nhuộm có $\qty{2.6e-5}{mol/L}$.

| $[\ce{OH-}]_0$, mol/L | $k'$ ở 21 °C, 1/min | $k'$ ở 6 °C, 1/min |
| --- | --- | --- |
| 0,008 | 0,146 | không xác định |
| 0,016 | 0,230 | 0,147 |
| 0,024 | 0,313 | 0,189 |

**Việc của bạn.**

1. **Bậc từ các cặp.** Lấy ba điểm ở 21 °C từng cặp một, và tính bậc theo hydroxide từ mỗi cặp. Bạn có được cùng một con số ba lần không?
2. **Luỹ thừa.** Vẽ $\ln k'$ theo $\ln[\ce{OH-}]_0$, kẻ đường thẳng tốt nhất qua ba điểm, và viết ra $k' = K\,[\ce{OH-}]_0^{\,m}$.
3. **Đường thẳng.** Vẽ $k'$ theo $[\ce{OH-}]_0$, và viết ra $k' = a + b\,[\ce{OH-}]_0$. Nếu $a$ là có thật thì nó có nghĩa gì?
4. **Ai lệch bao nhiêu?** Tính xem mỗi định luật nói gì ở ba điểm, rồi trừ đi các hằng số đo được. Bài báo cho sai số của bốn lần lặp lại một thí nghiệm là 1,4 phần trăm. Bạn có loại được một trong hai định luật không?
5. **Một lần chạy nữa.** Tính xem cả hai định luật nói gì ở 0,002, 0,004, 0,04 và 0,08 mol/L. Ở đâu chúng cách xa nhau nhất, tính bằng phần trăm? Bây giờ hãy nghĩ cả đến đồng hồ: các tác giả đọc màu 30 giây một lần. Bạn sẽ xin lần chạy nào?
6. **Các lần chạy lạnh.** Làm bước 3 với hai điểm ở 6 °C. Hãy nhìn hai tung độ gốc của bạn, và hai độ dốc của bạn. Có gì lạ không?

:::

## So sánh

Hãy tự làm trước. Đây là các con số của chúng tôi.

- **Các cặp.** Hai điểm thấp cho 0,66, hai điểm cao cho 0,76, và hai điểm ngoài cùng cho 0,69. Bài báo dùng cặp cao, nên có 0,76. Một luỹ thừa thật thì lần nào cũng cho cùng một con số, trong phạm vi sai số. Với 1,4 phần trăm trên mỗi hằng số, một cặp điểm cạnh nhau đúng đến 0,03 hoặc 0,05. Vậy 0,66 và 0,76 cách nhau gần hai lần sai số. Đây là một gợi ý, không phải một bằng chứng.
- **Luỹ thừa:** $k' = 4{,}06\,[\ce{OH-}]_0^{\,0{,}69}$.
- **Đường thẳng:** $k' = 0{,}0627 + 10{,}4\,[\ce{OH-}]_0$. Tung độ gốc sẽ nói rằng thuốc nhuộm cũng mất màu khi không có chút hydroxide nào từ chai, với 0,063 mỗi phút, và rằng bậc theo hydroxide là một.
- **Các độ lệch.** Đường thẳng lệch nhiều nhất 0,0002, và như thế tốt hơn mức mà bất cứ ai đo được. Luỹ thừa lệch đến 0,004, tức là 1,9 phần trăm. Con số ấy hơn một lần sai số một chút. Đường thẳng trông tốt hơn. Nhưng ba điểm và hai con số tự do chỉ để lại *một* con số để thử. Bạn không loại được luỹ thừa.

::: figure fig:fad-data-lab-three-points {fig=p4-02-data-lab-three-points width=1}
Ba hằng số ở 21 °C trên hai loại trục, với cả hai định luật. Bên trái thì đường thẳng là thẳng, bên phải thì luỹ thừa là thẳng. Số liệu: [@salahudeen2020].
:::

- **Một lần chạy nữa.**

| $[\ce{OH-}]_0$, mol/L | Đường thẳng, 1/min | Luỹ thừa, 1/min | Đường thẳng chia cho luỹ thừa | Chu kì bán huỷ theo đường thẳng, phút |
| --- | --- | --- | --- | --- |
| 0,002 | 0,084 | 0,056 | 1,50 | 8,3 |
| 0,004 | 0,104 | 0,090 | 1,16 | 6,6 |
| 0,04 | 0,480 | 0,440 | 1,09 | 1,4 |
| 0,08 | 0,898 | 0,711 | 1,26 | 0,8 |

Phần lớn mọi người với tay lấy dung dịch mạnh nhất trước. Nhưng hãy nhìn cột cuối. Ở 0,08 mol/L, một nửa màu mất đi trong chưa đến một phút, mà các tác giả có hai số đọc trong một phút. Dung dịch *loãng* là câu hỏi tốt hơn. Ở 0,002 mol/L, hai định luật chênh nhau một nửa, và lần chạy đủ chậm để theo dõi. Hydroxide vẫn nhiều gấp 76 lần thuốc nhuộm, nên lượng dư làm mất chưa đến một phần trăm. Bài báo nhắc đến một nghiên cứu trước đó ở phía này, với 0,0007 đến 0,0034 mol/L ở 25 và 40 °C. Chúng tôi chưa đọc nó.

::: figure fig:fad-the-point-that-decides {fig=p4-02-the-point-that-decides width=1}
Hai định luật cách nhau bao nhiêu phần trăm, theo lượng hydroxide. Giữa các điểm đã đo, chúng khớp nhau trong khoảng 2 phần trăm. Ở cả hai phía, chúng tách ra. Vùng màu xám có chu kì bán huỷ dưới một phút, quá nhanh để đọc 30 giây một lần.
:::

Và có một câu hỏi không tốn kém bao nhiêu. Hai định luật nói gì khi *không* có hydroxide? Luỹ thừa nói thuốc nhuộm giữ được màu. Đường thẳng nói một nửa mất đi trong 11 phút. Ai có phòng thí nghiệm thì có thể cho thuốc nhuộm vào nước rồi đợi. Bài báo không nói rằng đã có ai làm như vậy.

- **Các lần chạy lạnh.** Hai điểm cho $k' = 0{,}063 + 5{,}25\,[\ce{OH-}]_0$. Độ dốc bằng một nửa độ dốc ở 21 °C, đúng như bạn chờ đợi ở một phản ứng khi lạnh. Còn tung độ gốc? Nó là 0,063, bằng đúng khi nước ấm! Nếu tung độ gốc là một phản ứng riêng thì cái lạnh cũng phải làm nó chậm lại. Vậy có lẽ tung độ gốc không phải là một phản ứng. Nó có thể thuộc về máy đo hoặc về lúc trộn, hoặc định luật thật là một đường cong mà ở đây chỉ trông giống một đường thẳng. Hai điểm ở 6 °C không nói được là cái nào.

**Số liệu loại trừ điều gì.** Bậc không theo hydroxide, vì $k'$ tăng hơn gấp đôi. Và bậc một *không có* tung độ gốc, vì hydroxide gấp ba chỉ cho hằng số gấp 2,1 lần.

**Số liệu không nói được điều gì.** Rằng bậc có thật là một số lẻ hay không. "0,76" trông như một phép đo có hai chữ số. Nó là câu trả lời của hai điểm cho một câu hỏi có hai câu trả lời.

::: pitfall pit:fad-as-many-numbers-as-points (Hai điểm lúc nào cũng vâng lời)
Hai điểm tuân theo mọi định luật có hai con số tự do. Điểm thứ ba là điểm đầu tiên có thể nói không. Nếu bạn muốn biết một định luật có đúng hay không, chứ không chỉ các con số của nó là bao nhiêu, hãy lấy nhiều điểm hơn hẳn số con số tự do của định luật, và đặt chúng ở nơi các định luật tách nhau.
:::

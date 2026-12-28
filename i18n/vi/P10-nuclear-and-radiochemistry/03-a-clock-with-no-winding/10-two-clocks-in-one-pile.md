---
title: Hai chiếc đồng hồ trong một đống số đếm
source: content/P10-nuclear-and-radiochemistry/03-a-clock-with-no-winding/10-two-clocks-in-one-pile.md
source_hash: fc769aa2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mẫu được gửi đến mà không có nhãn. Có người đã đếm nó vào mười hai ngày, mỗi lần đúng bấy nhiêu phút. Các số đếm giảm, lúc đầu nhanh rồi chậm lại. Trong đó có bao nhiêu nuclit, và chu kì bán rã của chúng là bao nhiêu?

**Chưa có người nào làm thử.** Các con số là tự nghĩ ra. Một chương trình đã tạo chúng từ hai nuclit và cho mỗi số đếm dao động như một số đếm thật.

::: lab lab:clk-does-the-pile-cool (Hai chiếc đồng hồ trong một đống số đếm) {kind=data data=P10/chain-model materials=none}

*Câu hỏi.* Bạn có tách được hai chu kì bán rã bằng một cây thước không?

*Trước khi bắt đầu.* Từ ngày 0 đến ngày 2, số đếm giảm từ 9096 xuống 6060. Nếu chỉ có một nuclit, chu kì bán rã của nó sẽ là ______ ngày, và vào ngày 60 sẽ còn ______ số đếm.

| Ngày | Số đếm |
| ---: | ---: |
| 0 | 9096 |
| 2 | 6060 |
| 4 | 4035 |
| 6 | 2718 |
| 8 | 2054 |
| 10 | 1427 |
| 15 | 822 |
| 20 | 548 |
| 30 | 336 |
| 40 | 232 |
| 50 | 169 |
| 60 | 121 |

*Bạn làm gì.*

1. Lấy giấy có những bước bằng nhau cho những hệ số bằng nhau trên trục đứng. Nếu không có, hãy vẽ $\log_{10}$ của số đếm lên giấy thường.
2. Vẽ mười hai điểm. Chúng có nằm trên một đường thẳng không?
3. Đặt thước theo bốn điểm cuối và kẻ đường thẳng lùi về ngày 0. Đọc chu kì bán rã của nó, và số đếm của nó vào ngày 0.
4. Đọc đường này ở các ngày 0, 2, 4, 6, 8 và 10, rồi trừ nó khỏi số đếm của những ngày ấy.
5. Vẽ phần còn lại. Kẻ một đường thẳng, và đọc chu kì bán rã thứ hai.
6. Cộng hai đường của bạn lại rồi so với mười hai số đếm.

*Câu hỏi thêm.*

- *(a)* Bạn tìm ra hai chu kì bán rã nào, và vào ngày 0 mỗi nuclit có bao nhiêu số đếm?
- *(b)* Vì sao bạn phải bắt đầu ở cuối, chứ không phải ở đầu?
- *(c)* Có người đã dừng ở ngày 10. Họ sẽ nói gì?
- *(d)* Có người chỉ dùng ngày 50 và ngày 60. Họ được chu kì bán rã nào, và vì sao nó kém giá trị hơn con số của bạn?
- *(e)* Đoạn cuối thẳng có chứng minh rằng chỉ còn một nuclit không?

*Chúng tôi tìm được gì, bằng một chương trình.* Nó khớp các đường thẳng và cho mỗi điểm trọng số theo số đếm của điểm ấy.

::: figure fig:clk-pile {fig=p10-03-pile-of-counts width=1}
Mười hai số đếm trên một trục có hệ số bằng nhau. Đường thoải đi qua bốn vòng tròn cuối. Các ô vuông nhỏ là phần còn lại khi trừ nó đi, và chúng nằm trên một đường dốc của riêng mình. Các con số là tự nghĩ ra.
:::

*(a)* Nuclit chậm có 20,3 ngày với độ không chắc 1,9, và 930 số đếm vào ngày 0. Nuclit nhanh có 2,98 ngày và 8190 số đếm. Các con số đứng sau trò chơi là 20 ngày với 1000 và 3,0 ngày với 8000. *(b)* Ở cuối, nuclit nhanh đã hết, và máy đếm chỉ nghe thấy nuclit chậm. Ở đầu, nó nghe cả hai, và không đường thẳng nào ứng với một tổng. *(c)* Vào ngày 10, một nửa số đếm vẫn đến từ nuclit nhanh. Một đường thẳng qua sáu điểm đầu trông gần như khớp, và cho ra một chu kì bán rã hơi ngắn hơn 4 ngày, chẳng thuộc về nuclit nào. *(d)* Họ được 20,7 ngày. Gần đến thế là nhờ may mắn: với 169 và 121 số đếm, tỉ số có độ không chắc một phần tám, và chu kì bán rã có thể là 15 ngày hoặc 32. *(e)* Không. Một nuclit thứ ba có chu kì bán rã gần 20 ngày, hoặc chỉ có ít số đếm, sẽ ẩn trong đó. Đoạn cuối nói rằng *một đường là đủ* cho những điểm này.

*Bài này không cho thấy điều gì.* Một máy đếm thật cũng kêu lách tách khi không có mẫu nào. Số đếm nền như vậy sẽ bẻ cong đoạn cuối của đường lên phía trên, và phải trừ nó đi trước. Chương 4 làm việc này. Còn chu kì bán rã thì không gọi tên nuclit nào. Muốn thế, người ta nhìn vào năng lượng của các tia.
:::

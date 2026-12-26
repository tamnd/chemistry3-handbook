---
title: Bước nào đáng làm cho tốt hơn
source: content/A1-quantitative-analysis/13-the-uncertainty-budget/03-which-step-is-worth-it.md
source_hash: 57932af4
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên bàn có bốn con số: 0,30 phần trăm cho iodine, 0,60 cho điểm cuối, 0,10 cho dụng cụ thuỷ tinh và 0,40 cho các lần lặp lại. Bước tiếp theo mất một phút, và nó quyết định 1000 đô la sẽ đi đâu.

## Các diện tích {#sec:ubg-areas}

::: example ex:ubg-four-sources (Bốn nguồn, một tổng)
Kết quả là một tích của các số đưa vào, và không nguồn nào biết gì về nguồn khác. Vậy ta cộng các bình phương:
$$ u = \sqrt{\qty{0.30}{}^2 + \qty{0.60}{}^2 + \qty{0.10}{}^2 + \qty{0.40}{}^2} = \sqrt{\qty{0.62}{}} = \qty{0.79}{} \text{ phần trăm.} $$

| Nguồn | $u_i$, phần trăm | $u_i^2$ | Phần đóng góp |
| --- | --- | --- | --- |
| điểm cuối | 0,60 | 0,36 | 58 % |
| các lần lặp lại | 0,40 | 0,16 | 26 % |
| iodine | 0,30 | 0,09 | 14,5 % |
| dụng cụ thuỷ tinh | 0,10 | 0,01 | 1,6 % |
| **gộp lại** | **0,79** | **0,62** | |

*Có hợp lí không?* Tổng lớn hơn nguồn lớn nhất một chút, và nhỏ hơn nhiều so với tổng cộng thẳng của cả bốn, là 1,4. Phải như thế mới đúng.
:::

@fig:ubg-squares vẽ bốn con số thành những hình vuông. Hình vuông của tổng có diện tích bằng cả bốn hình kia gộp lại. Bây giờ bạn thấy người bán hàng có gì để bán. Cái cân của anh ta tác động vào hình vuông nhỏ nhất, và hình này chiếm 1,6 phần trăm diện tích. Nếu nó biến mất hẳn thì có ai nhận ra không?

::: figure fig:ubg-squares {fig=a1-13-squares-under-the-root width=1}
Bốn nguồn vẽ thành hình vuông, và hình vuông của tổng có cùng diện tích. Các số bên trong là phần đóng góp, tính bằng phần trăm.
:::

Có một hình thứ hai, cho người thích lắp ghép. Hãy đặt các nguồn làm những cạnh vuông góc, cái này nối tiếp cái kia, như trong @fig:ubg-long-side. Khoảng cách từ chỗ bắt đầu đến chỗ kết thúc là tổng. Một cạnh ngắn vuông góc với một quãng dài hầu như không làm quãng ấy dài thêm.

::: figure fig:ubg-long-side {fig=a1-13-long-side width=1}
Bốn nguồn, mỗi nguồn vuông góc với quãng đã đi được. Quãng ấy lớn dần từ 0,60 lên 0,72, lên 0,78 rồi 0,79 phần trăm.
:::

::: law law:ubg-largest-rules (Nguồn lớn nhất quyết định) {evidence=lab:ubg-one-tablet}
Khi các nguồn không biết gì về nhau, tổng không bao giờ nhỏ hơn nguồn lớn nhất. Một nguồn riêng lẻ nhỏ hơn một phần ba nguồn lớn nhất thì thêm vào tổng chưa đến 6 phần trăm. Vậy hãy làm việc với nguồn lớn nhất trước. Khi một nguồn khác đã trở thành lớn nhất, hãy chuyển sang nguồn ấy.
:::

::: lean law:ubg-largest-rules
**Máy tính đã kiểm tra điều này.** Lean kiểm tra hai câu đầu của quy tắc này, cho số lượng nguồn bất kì. Tổng không bao giờ nhỏ hơn nguồn lớn nhất, và không bao giờ lớn hơn tất cả các nguồn cộng thẳng lại. Thêm một nguồn không quá một phần ba nguồn lớn nhất thì tổng tăng chưa đến 6 phần trăm. Việc tổng là căn của tổng các bình phương thì đưa vào làm giả thiết, và nó cần các nguồn không biết gì về nhau. Nên làm việc với nguồn nào trước là một lời khuyên, và không máy tính nào kiểm tra điều đó.
:::

Bạn sẽ tự chứng tỏ con số trong định luật này (@exr:ubg-a-third). Bản hướng dẫn của các phòng thí nghiệm châu Âu có cùng cái một phần ba ấy: một nguồn nhỏ hơn mức này thì không cần xem xét chi tiết, trừ khi có nhiều nguồn như thế [@ellison2012]. Mười nguồn nhỏ gộp lại thì không nhỏ.

## Có nên mua không? {#sec:ubg-salesman}

::: example ex:ubg-the-salesman (Bốn lời chào hàng)
Mỗi thay đổi làm gì với tổng 0,79 phần trăm? Với cái cân thì chúng ta rộng lượng, và cho cả dòng dụng cụ thuỷ tinh tốt lên mười lần.

- *Cái cân:* 0,10 thành 0,01. Tổng là $\sqrt{0{,}30^2 + 0{,}60^2 + 0{,}01^2 + 0{,}40^2} = 0{,}78$ phần trăm.
- *Mỗi sáng một dung dịch chuẩn mới, tốt hơn sáu lần:* 0,30 thành 0,05. Tổng là 0,73.
- *Hai mươi viên thuốc thay cho năm viên:* 0,40 thành 0,20. Tổng là 0,71.
- *Một điểm cuối tốt gấp đôi:* 0,60 thành 0,30. Tổng là 0,59.
:::

Đây là câu trả lời cho câu hỏi ở đầu chương. Nếu bạn chia đôi nguồn lớn nhất, tổng giảm từ 0,79 xuống 0,59, tức là một phần tư. Nó không giảm một nửa, vì ba nguồn kia vẫn còn đó. Còn nguồn nhỏ nhất, dù tốt lên mười lần, chỉ đem lại một phần trăm của một phần trăm.

@fig:ubg-price đặt giá tiền bên cạnh phần được lợi. Giá do chúng tôi đặt ra, và một phòng thí nghiệm thật có giá của riêng nó. Với điểm cuối, thứ cần mua là một ngọn đèn cùng một cảm biến, nhìn xuyên qua chất lỏng đục và không biết mệt. Hình vẽ có một góc mà bạn muốn đến: ở thấp, và ở bên trái.

::: figure fig:ubg-price {fig=a1-13-price-and-gain interactive=choose-what-to-buy width=1}
Bốn lời chào hàng: giá của chúng, và tổng còn lại. Đường nét đứt là tổng của hôm nay. Giá do chúng tôi đặt ra. Trên bản mạng, bạn làm cho một nguồn tốt lên từng bước, và nhìn tổng chạm tới mức sàn của nó.
:::

Vậy người bán hàng ra về, và phòng thí nghiệm mua cái cảm biến. Đã xong chưa? Chưa. Bây giờ điểm cuối có 0,30 phần trăm, và nguồn lớn nhất là độ phân tán của các viên thuốc, với 0,40. Cũng trang giấy ấy cho bạn biết bước tiếp theo, và bước này không tốn thêm tiền mua máy, chỉ cần thêm viên thuốc.

Nếu có người làm cho điểm cuối tốt hơn nữa, xuống đến 0 thì sao? @fig:ubg-total-largest đi theo chuyện đó. Tổng giảm, rồi đường cong nằm ngang dần, vì ba nguồn kia làm thành một mức sàn ở 0,51 phần trăm. Khi bạn đến đoạn nằm ngang của một đường cong, hãy dừng lại và tìm một đường cong khác.

::: figure fig:ubg-total-largest {fig=a1-13-total-against-largest width=1}
Tổng, khi chỉ có điểm cuối tốt lên. Đường cong bắt đầu ở bên phải, với 0,60. Ở bên trái nó chạm tới mức sàn của ba nguồn kia.
:::

Thêm viên thuốc thì cũng có một mức sàn (@fig:ubg-more-tablets). Với một viên, tổng là 1,13 phần trăm, với năm viên là 0,79, với hai mươi viên là 0,71. Với vô số viên thì nó sẽ là 0,68, vì iodine, con mắt và dụng cụ thuỷ tinh vẫn thế cho mọi viên. Năm viên đầu đem lại nhiều. Đi từ hai mươi viên lên một nghìn viên thì được ít hơn những gì viên thứ tư đã đem lại.

::: figure fig:ubg-more-tablets {fig=a1-13-more-tablets width=1}
Tổng theo số viên thuốc. Đường nét đứt là mức sàn 0,68 phần trăm, mà không viên thuốc nào dời đi được.
:::

## Hai kết quả, một cái chai {#sec:ubg-cancels}

Đôi khi một nguồn biến mất mà không ai phải trả tiền. Phòng thí nghiệm đo hai nhãn hiệu thuốc trong cùng một ngày, với cùng một chai iodine. Nếu con số của iodine cao hơn sự thật 0,3 phần trăm thì cả hai kết quả đều cao hơn 0,3 phần trăm. Khách hàng muốn biết nhãn hiệu nào có nhiều hơn. Trong *tỉ số* của hai kết quả, con số của iodine vừa ở trên vừa ở dưới, và nó triệt tiêu (@fig:ubg-cancels).

::: figure fig:ubg-cancels {fig=a1-13-same-standard-cancels width=1}
Hai kết quả với một chai iodine. Cái xương của iodine là cùng một cái ở cả hai, nên nó ra khỏi tỉ số. Những xương khác thì mỗi bên có cái của mình, và cả hai đều ở lại.
:::

::: example ex:ubg-standard-cancels (Hai viên thuốc so với một chất chuẩn)
Mỗi kết quả có điểm cuối với 0,60, dụng cụ thuỷ tinh với 0,10 và các lần lặp lại với 0,40 phần trăm.

*Không tính iodine:* một kết quả có $\sqrt{0{,}60^2 + 0{,}10^2 + 0{,}40^2} = 0{,}73$ phần trăm. Tỉ số của hai kết quả có $\sqrt{2} \times 0{,}73 = 1{,}03$ phần trăm.

*Có tính iodine, như thể mỗi kết quả có một chai riêng:* $\sqrt{2} \times 0{,}79 = 1{,}11$ phần trăm.
:::

Ở đây bạn chỉ bớt được một chút, vì iodine không phải là nguồn lớn nhất. Nhưng hãy nhìn điểm cuối. Nếu cùng một người cả hai lần đều dừng ở cùng một màu xanh lam, và cả hai chất lỏng đục như nhau, thì con mắt cũng có mặt trong cả hai kết quả. Khi ấy tỉ số có $\sqrt{2} \times \sqrt{0{,}10^2 + 0{,}40^2} = 0{,}58$ phần trăm. Nguồn lớn nhất đã ra khỏi câu hỏi! Trong F3, các vạch của một ống tiêm cũng biến mất theo cách ấy (@sec:bud-cancel), và trong @sec:cal-shared là đường thẳng của một phép hiệu chuẩn.

Chuyện này cũng đã xảy ra ngay trong bảng thành phần của chúng ta, mà chúng tôi chưa nói với bạn. Cái burette đã đo 26,0 mL thiosulfate với muối cũng đo 25,0 mL của cùng dung dịch thiosulfate ấy với iodine. Trong con số của iodine, một thể tích ở trên và một thể tích ở dưới. Nếu các vạch sai theo cùng một tỉ lệ ở cả hai chỗ thì sai lệch triệt tiêu. Vì thế trong bảng của @sec:ubg-four-numbers không có burette nào.

Khi nào một nguồn triệt tiêu? Ba điều phải đúng. Nó có mặt trong cả hai kết quả, với cùng một dấu và cùng một độ lớn. Hai việc được làm theo cùng một cách và gần nhau về thời gian. Và câu hỏi của bạn là về tỉ số hoặc hiệu, chứ không phải về riêng một kết quả nào. Ai hỏi "bao nhiêu miligam?" thì nhận trọn cả thanh.

## Gieo xúc xắc {#sec:ubg-dice}

"Sao lại là bình phương?" Khoá học nào cũng có người hỏi. "Nếu bốn thứ có thể sai 0,3; 0,6; 0,1 và 0,4 thì kết quả có thể sai 1,4." Có thể. Nhưng chuyện đó hay xảy ra đến mức nào?

Chúng ta hãy làm phép phân tích một nghìn lần mà không cần viên thuốc nào. Với mỗi phép phân tích, một máy tính gieo bốn con xúc xắc: một sai lệch cho iodine, một cho điểm cuối, một cho dụng cụ thuỷ tinh và một cho các lần lặp lại. Mỗi sai lệch theo một hình chuông có bề rộng riêng. Rồi bốn sai lệch được cộng lại, kèm theo dấu của chúng (@fig:ubg-dice).

::: figure fig:ubg-dice {fig=a1-13-dice-for-a-budget interactive=throw-the-dice width=1}
Một nghìn phép phân tích làm bằng xúc xắc. Đống này có độ lệch chuẩn 0,77 phần trăm. Đường cong đậm là một hình chuông với 0,79, lấy từ tổng các bình phương. Các con số do một máy tính tạo ra, với một điểm khởi đầu cố định. Trên bản mạng, bạn gieo mười, một trăm hoặc một nghìn phép phân tích với bốn nguồn của riêng bạn.
:::

Đống ấy rộng 0,77 phần trăm, còn các bình phương đã nói 0,79. Trong 961 trên 1000 phép phân tích, kết quả nằm trong vòng hai lần số ấy. Chỉ có 67 phép sai hơn 1,4 phần trăm, về phía này hoặc phía kia.

::: example ex:ubg-straight-sum (Tổng cộng thẳng)
Cộng không bình phương thì bốn nguồn cho $0{,}30 + 0{,}60 + 0{,}10 + 0{,}40 = 1{,}4$ phần trăm. Khi nào thì đây là con số đúng? Cả bốn sai lệch phải đi về cùng một phía, và mỗi cái phải lớn bằng $u$ của nó hoặc lớn hơn.

Dấu đầu tiên là dấu nào cũng được, và mỗi dấu trong ba dấu còn lại có một nửa cơ hội giống nó. Vậy là một phần tám. Mỗi sai lệch lớn hơn $u$ của nó trong 32 trên 100 trường hợp, nên cả bốn cùng lớn như thế trong $0{,}317^4$, tức là một phần trăm số trường hợp. Gộp lại thì đó là khoảng một phép phân tích trong 800. Một bảng thành phần cộng thẳng được làm ra cho đúng một ngày ấy.
:::

Xúc xắc còn cho thấy các bình phương hết hiệu lực ở đâu. Chúng cần những sai lệch không biết gì về nhau. Nếu hai cái xương cùng treo trên một nguyên nhân, chẳng hạn hai dung dịch từ một cái bình không tốt, thì sai lệch của chúng luôn đi về cùng một phía. Khi ấy hai cái này *phải* cộng thẳng, và chỉ khi ấy thôi.

::: check chk:ubg-the-salesman
Một phòng thí nghiệm đo nitrate trong đất của một cánh đồng. @fig:ubg-check-salesman có bốn nguồn của nó: các túi đất 3,0 phần trăm, việc pha loãng 0,5, đường chuẩn 1,0, các lần lặp lại 1,0.

1. Tổng lớn bao nhiêu, và nguồn lớn nhất có phần đóng góp nào?
2. Một người bán hàng chào một cái pipette tốt gấp đôi. Nó đem lại gì?
3. Phòng thí nghiệm có thể dùng số tiền ấy để lấy gấp đôi số túi đất ngoài đồng. Việc đó đem lại gì?
4. Sau đó, nguồn nào lớn nhất?
:::

::: figure fig:ubg-check-salesman {fig=a1-13-check-the-salesman width=1}
Dùng cho phần kiểm tra. Bốn nguồn của một phương pháp đo nitrate trong đất. Các con số do chúng tôi đặt ra.
:::

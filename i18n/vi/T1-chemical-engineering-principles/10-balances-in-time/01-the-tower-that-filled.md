---
title: Cái tháp đầy lên
source: content/T1-chemical-engineering-principles/10-balances-in-time/01-the-tower-that-filled.md
source_hash: 2e384d21
translator: agent:vi-2026-12
reviewed_by: ""
---

Tài khoản ngân hàng không quan tâm bạn giàu đến đâu. Tiền vào nhiều hơn ra thì nó lớn lên. Tiền vào ít hơn thì nó nhỏ đi. Một chậu nước cũng y như vậy. Nghe thì dễ, thế mà nhiều người vẫn làm sai. Lát nữa bạn sẽ thấy là bao nhiêu người.

::: figure fig:tim-look-here-first {fig=t1-10-look-here-first width=1}
Hãy nhìn vào đây trước. Một mũi tên vào, một mũi tên ra, và một đường bao quanh nước. Phần mà hai mũi tên không bù cho nhau chính là phần làm mực nước dịch chuyển.
:::

## Nó thay đổi nhanh đến đâu? {#sec:tim-how-fast}

Một cái chậu có 20 L nước. Mỗi phút 12 L chảy vào và 6 L chảy ra. Sau một phút có thêm 6 L. Sau hai phút có thêm 12 L. Đến đây bạn chưa cần ý gì mới.

Nhưng nếu các dòng chảy thay đổi trong lúc bạn nhìn thì sao? Khi ấy bạn không thể nói "trong mười phút". Bạn chỉ nói được *lúc này* nó nhanh đến đâu. Độ dốc sinh ra để làm việc đó.

::: theorem thm:tim-content (Lượng chứa thay đổi) {lean="none: đây là định luật bảo toàn khối lượng cho một cái hộp thật, viết cho một khoảng thời gian ngắn"}
Vẽ một đường khép kín. Bên trong là khối lượng $m$ của một chất không được tạo ra và không bị tiêu hao. Khi đó, tại mỗi thời điểm,
$$ \frac{\mathrm{d}m}{\mathrm{d}t} = \dot m_\mathrm{in} - \dot m_\mathrm{out} . $$ {#eq:tim-content}
Ở đây $\dot m_\mathrm{in}$ là tổng mọi dòng đi vào, và $\dot m_\mathrm{out}$ là tổng mọi dòng đi ra.
:::

Điều này từ đâu mà có? Hãy lấy phép cân bằng của @sec:mbl-store cho một khoảng thời gian ngắn $\Delta t$. Đi vào là $\dot m_\mathrm{in}\,\Delta t$, và đi ra là $\dot m_\mathrm{out}\,\Delta t$. Hiệu của chúng tích lại. Chia hiệu ấy cho $\Delta t$, rồi cho thời gian ngắn dần, ngắn dần. Chỉ có thế.

Hãy cẩn thận với hai kí hiệu trông giống nhau. $\dot m$ có dấu chấm là một *dòng*, tức là thứ đi qua đường bao. Còn $\mathrm{d}m/\mathrm{d}t$ là một *sự thay đổi*, xảy ra ở bên trong. Chúng có cùng đơn vị, kilôgam mỗi giờ, mà vẫn không phải là một. Trong cái hộp ở trạng thái dừng, các dòng có thể rất lớn mà sự thay đổi thì bằng 0.

Với một chất lỏng có khối lượng riêng không đổi, bạn được viết thể tích thay cho khối lượng: $\mathrm{d}V/\mathrm{d}t = \dot V_\mathrm{in} - \dot V_\mathrm{out}$. Hãy nhớ rằng đó chỉ là cho tiện. Kilôgam thì được bảo toàn. Lít chỉ được bảo toàn chừng nào không có gì ấm lên. Lát nữa bạn sẽ gặp một cái tháp mà điều này trở nên quan trọng.

## Hai dòng chảy, một mực nước {#sec:tim-two-flows}

Bây giờ đến một hình vẽ, và hãy cầm bút chì lên. Một máy bơm lúc nào cũng lấy 6 L/min ra khỏi bể. Lúc đầu vòi cho 12 L/min, nhưng có người vặn nhỏ lại, chậm và đều. Sau 20 phút thì vòi đóng hẳn. Lúc bắt đầu trong bể có 20 L.

Trước khi xem @fig:tim-flow-above-level-below, bạn hãy vẽ hai dòng chảy trên cùng một hình. Rồi vẽ bên dưới xem lượng nước đi như thế nào. Lúc nào trong bể có nhiều nước nhất?

::: figure fig:tim-flow-above-level-below {fig=t1-10-flow-above-level-below width=1}
Phía trên là hai dòng chảy, phía dưới là lượng nước. Bốn thời điểm được đánh dấu là 5, 10, 15 và 20 phút. Phần tô màu giữa hai dòng là lượng nước đã tích lại.
:::

Bạn có cho mực nước tụt ngay từ phút đầu, "vì vòi cho ngày càng ít" không? Vậy thì bạn có rất nhiều người đi cùng. Hãy xem phút thứ 5. Vòi đã giảm còn 9 L/min, nhưng máy bơm chỉ lấy 6. Vậy mỗi phút vẫn thêm 3 L. Mực nước *lên*, chỉ là lên chậm hơn trước. Nó lên cho đến phút thứ 10. Ở đó hai dòng bằng nhau, và đúng lúc ấy mực nước đứng yên. Đó là điểm cao nhất: 50 L. Sau đó nó mới tụt.

Với mọi hình vẽ kiểu này, ba quy tắc là đủ:

- *Dòng vào nằm trên dòng ra:* mực nước lên, dù bản thân dòng vào có thay đổi thế nào.
- *Hai đường cắt nhau:* ở đó mực nước có một đỉnh hoặc một đáy. Bạn đã biết điều này từ tháp nước ở @sec:mbl-store.
- *Diện tích giữa hai đường* là lượng nước tích lại. Trong @fig:tim-flow-above-level-below, hình tam giác cao 6 L/min và dài 10 min, nên $\frac{1}{2}\times 6 \times 10 = 30$ L. Lượng nước đi từ 20 lên 50 L.

Bây giờ trở lại bồn tắm ở đầu chương. Bạn đã vặn vòi còn một nửa. *Chưa thể nói mực nước làm gì.* Nếu lỗ thoát lấy 8 L/min và vòi giảm từ 20 xuống 10 L/min thì bồn vẫn đầy lên. Nếu lỗ thoát lấy 12 L/min thì bồn cạn dần. Sự thay đổi của dòng vào không nói lên điều gì. Bạn phải so dòng vào với *dòng ra*.

::: remark rem:tim-many-get-it-wrong (Bao nhiêu người làm sai?)
Ở hai trường đại học nổi tiếng, 173 sinh viên được xem một đồ thị cho số người vào và số người ra khỏi một cửa hàng trong mỗi phút. Gần như ai cũng nói được lúc nào người vào nhiều nhất (96 phần trăm). Còn lúc nào *trong* cửa hàng đông nhất? Chỉ 44 phần trăm tìm ra. Tất cả các sinh viên ấy đều đã học giải tích. Các tác giả nói vì sao: nhiều người nghĩ lượng chứa phải trông giống dòng chảy [@cronin2009]. Đây không phải là thiếu toán. Đây là một hình vẽ mà bạn chưa vẽ. Bây giờ thì bạn đã vẽ rồi.
:::

::: figure fig:tim-draw-it-yourself {fig=t1-10-draw-it-yourself width=1}
Đến lượt bạn. Hai dòng chảy đã cho, còn hệ trục bên dưới để trống. Lúc đầu trong bể có 30 L. Hãy bắt đầu từ những chỗ hai dòng cắt nhau. Đáp án nằm trong phần lời giải, ở @chk:tim-tower.
:::

::: figure fig:tim-flows-by-hand {fig=t1-10-flows-by-hand width=1 interactive=tim-flows-by-hand}
Bạn đặt hai dòng chảy cho nửa giờ đầu và nửa giờ sau, và lượng nước tự vẽ đường cong của mình. Hãy thử làm cho dòng vào giảm trong khi mực nước lên.
:::

## Buổi sáng ở Texas City {#sec:tim-texas-city}

Bây giờ bạn làm được phép tính mà không ai làm vào ngày 23 tháng 3 năm 2005. Mọi con số trong câu chuyện này lấy từ bản báo cáo của cơ quan đã điều tra vụ tai nạn [@csbtexascity2007].

Tháp này tách một hỗn hợp dầu nhẹ và dầu kém nhẹ hơn, hơi giống xăng nhẹ. Đó là một cái ống dựng đứng, rộng 3,8 m và cao 52 m. Tháp đã ngừng chạy vài tuần, và sáng hôm ấy người ta cho nó chạy lại. Lúc 9 giờ 51, chất lỏng bắt đầu chảy vào. Đường ra là một cái van ở chân tháp. Van đang đóng. Đồng hồ ở van ấy vẫn báo một dòng 4100 thùng mỗi ngày. Người vận hành biết van đã khoá, và cơ quan điều tra kết luận rằng có lẽ không có gì chảy ra.

Những người trong phòng điều khiển có một đồng hồ đo mực chất lỏng. Nhưng nó chỉ thấy được phần thấp nhất của tháp, đến khoảng 2,7 m. Mọi thứ ở trên mức ấy nó không thấy. Suốt buổi sáng nó chỉ một con số hơi thấp hơn đầu trên của thang, và con số ấy còn giảm đi chút ít. Vậy nên trông như mọi chuyện đều ổn.

::: example ex:tim-tower (Tháp đầy đến đâu?)
*Những gì ta biết.* Dòng vào là 20 000 thùng mỗi ngày. Một thùng dầu là 0,159 m³. Lúc 9 giờ 51, chất lỏng cao 4,1 m. Ta coi như đến 12 giờ 59 không có gì đi ra.

*Dòng vào:*
$$ \dot V = \frac{\qty{20000}{} \times \qty{0.159}{m^3}}{\qty{24}{h}} = \qty{132.5}{m^3/h} . $$

*Tháp* có tiết diện $\frac{\pi}{4} \times (\qty{3.81}{m})^2 = \qty{11.4}{m^2}$. Vậy mực chất lỏng lên với tốc độ
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = \frac{\qty{132.5}{m^3/h}}{\qty{11.4}{m^2}} = \qty{11.6}{m/h} , $$
vì dòng ra bằng 0.

*Lúc 11 giờ 16,* sau 1,42 giờ, nó đứng ở $4{,}1 + 11{,}6 \times 1{,}42 = 20{,}6$ m. Đồng hồ đo mực chỉ 2,6 m.

*Lúc 12 giờ 59,* sau 3,13 giờ, 415 m³ đã đi vào, và phép tính cho $4{,}1 + 11{,}6 \times 3{,}13 = 40{,}4$ m.

*Có đúng không?* Cho lúc 11 giờ 16, bản báo cáo ghi 67 feet, tức là 20,4 m. Phép tính của ta lệch đi bằng một bàn tay. Cơ quan điều tra cũng làm phép tính ấy, với đủ số liệu của nhà máy. Họ thấy rằng lúc 13 giờ 13 chất lỏng đáng lẽ đứng ở khoảng 44 m, *nếu nó vẫn lạnh*. Ta được ít hơn, vì ta dừng sớm hơn 14 phút và lấy một dòng làm tròn cho cả buổi sáng.

*Còn nếu tin đồng hồ chỉ sai thì sao?* 4100 thùng mỗi ngày là 27 m³/h. Khi đó phép tính là $132{,}5 - 27 = 105{,}5$ m³/h, và mực chất lỏng vẫn lên 9 m mỗi giờ. Ngay cả với một con số sai, phép tính vẫn báo động.
:::

::: figure fig:tim-tower-of-2005 {fig=t1-10-tower-of-2005 width=1}
Độ cao của chất lỏng trong tháp. Đường thẳng là phép tính của chúng ta, các điểm lấy từ bản báo cáo, và hàng nằm ngang phía dưới là những gì đồng hồ chỉ.
:::

Hãy nhìn các điểm trong @fig:tim-tower-of-2005. Lúc đầu chúng nằm trên đường của ta. Về sau chúng nằm phía trên. Phép tính có sai không? Không. Sáng hôm ấy chất lỏng được đun nóng, mà chất lỏng ấm chiếm nhiều chỗ hơn chất lỏng lạnh. Số *kilôgam* đúng như phép tính của ta. Số *mét* thì nhiều hơn. Và đây là chi tiết bạn nên nhớ. Hơn một giờ chiều một chút, lần đầu tiên trong ngày, dòng ra lớn hơn dòng vào. Khối lượng trong tháp giảm, mà *mực chất lỏng vẫn lên*, vì chất lỏng ấm lên. Phép cân bằng đếm kilôgam, còn mực chất lỏng chỉ là một cách để nhìn thấy chúng.

Lúc 1 giờ 14 phút chiều, chất lỏng tràn qua đỉnh tháp vào các ống dẫn đi. Một phần thoát ra ngoài trời, một đám hơi hình thành trên mặt đất, và lúc 1 giờ 20 nó bắt lửa. Mười lăm người chết và 180 người bị thương.

::: figure fig:tim-tower-in-the-account {fig=t1-10-tower-in-the-account width=1}
Cái tháp vẽ thành hộp. Hai máy đo đứng trên đường bao, và cái ở đường ra chỉ sai. Phép tính bên cạnh chỉ là một dòng số học, và nó không có trên màn hình nào.
:::

Bản báo cáo nói gì về nguyên nhân? Nó dài hơn ba trăm trang và kể ra nhiều điều: một đồng hồ mà người ta biết là hỏng, một ống kính không ai nhìn qua được nữa, những người mệt mỏi, quá ít người, một cách xả hơi đã lỗi thời, và nhiều năm cắt giảm tiền cho nhà máy. Một trong các nguyên nhân thuộc về chương này. Dòng vào nằm trên một màn hình, dòng ra nằm trên một màn hình khác, và không màn hình nào có hiệu của chúng (@fig:tim-tower-in-the-account). Cơ quan điều tra đề nghị nhà máy sửa các màn hình để chúng hiển thị phép cân bằng vật chất cho các tháp chưng cất. Bản hướng dẫn khởi động không yêu cầu phép tính này, và chương trình đào tạo cũng không dạy.

Vậy đây là chỗ dùng của @eq:tim-content trong nhà máy: *một lượng chứa không ai nhìn thấy vẫn có thể biết được, nếu có người đếm ở đường bao*.

::: figure fig:tim-check-level {fig=t1-10-check-level width=1}
Câu hỏi tự kiểm tra. Phía trên là các dòng chảy của một cái bể trong một giờ. Trong ba lượng chứa ở dưới, cái nào ứng với chúng?
:::

::: check chk:tim-tower
1. Đường cong nào trong @fig:tim-check-level là đúng? Hãy trả lời bằng chỗ cắt nhau, đừng làm phép tính.
2. Ở một thị trấn, mỗi năm số người chuyển đi nhiều hơn năm trước. Một tờ báo viết: "Vậy thị trấn đang nhỏ lại." Còn thiếu điều gì?
3. Tháp có thêm một máy bơm thứ hai, nên mỗi giờ có 66 m³ ra khỏi tháp. Bây giờ mực chất lỏng lên nhanh đến đâu?
4. Hãy vẽ lượng chứa cho @fig:tim-draw-it-yourself.
:::

---
title: Đọc ngược một đường cong
source: content/T1-chemical-engineering-principles/10-balances-in-time/05-read-a-curve-backwards.md
source_hash: 50641d50
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ bạn biết các dòng chảy rồi vẽ lượng chứa. Người thám tử thì ngược lại. Chị chỉ có lượng chứa, một đường cong trên tờ giấy, và muốn biết cái gì đã chảy. Có làm được không?

## Độ dốc là một dòng chảy {#sec:tim-slope}

Hãy đọc @eq:tim-content từ phải sang trái. Độ dốc của lượng chứa *chính là* hiệu của các dòng. Vậy ai đã ghi lại một mực nước thì cũng đã ghi được một đồng hồ đo dòng chảy. Chỉ cần có một dòng mà bạn biết, chẳng hạn bằng 0.

::: figure fig:tim-slope-tells-the-flow {fig=t1-10-slope-tells-the-flow width=1}
Lượng nước trong một bể trên mái nhà suốt một ngày. Chỗ nào đường cong lao xuống là lúc mọi người tắm. Chỗ nào nó đi lên là lúc máy bơm chạy.
:::

Trong @fig:tim-slope-tells-the-flow, từ 7 đến 8 giờ bể mất 300 L. Máy bơm khi ấy tắt. Vậy trong giờ đó ngôi nhà đã dùng 300 L. Từ 13 đến 15 giờ bể thêm được 800 L, tức là mỗi giờ 400 L. Đó có phải là dòng của máy bơm không? Không. Đó là dòng của máy bơm *trừ* phần ngôi nhà dùng cùng lúc ấy. Bạn luôn chỉ được hiệu. Muốn biết một trong hai dòng, bạn cần biết thêm một điều khác.

::: example ex:tim-find-the-leak (Ngôi nhà uống nước ban đêm)
Từ một giờ đến năm giờ sáng, mọi người đều ngủ. Đồng hồ nước của ngôi nhà lúc cuối chỉ nhiều hơn lúc đầu 24 L. *Có gì không ổn không?*

*Dòng chảy:* $24/4 = 6$ L/h. Nó nhỏ. Đo bằng cốc thì đó là một tia mảnh: $6000/3600 = 1{,}7$ mL mỗi giây.

*Trong một ngày:* $6 \times 24 = 144$ L, nhiều hơn phần dùng của khối người.

*Trong một năm:* $0{,}144 \times 365 = 53$ m³. Đó là một căn phòng 20 m² đầy nước uống lên đến tận trần.

*Phép cân bằng nói gì?* Dòng đi vào nhà không bằng 0, vào lúc mà mọi dòng ta biết đều bằng 0. Vậy có một dòng ta không biết. Có thể là một bồn cầu rỉ nước, hay một cái ống dưới đất. Phép cân bằng không nói *ở đâu*. Nó nói *là có*.
:::

Các công ty nước tìm chỗ rò của cả con phố theo cách này. Ba giờ sáng, một thị trấn đáng lẽ gần như yên ắng.

::: figure fig:tim-find-the-leak {fig=t1-10-find-the-leak width=1}
Đồng hồ nước của một ngôi nhà trong một đêm. Ở ngôi nhà kín, đường này nằm ngang từ một giờ đến năm giờ.
:::

## Một đường cong đi đến chỗ đứng yên cho bạn biết hai điều {#sec:tim-two-things}

Lại lấy một căn phòng có người. Carbon dioxide tăng lên rồi đi đến chỗ dừng. Từ một đường cong như thế bạn đọc được hai con số, không phải chỉ một:

- *Thời gian lưu trung bình*, từ đường đi đến đó, hoặc từ đường trở về khi mọi người đã đi. Nó cho bạn biết dòng không khí ngoài trời: $\dot V = V/\tau$.
- *Chỗ dừng*, từ độ cao. Cùng với dòng không khí ngoài trời, nó cho bạn biết mọi người đã đưa vào bao nhiêu.

::: figure fig:tim-classroom {fig=t1-10-classroom width=1}
Mô hình của chúng tôi về một lớp học 180 m³ có 25 học sinh. Trước là đóng cửa sổ, sau là mở cửa sổ. Đường nét đứt cho thấy căn phòng đóng kín sẽ đi đến đâu.
:::

::: example ex:tim-classroom (Một tiết học đóng kín cửa sổ)
Hai mươi lăm học sinh cùng nhau thở ra 0,45 m³ carbon dioxide mỗi giờ, theo cùng số tròn như ở @ex:tim-room. Căn phòng có 180 m³. Khi đóng cửa sổ, mỗi giờ chỉ có 40 m³ không khí ngoài trời lọt vào qua các khe. *Trong một tiết học 45 phút, không khí xấu đi đến đâu?*

*Lúc đầu*, phần ra đi chưa đáng kể. Độ dốc là $0{,}45/180 = 0{,}0025$ trong một giờ. Tức là 2500 ppm mỗi giờ.

*Chỗ dừng:* $0{,}45/40 = 0{,}011$, tức là nhiều hơn ngoài trời khoảng 11 000 ppm. Còn thời gian lưu trung bình là $180/40 = 4{,}5$ h.

*Sau 45 phút*, căn phòng còn cách chỗ dừng rất xa:
$$ \qty{11250}{} \times \left(1 - \mathrm{e}^{-\qty{0.75}{}/\qty{4.5}{}}\right) = 1730 $$
ppm nhiều hơn ngoài trời, vậy là 2150 ppm. Tiết học kết thúc từ rất lâu trước khi đường cong kết thúc. Nếu dùng độ dốc lúc đầu, bạn sẽ được $0{,}75 \times 2500 = 1875$ ppm. Với một phép tính nhẩm thì không tệ.

*Rồi có người mở hết cửa sổ*, và mỗi giờ 900 m³ đi vào. Thời gian lưu trung bình là $180/900 = 0{,}2$ h, tức là 12 phút. Chỗ dừng mới chỉ cao hơn ngoài trời 500 ppm, dù cả lớp vẫn ngồi trong phòng.
:::

Vì sao người ta lại đo đúng carbon dioxide? Trong những căn phòng như vậy, nó còn thấp hơn nhiều so với mức làm hại bạn. Nhưng nó là một *máy đếm*. Chỗ nào carbon dioxide của hơi thở ở lại thì nhiều thứ khác của hơi thở cũng ở lại: nước, mùi và những giọt rất nhỏ có thể mang virus. Nó là chất màu trong cái bể của ta (@sec:tim-mean-time). Nó cho thấy trong phòng có bao nhiêu không khí cũ, và nó không tốn tiền, vì mọi người mang nó theo.

## Điều đường cong không nói được {#sec:tim-cannot-say}

Hai cái hộp có bên trong khác nhau vẫn có thể vẽ ra cùng một đường cong. Một căn phòng 50 m³ với 25 m³/h không khí ngoài trời và một căn phòng 200 m³ với 100 m³/h có cùng thời gian lưu trung bình. Đường trở về của hai phòng trông *y như nhau*. Từ đường cong bạn được một thương. Muốn có dòng chảy, bạn phải lấy thể tích từ chỗ khác, chẳng hạn từ cái thước dây.

Và hãy cẩn thận khi mình muốn thấy một đường cong ở chỗ chỉ có nhiễu. Ba điểm thì lúc nào cũng nằm trên một hàm $\mathrm{e}$ nào đó, ít nhiều là thế. Vậy hãy thử trên giấy logarit (@fig:tim-straight-on-log-paper), nhớ trừ giá trị ngoài trời trước, và hỏi xem còn điều gì có thể đã thay đổi: một cánh cửa, một cơn gió, một người quay lại. Trong @lab:tim-room bạn làm việc này với một văn phòng thật, và nó sẽ không để bạn xong việc dễ dàng.

::: figure fig:tim-check-backwards {fig=t1-10-check-backwards width=1}
Câu hỏi tự kiểm tra. Một phòng ngủ 30 m³ có hai người ngủ, trong hai đêm. Một đêm cửa sổ đóng, đêm kia cửa sổ hé mở. Đường cong nào là của đêm nào, và mỗi đêm có bao nhiêu không khí ngoài trời đi vào?
:::

::: check chk:tim-backwards
1. Trả lời câu hỏi của @fig:tim-check-backwards.
2. Một thùng hứng nước mưa có diện tích 0,30 m². Trong một trận mưa rào, mực nước lên 4 cm trong 10 phút. Dòng nước từ mái xuống là bao nhiêu?
3. Trong một căn phòng không có người, carbon dioxide giảm từ 1420 xuống 920 ppm trong một giờ. Ngoài trời là 420 ppm. Căn phòng có 70 m³. Mỗi giờ có bao nhiêu không khí ngoài trời đi vào?
4. Trong hình cái bể trên mái nhà, đường cong nằm ngang từ 9 đến 11 giờ. Điều này có chứng minh rằng không ai dùng nước không?
:::

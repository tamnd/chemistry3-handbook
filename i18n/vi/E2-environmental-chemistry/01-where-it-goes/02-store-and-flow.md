---
title: Lượng chứa và dòng
source: content/E2-environmental-chemistry/01-where-it-goes/02-store-and-flow.md
source_hash: 29f3b25f
translator: agent:vi-2026-12
reviewed_by: ""
---

## Bồn nước lúc nào cũng đầy một nửa {#sec:wdg-tap-and-drain}

Hãy mở vòi của một cái bồn tắm, và để hở lỗ thoát ở đáy. Chuyện gì xảy ra?

Lúc đầu nước dâng lên. Bồn gần như trống, trên lỗ thoát có ít nước, và ít nước chảy ra. Nước trong bồn càng cao thì càng đè mạnh, và chảy ra càng nhiều. Sau một thời gian, nước ra bằng nước vào. Từ đó mực nước đứng yên (@fig:wdg-tub).

::: figure fig:wdg-tub {fig=e2-01-tap-and-drain width=1}
Một cái bồn ở ba thời điểm. Vòi lúc nào cũng chảy như nhau. Mũi tên ở lỗ thoát lớn lên theo mực nước. Ở hình thứ ba, hai mũi tên rộng bằng nhau, và mực nước đứng yên. Hình vẽ.
:::

Mực nước đứng yên, nhưng nước thì không. Nếu bạn nhỏ một ít mực vào, chẳng bao lâu mực biến mất. Nước mới đã thế chỗ. Ta gọi đó là *trạng thái dừng*: lượng chứa giữ nguyên, vì vào bao nhiêu thì ra bấy nhiêu. Đây không phải là đứng im. Đây cũng không phải là cân bằng của Tập P2, nơi chẳng có gì đi xuyên qua cả. Rất dễ thử để thấy chỗ khác nhau. Hãy khoá vòi. Một lượng chứa ở cân bằng không bị ảnh hưởng gì, còn một lượng chứa ở trạng thái dừng thì bắt đầu giảm.

Cuốn sổ của một chiếc hộp viết vừa trong một dòng. Trong mỗi ngày, hay mỗi năm,

$$ \text{thay đổi của lượng chứa} = \text{nguồn} - \text{lượng mất đi}. $$ {#eq:wdg-store}

::: law law:wdg-store (Định luật của lượng chứa) {evidence=lab:wdg-wash-out lean="none: bảo toàn khối lượng, phát biểu cho một chiếc hộp"}
Lượng chứa của một chiếc hộp thay đổi đúng bằng hiệu của lượng đi vào và lượng mất đi. Nếu nguồn lớn hơn lượng mất đi thì lượng chứa tăng. Nếu nguồn nhỏ hơn thì lượng chứa giảm. Nếu hai bên bằng nhau thì lượng chứa giữ nguyên.
:::

Đây chẳng qua là sự bảo toàn vật chất, viết cho một chiếc hộp. Nghe đơn giản đến mức không đáng gọi là định luật. Nhưng hãy đọc lại lần nữa, và tìm chữ "nguồn" đứng cạnh chữ "tăng". Lượng chứa *không* tăng vì nguồn tăng. Lượng chứa tăng vì nguồn *lớn hơn lượng mất đi*. Cả chương này treo trên chỗ khác nhau ấy.

## Ở lại bao lâu? {#sec:wdg-residence-time}

Quay lại với giọt mưa. Trong không khí có 24 mm nước, và mỗi năm có khoảng 1000 mm rơi xuống. Một năm có 365 ngày, nên mỗi ngày trung bình có 2,7 mm rơi xuống. Với tốc độ này thì lượng chứa đủ cho bao nhiêu ngày? $24/2{,}7$, khoảng chín ngày.

Đó cũng là thời gian trung bình mà một phân tử ở trong không khí. Hãy nghĩ đến một phòng chờ. Có mười người ngồi. Mỗi phút một người bước vào, và một người được gọi. Mỗi người chờ bao lâu? Mười phút, tính trung bình, dù họ được gọi theo thứ tự nào. Nếu bác sĩ gọi ngẫu nhiên, có người chỉ chờ một phút và có người chờ bốn mươi phút. Trung bình vẫn là mười.

::: definition def:wdg-residence-time (Thời gian lưu) {lean="none: một định nghĩa"}
**Thời gian lưu** $\tau$ của một chất trong một chiếc hộp là lượng chứa chia cho dòng đi ra khỏi hộp. Ở trạng thái dừng, nguồn lớn bằng lượng mất đi, nên
$$ \tau = \frac{m}{S}, $$ {#eq:wdg-residence}
trong đó $m$ là lượng chứa và $S$ là nguồn. Đó là thời gian trung bình mà một phân tử ở trong hộp.
:::

Chữ cái này là chữ Hi Lạp *tau*. Nhiều bài báo gọi cùng thứ này là *thời gian sống*, nhất là khi chất bị phá huỷ ngay trong hộp.

::: example ex:wdg-rain (Từ số ngày ra độ sâu)
Hãy lật ngược câu hỏi. [[residence-time>|Thời gian lưu]] của nước trong không khí là 8,9 ngày [@vanderent2017], và mỗi năm có khoảng 1000 mm mưa. Trong không khí có bao nhiêu nước?

Trước hết hãy đoán: chín ngày là một phần bốn mươi của năm, vậy phải là một phần bốn mươi của một mét, tức 25 mm.

Phép tính: từ $\tau = m/S$ suy ra $m = S\tau$, và đó là
$$ m = \frac{1000\ \text{mm}}{365\ \text{d}} \times \qty{8.9}{}\ \text{d} = 24\ \text{mm}. $$

*Điều này có nghĩa là:* tất cả nước trong toàn bộ không khí chỉ sâu bằng bề ngang một ngón tay, thêm một chút. Một trận mưa rào 100 mm trong một ngày gấp bốn lần lượng nước đứng phía trên nơi ấy. Phần còn lại do gió mang tới.
:::

::: figure fig:wdg-water-in-the-air {fig=e2-01-water-in-the-air width=1}
Lượng chứa và dòng của nước trong không khí, trên cùng một thang. Bên trái: 24 mm, tất cả nước trong không khí trải thành một lớp trên mặt đất. Bên phải: 1000 mm, mưa của một năm. Tính từ thời gian lưu [@vanderent2017].
:::

*Trung bình chưa phải là toàn bộ câu chuyện.* Cùng nghiên cứu ấy thấy rằng một nửa số nước ở lại chưa đến khoảng năm ngày. Ít phân tử ở lại lâu, nhưng chính chúng kéo trung bình lên: năm phần trăm số nước ở lại hơn ba mươi ngày. Trên biển, thời gian này ngắn hơn trên đất liền khoảng hai ngày. Vậy giọt nước trên tay bạn đã ở trong không khí vài ngày nếu nó thuộc số đông, khoảng chín ngày nếu tính trung bình, và cả tháng nếu nó kém may. Làm sao người ta biết được chuyện ấy? Người ta không đi theo nước. Người ta lấy gió, mưa và hơi nước đã đo được, rồi để máy tính theo dõi số nước đã đánh dấu đi qua đó. Lượng chứa và mưa là đo được. Còn 8,9 ngày là tính ra.

Và đây là một điều còn đang tranh luận. Một nghiên cứu chỉ tìm ra bốn đến năm ngày cho cùng thời gian ấy. Van der Ent và Tuinenburg nói rằng như thế là quá ngắn, và họ chỉ ra chỗ khác nhau từ đâu mà có. Hai nhóm không bất đồng về mưa. Họ bất đồng về cách đi theo mưa.

## Từ nửa ngày đến nửa thế kỉ {#sec:wdg-five-times}

Có khái niệm ấy rồi, bạn có thể so sánh những thứ chẳng có gì chung khác (@fig:wdg-five-times).

::: figure fig:wdg-five-times {fig=e2-01-five-residence-times width=1}
Thời gian lưu trong không khí trên một thang luỹ thừa của mười. Mỗi bước sang phải là dài gấp mười lần. Muối biển, bụi và sulfate lấy từ mười sáu mô hình [@textor2006], nước [@vanderent2017], thuỷ ngân [@streets2017], methane từ phép tính của ta, CFC-11 [@wmo2022]. Tất cả đều được tính từ lượng chứa và dòng đã đo.
:::

| Chất trong không khí | Thời gian lưu | Đi đâu |
| --- | --- | --- |
| muối từ biển | khoảng nửa ngày | rơi xuống, hoặc theo mưa |
| sulfate và bụi | khoảng 4 ngày | theo mưa, hoặc rơi xuống |
| bồ hóng | khoảng 7 ngày | theo mưa, hoặc rơi xuống |
| nước | 8,9 ngày | mưa và tuyết |
| thuỷ ngân | khoảng 6 tháng | xuống đất và xuống biển |
| methane | khoảng 9 năm | phản ứng trong không khí |
| CFC-11, một khí từ tủ lạnh và xốp đời cũ | 52 năm | bị ánh sáng phá vỡ ở trên cao |

Hãy nhìn dọc xuống danh sách, và bạn thấy một quy luật. Cái gì tan trong nước hay dính vào giọt nước thì đi theo mưa, và mất trong vài ngày. Cái gì không tan thì phải chờ một phản ứng, và việc đó mất nhiều năm. Chương 2 cho bạn cách biết trước mình đang có loại chất nào.

Thời gian này cũng cho biết một chất đi được bao *xa*. Gió 10 mét mỗi giây mang chất ấy đi 430 km trong nửa ngày, và 6000 km trong một tuần. Quãng ấy rộng bằng cả một đại dương. Trong vài năm thì chất có ở khắp nơi. Vậy muối từ biển là chuyện của vùng ven biển, bồ hóng là chuyện giữa những láng giềng, còn CFC-11 là chuyện chung của tất cả các quốc gia.

::: check chk:wdg-stay
@fig:wdg-check-stay có hai chiếc hộp. Dòng đi qua hai hộp bằng nhau, còn lượng chứa thì khác nhau.

1. Trong hộp nào phân tử ở lại lâu hơn, và lâu hơn bao nhiêu lần?
2. Lượng chứa của hộp A tăng gấp đôi, và dòng của hộp cũng tăng gấp đôi. Thời gian lưu thế nào?
3. Một cái hồ chứa 3 triệu tấn nước, và một con sông mỗi năm mang 1 triệu tấn ra khỏi hồ. Một người bạn nói: "Sau ba năm thì nước cũ đã hết sạch." Bạn ấy nói có đúng không?
:::

::: figure fig:wdg-check-stay {fig=e2-01-check-stay width=1}
Dùng cho @chk:wdg-stay. Chiều cao của cột là lượng chứa, và mũi tên là dòng trong một ngày. Các con số là tự nghĩ ra.
:::

## Cuốn sổ của methane {#sec:wdg-methane-account}

Với nước thì hai con số dễ tìm. Còn một chất khí cùng lúc đến từ bò, đầm lầy, ruộng lúa, mỏ than và những đường ống rò rỉ thì sao?

::: figure fig:wdg-methane-account {fig=e2-01-methane-account width=1}
Cuốn sổ của methane trong không khí cho các năm 2010 đến 2019, bằng triệu tấn mỗi năm. Mũi tên đầu đặc là nguồn, mũi tên đầu rỗng là lối thoát. Trong ngoặc là kết quả thấp nhất và cao nhất của các nghiên cứu. Số liệu: Saunois và cộng sự [@saunois2025], CC BY 4.0; hình do chúng tôi vẽ.
:::

Cứ vài năm, một nhóm đông các nhà khoa học lại cộng những nguồn này lên [@saunois2025]. Họ làm hai lần. Cách thứ nhất là *từ dưới lên*. Họ đếm bò, ruộng và đường ống, rồi nhân mỗi thứ với lượng mà một đơn vị thải ra. Cách thứ hai là *từ trên xuống*. Họ lấy lượng methane đo được trong không khí ở nhiều nơi, rồi cùng với gió tính xem những nguồn nào giải thích được lượng ấy. Cho mười năm từ 2010 đến 2019, cách thứ hai cho 575 [553 đến 586] Tg mỗi năm là tổng của tất cả các nguồn. Hai số trong ngoặc là kết quả thấp nhất và cao nhất trong các nghiên cứu. Chúng không phải là một sai số có kèm xác suất.

::: example ex:wdg-methane (Methane ở lại bao lâu?)
Hãy lấy trung bình của mười năm 2010 đến 2019. Không khí chứa 1830 ppb, tức $1830 \times 2{,}75 = 5033$ Tg. Các lối thoát lấy đi 554 Tg mỗi năm.

Đoán: năm nghìn chia cho năm trăm là mười năm.

Phép tính: $\tau = 5033/554 = 9{,}1$ năm. Nếu bạn lấy nguồn 575 Tg thay cho lượng mất đi thì được 8,8 năm. Với lượng chứa năm 2025 và cũng nguồn ấy thì được $5324/575 = 9{,}3$ năm. Vì sao ba số khác nhau? Vì methane *không* ở trạng thái dừng. Nguồn lớn hơn lượng mất đi, và lượng chứa tăng. Khi đó bạn phải nói rõ mình đã chia cho dòng nào.

*Điều này có nghĩa là:* khoảng chín năm. Một phân tử mà con bò thải ra lúc bạn bắt đầu đi học có lẽ đã mất khi bạn học xong. Các mô hình tính phản ứng trong không khí cho 8,2 năm, trong khoảng từ 6,8 đến 9,7 [@saunois2025].
:::

Bây giờ hãy tự cộng sổ. Theo cách từ trên xuống, vào 575 và ra 554, chênh nhau 21 Tg mỗi năm. Mức tăng đo được của methane trong không khí là 20,9 Tg mỗi năm. Khớp. Bạn có nên ngạc nhiên không? Không, và đây là điều quan trọng. Các nghiên cứu từ trên xuống *bắt đầu* từ mức tăng đã đo. Sổ của họ phải khớp, vì được lập ra cho khớp.

Cuốn sổ từ dưới lên thì không bắt đầu từ mức tăng. Sổ ấy có 669 Tg của các nguồn và 633 Tg của các lối thoát, chênh nhau 36. Số này không quá xa 21, nếu bạn coi nó là hiệu của hai số lớn. Nhưng tổng các nguồn của sổ này lớn hơn tổng theo cách từ trên xuống 94 Tg. Bên nào đúng? Đó là chuyện của @sec:wdg-open-budget.

---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/04-plots/exercises.md
source_hash: bfc4a9b1
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn làm được cả 15 bài với bút chì, thước kẻ và máy tính bỏ túi, không bài nào cần mở máy tính. Các con số, công ty, bài báo và bạn bè đều được bịa ra cho những bài này, trừ oxygen trong @exr:plt-oxygen-two-ways.

## Những bước đầu tiên

::: exercise exr:plt-three-points {level=1 kind=computation}
Trục thời gian đi từ 0 đến 50 phút, giữa điểm ảnh 60 và điểm ảnh 460. Trục nồng độ đi từ 0 đến 0,40 mol/L, giữa điểm ảnh 320 và điểm ảnh 20.

(a) Ba số đo này nằm ở đâu: 0,30 mol/L ở phút 10; 0,20 mol/L ở phút 25; 0,05 mol/L ở phút 45?

(b) Một điểm ảnh là bao nhiêu phút, và là bao nhiêu nồng độ?

(c) Có một điểm cách mép trái 300 điểm ảnh và cách mép trên 245 điểm ảnh. Đó là số đo nào?
:::

::: exercise exr:plt-two-ranges {level=1 kind=computation}
Hãy chọn vạch chia bằng @alg:plt-ticks, nhiều nhất 8 vạch.

(a) Thể tích từ 3,2 mL đến 47 mL.

(b) Nồng độ từ 0,0012 mol/L đến 0,0068 mol/L. Bạn viết đơn vị nào ở trục để các con số ở vạch chia được ngắn?

(c) Áp suất không khí trong một ngày yên ả, từ 1013,2 hPa đến 1013,9 hPa.

(d) Một người bạn lấy bước 3 cho câu (a): 6, 9, 12 và cứ thế tiếp. Không có gì sai cả. Vì sao bạn vẫn khuyên đừng làm vậy?
:::

::: exercise exr:plt-name-the-bar {level=1 kind=computation views=true}
Mười hai chiếc cốc được rót đầy từ cùng một chai phẩm màu xanh. Độ hấp thụ của mỗi cốc được đo một lần. Trung bình là 0,150 và độ lệch chuẩn là 0,010.

(a) Hãy tính độ không đảm bảo của trung bình và khoảng tin cậy 95 phần trăm. Với mười hai số đo, hệ số là 2,20.

(b) Hãy vẽ hai trong số các cốc, đúng như bạn thấy chúng trên bàn. Một cốc cho 0,140, cốc kia cho 0,160. Bằng mắt, bạn có phân biệt được chúng không?

(c) Hãy vẽ một hộp nhỏ, cùng kích thước, lấy từ mỗi cốc trong hai cốc ấy, mỗi phân tử phẩm màu là một chấm. Hãy cho 14 chấm vào hộp của cốc nhạt hơn.

(d) Hãy vẽ trung bình thành một điểm, với thanh cho biết các *cốc* khác nhau bao nhiêu. Viết chú thích.

(e) Tuần sau sẽ có 48 cốc. Thanh nào trong ba thanh sẽ ngắn đi chừng một nửa?
:::

::: exercise exr:plt-axis-label {level=1 kind=context}
Bốn nhãn sau nằm ở trục của bốn đồ thị. Với mỗi nhãn, hãy nói người ta có thể hiểu lầm điều gì, rồi viết một nhãn tốt hơn.

(a) "Temp"

(b) "$c \times 10^{-3}$ (mol/L)", với các vạch chia 1, 2 và 3

(c) "tín hiệu", với các vạch chia 0,1; 0,2 và 0,3; thiết bị cho độ hấp thụ

(d) "log c", với các vạch chia −3, −2 và −1
:::

## Thêm một ý nữa

::: exercise exr:plt-inverse {level=2 kind=derivation}
Một bài báo từ năm 1985 có đồ thị, nhưng bảng số đã mất. Bạn quét trang ấy rồi bấm chuột vào hai đầu của mỗi trục. 0 s ở điểm ảnh 60 và 60 s ở điểm ảnh 460. Độ hấp thụ 0 ở điểm ảnh 320 và 0,25 ở điểm ảnh 20.

(a) Hãy giải @eq:plt-scale theo $v$, từng bước một. Chứng tỏ rằng kết quả lại là một thang đo, và nói bốn đầu của nó là gì.

(b) Bạn bấm vào một điểm ở điểm ảnh 333 tính từ bên trái và 155 tính từ trên xuống. Đó là số đo nào?

(c) Cú bấm của bạn có thể lệch một điểm ảnh theo mỗi hướng. Bạn viết được bao nhiêu chữ số của câu (b)?

(d) Trục của một đồ thị khác đi từ 0,001 đến 1 mol/L, và các vạch chia 0,001; 0,01; 0,1 và 1 cách đều nhau. Chuyện gì xảy ra nếu bạn dùng công thức của mình ở đó, cho một điểm ở giữa trục?

(e) Bài kiểm thử nào sẽ nhìn ra lỗi? Có người đã viết `(hi-lo)/(v-lo)` cho phần đường. Hãy nêu một điểm của trục mà ở đó quy tắc sai vẫn cho vị trí đúng, và một điểm mà ở đó thì không.
:::

::: exercise exr:plt-log-scale {level=2 kind=derivation}
Hãy nhìn trục trong @fig:plt-log. Nó đi từ 0,001 đến 1 mol/L, giữa điểm ảnh 60 và điểm ảnh 460.

(a) Hãy viết quy tắc đi từ nồng độ $c$ đến điểm ảnh $p$. Bắt đầu bằng phần đường, tính cho các logarit.

(b) 0,02 mol/L nằm ở đâu, và 0,04 mol/L nằm ở đâu?

(c) Hãy chứng tỏ rằng trên trục này, gấp hai lần thì ở đâu cũng dài như nhau. Dài bao nhiêu?

(d) Nồng độ nào ứng với điểm ảnh 400?

(e) Đi sang phải một điểm ảnh là nhân với một hệ số. Hệ số nào? Hãy so với một trục từ 0 đến 1 mol/L cũng có 400 điểm ảnh, ở chỗ 0,002 mol/L.
:::

::: exercise exr:plt-newspaper {level=2 kind=estimation}
Đồ thị trong @fig:plt-newspaper nằm trên một tờ báo bịa ra. Trong một lít nước sông có 24,1; 24,2; 24,5; 24,6; 24,8 và 24,9 mg nitrate.

(a) Hãy ước lượng từ bức hình, không dùng các con số, xem cột cuối cao gấp mấy lần cột đầu. Rồi tính điều ấy từ các con số.

(b) Từ năm 1995 đến năm 2023, nitrate tăng bao nhiêu phần trăm?

(c) Hãy tìm thêm ba lỗi của đồ thị này.

(d) Hãy vẽ vào vở đồ thị đúng như nó phải có.

(e) Hai cột đứng cho hai số $h$ và $l$, trong đó $h$ là số lớn hơn. Hãy chứng tỏ rằng cột cao dài gấp đôi cột kia khi trục bắt đầu ở $f = 2l - h$. Tính cái sàn ấy cho 102 và 100.
:::

::: figure fig:plt-newspaper {fig=f5-04-problem-newspaper width=0.95}
Dùng cho @exr:plt-newspaper. Một đồ thị bịa ra trên một tờ báo bịa ra.
:::

::: exercise exr:plt-points-or-bars {level=2 kind=context}
Cột, điểm, điểm có đường nối, hay không cần đồ thị? Hãy quyết định cho từng trường hợp, và nêu lí do trong một câu.

(a) Khối lượng phân đạm mà năm nước đã dùng năm ngoái.

(b) Bốn hiệu suất của một phản ứng với dung môi cũ và bốn hiệu suất với dung môi mới.

(c) Nhiệt độ của một phản ứng, máy đọc mỗi giây một lần trong một giờ.

(d) Độ tinh khiết của tám mẫu, mỗi mẫu trước và sau khi kết tinh thêm một lần.

(e) Khối lượng mol của nước, 18,015 g/mol.

(f) 2000 viên thuốc, mỗi viên cân một lần.
:::

::: exercise exr:plt-text-plot {level=2 kind=computation}
Hãy đọc chương trình `text` ở @sec:plt-text.

(a) Dòng có `math.Round` làm gì, và vì sao cần nó?

(b) Chương trình in ra gì với số đo 0,30? Và với số đo 0? Trong kết quả in ra có gì cảnh báo bạn không?

(c) Một tách trà nguội dần. Cứ 5 phút một lần, từ phút 0 đến phút 45, bạn đọc được 80, 70, 62, 56, 50, 46, 42, 40, 38 và 36 °C. Thang đo đi từ 20 °C ở cột 0 đến 80 °C ở cột 30. Hãy vẽ bằng tay đồ thị bằng chữ này, trên giấy kẻ ô.

(d) Vì không có nửa cột, một dấu sao có thể lệch bao nhiêu độ?

(e) Vì sao chúng tôi cho trục bắt đầu ở 20 °C mà không phải ở 0 °C? Ở đây làm vậy có được không?
:::

::: exercise exr:plt-rainbow-map {level=2 kind=context views=true}
Một giọt phẩm màu xanh rơi vào một khay nước lặng. Một phút sau, có người chụp ảnh từ trên xuống. Một chương trình đổi bức ảnh thành bản đồ nồng độ với màu cầu vồng, như trong @fig:plt-rainbow. Nồng độ cao nhất ở giữa.

(a) Hãy vẽ điều mắt bạn thấy trong khay.

(b) Hãy vẽ năm hộp nhỏ dọc theo một đường thẳng từ giữa ra mép, với 10, 8, 5, 2 và 0 chấm cho các phân tử phẩm màu. Có chỗ nào con số nhảy vọt không?

(c) Một người bạn nhìn bản đồ và nói: "Quanh giọt có một cái vòng, ở đó có chuyện gì đặc biệt xảy ra." Cái vòng ấy từ đâu ra? Nó ở phần nào của ngọn đồi trong @fig:plt-rainbow?

(d) Hãy cho mỗi hộp trong năm hộp một độ sáng giữa 90 và 30, thay đổi đều theo số chấm. Hộp nào sáng nhất?
:::

## Xa hơn một bước

::: exercise exr:plt-make-two-groups {level=3 kind=derivation}
Bạn sẽ tạo ra những nhóm số đo đều có trung bình 10 và độ lệch chuẩn 2.

(a) Bốn số đo: hai số là $10 - d$, hai số kia là $10 + d$. Bạn cần $d$ bằng bao nhiêu?

(b) Cho $x_1, x_2, \dots, x_N$ là một danh sách số bất kì, có trung bình $\bar{x}$ và độ lệch chuẩn $s$, không phải tất cả đều bằng nhau. Hãy lập những số mới $y_i = 10 + 2\,(x_i - \bar{x})/s$. Chứng tỏ rằng chúng có trung bình 10 và độ lệch chuẩn 2.

(c) Hãy làm điều ấy với danh sách 1, 2, 3, 10. Làm tròn đến hai chữ số thập phân.

(d) Hãy vẽ cả hai nhóm thành những vòng tròn xếp theo chiều cao, và bên cạnh là cái cột chung của cả hai.

(e) Vậy bạn biết gì về một nhóm, nếu bài báo chỉ cho trung bình và độ lệch chuẩn? Hãy nêu hai điều bạn không biết.
:::

::: exercise exr:plt-how-many-points {level=3 kind=estimation}
Đã mất cái gì? Một máy dò cho mười số đo mỗi giây trong 20 phút. Đồ thị của chúng rộng 100 mm và cao 70 mm. Một chấm có đường kính 1 mm.

(a) Có bao nhiêu số đo?

(b) Hãy ước lượng xem có bao nhiêu chấm nằm cạnh nhau được trong khung. Giả sử một đồ thị còn đọc được nếu các chấm phủ một phần mười khung. Đó là bao nhiêu chấm?

(c) Có bao nhiêu số đo rơi vào 1 mm của trục thời gian?

(d) Một người bạn cứ một trăm số đo thì chỉ vẽ một, "cho rõ". Một đỉnh trong các số đo kéo dài 2 giây. Khả năng có một chấm của bạn ấy rơi vào đỉnh là bao nhiêu?

(e) Đỉnh ấy rộng bao nhiêu trên giấy? Hãy đề xuất một cách vẽ mọi số đo sao cho người ta vẫn thấy một đỉnh hẹp.
:::

::: exercise exr:plt-oxygen-two-ways {level=3 kind=data}
Ở Mauna Loa, oxygen đã thay đổi −108,5 per meg vào năm 1991; −252,7 vào năm 2000 và −845,7 vào năm 2025, luôn so với cùng một bình không khí cũ [@scripps2026].

(a) Tổng cộng nó giảm bao nhiêu per meg? Đó là bao nhiêu phần trăm của lượng oxygen?

(b) Hãy vẽ nó trong một cửa sổ từ −900 đến 0, cao 300 điểm ảnh. Từ năm 1991 đến năm 2025, đường ấy xuống bao nhiêu điểm ảnh?

(c) Có người vẽ chính những dữ liệu ấy trên một trục cho *toàn bộ* oxygen, từ −1 000 000 (không còn gì) đến 0. Bây giờ đường ấy xuống bao nhiêu điểm ảnh?

(d) Có hai người hỏi bạn. Một người sợ rằng chẳng bao lâu nữa ta không còn gì để thở. Người kia muốn biết sự mất đi có nhanh lên không. Bạn đưa đồ thị nào cho ai? Có đồ thị nào trong hai cái là lời nói dối không?

(e) Hãy tính mức giảm mỗi năm trước và sau năm 2000, rồi trả lời người thứ hai bằng con số.
:::

::: exercise exr:plt-lightness {level=3 kind=computation}
Một màu cam có ba số 230, 159, 0, và một màu xanh lam có ba số 0, 114, 178.

(a) Hãy tính phần ánh sáng của 230 và của 159 bằng quy tắc trong đoạn mã ở @sec:plt-lightness. Rồi tính độ sáng của màu cam.

(b) Phần của 114 là 0,168 và của 178 là 0,445. Hãy tính độ sáng của màu xanh lam.

(c) Bạn có dùng được hai màu này cho hai đường cong trong một đồ thị không, nếu có người in nó ra màu xám? Trên giấy trắng, màu nào dễ thấy hơn?

(d) Một người bạn tìm màu xám bằng cách khác. Bạn ấy lấy trung bình của ba con số. Bạn ấy được gì với đỏ đầy đủ, xanh lục đầy đủ và xanh lam đầy đủ? Hãy so với độ sáng của chúng, 53, 88 và 32. Máy in của bạn ấy sẽ làm gì với một đồ thị có ba màu này?

(e) Hãy tìm một màu xám, có ba số bằng nhau, với độ sáng gần bằng 40 của màu đỏ sẫm. Thử 80, 94, 110 và 128, rồi nói số nào gần nhất.
:::

::: exercise exr:plt-polite-letter {level=3 kind=context}
Người ta nhờ bạn đánh giá một bài báo trước khi in. Bài có một hình với hai cột, "phương pháp cũ" và "phương pháp mới". Trục không có chữ nào, và nó bắt đầu ở 80. Các cột dừng ở 84 và 92, trên mỗi cột có một vạch nhỏ. Một cột màu đỏ, một cột màu xanh lục, và chú giải ở bên cạnh cho biết cột nào là cột nào. Chú thích viết: "Phương pháp mới tốt hơn nhiều ($p < 0{,}05$)." Trong bài, bạn đọc thấy mỗi phương pháp được dùng ba lần.

(a) Hãy liệt kê những gì thiếu hoặc sai. Những điểm nào có thể làm đổi kết luận, và những điểm nào chỉ là chuyện dễ đọc hay khó đọc?

(b) Hãy nói hình ấy nên trông thế nào. Trên trang sẽ có bao nhiêu dấu?

(c) Hãy viết một lá thư cho các tác giả, nhiều nhất tám câu. Nói bạn yêu cầu điều gì và vì sao. Không ai bị thư ấy làm tổn thương, và cũng không ai có thể hiểu lầm nó.

(d) Hãy đọc lại lá thư như thể chính bạn đã làm hình ấy vào một buổi tối muộn. Đổi một câu.
:::

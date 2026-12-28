---
title: Chỗ xấu nhất
source: content/E2-environmental-chemistry/08-oxygen-nutrients-and-dead-rivers/03-the-worst-place.md
source_hash: bcd251b7
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một đường ống và một con sông {#sec:bod-pipe}

Một thị trấn có một đường ống, và đường ống ấy đổ ra sông. Chỉ một bước dưới đường ống, con sông trông thế nào?

Trước khi nói được điều gì xảy ra xuôi dòng, ta cần biết nước ở điểm bắt đầu. Hai dòng nước gặp nhau, và mỗi dòng mang theo tải lượng của mình. Tải lượng là lưu lượng nhân với nồng độ, như trong Chương 1. Hỗn hợp có tổng các tải lượng nằm trong tổng lượng nước.

::: example ex:bod-pipe (Nước thải gặp sông)
Một đường ống mỗi giây mang đến 1 m³ nước thải, có nhu cầu oxygen 200 mg/L. Con sông mỗi giây mang đến 20 m³, với 2 mg/L. Nhu cầu của hỗn hợp là bao nhiêu?

Trước hết hãy đoán: con sông lớn gấp hai mươi lần, vậy 200 thành khoảng 10.

Phép tính. 1 mg/L là 1 g trong một mét khối. Đường ống mang đến $1 \times 200 = 200$ g/s, và con sông mang đến $20 \times 2 = 40$ g/s. Cộng lại là 240 g/s trong 21 m³/s, và $240/21 = 11{,}4$ mg/L.

*Điều này có nghĩa là:* hỗn hợp đòi 11,4 mg/L, còn nước sạch ở 20 °C chứa 9,1 mg/L. Con sông *nợ* nhiều oxygen hơn số nó có. Nếu không có oxygen mới đi vào, cuối cùng nó sẽ không còn chút nào. Nó sống được vì không khí cho vay.
:::

Ngay ở đường ống, oxygen vẫn còn tốt. Các vi sinh vật vừa mới gặp thức ăn của chúng. Chúng cần nhiều ngày để ăn hết, và trong những ngày ấy nước cứ chảy tiếp.

## Hai bàn tay trên một mực nước {#sec:bod-two-hands}

Bây giờ hãy ngồi vào một chiếc thuyền trôi theo dòng nước. Quanh bạn lúc nào cũng là cùng một khối nước, và bạn mang theo máy đo. Hai bàn tay tác động lên mực oxygen (@fig:bod-two-hands).

Bàn tay thứ nhất *lấy*. Các vi sinh vật dùng oxygen nhanh bằng chất thải phân huỷ. Càng nhiều chất thải, mỗi ngày chúng lấy càng nhiều: $k_\mathrm{d}L$.

Bàn tay thứ hai *cho*. Không khí đưa oxygen vào qua mặt nước. Bao nhiêu? Điều đó tuỳ vào phần còn thiếu. Nước đã bão hoà thì không nhận gì. Nước càng cạn oxygen thì càng nhiều đi vào. Ta hãy gọi phần còn thiếu là *độ thiếu hụt*, $D$. Đó là độ bão hoà trừ đi lượng đang có. Khi ấy mỗi ngày không khí cho $k_\mathrm{r}D$.

::: figure fig:bod-two-hands {fig=e2-08-two-hands-on-one-level width=1}
Mực nước là lượng oxygen trong nước. Vòi ở trên cho nhiều hơn khi mực thấp. Lỗ thoát ở dưới lấy ít hơn khi chất thải ít đi. Nét đứt là độ bão hoà. Hình vẽ.
:::

Cả $k_\mathrm{d}$ và $k_\mathrm{r}$ đều là phần mất hay phần bù trong mỗi ngày. Số thứ nhất thuộc về chất thải và độ ấm. Số thứ hai thuộc về con sông: một con suối nông nhảy qua những hòn đá có $k_\mathrm{r}$ lớn, còn một con sông sâu và chậm có $k_\mathrm{r}$ nhỏ.

Hai bàn tay kéo độ thiếu hụt về hai phía ngược nhau:

$$ \text{thay đổi của } D \text{ trong một ngày} = k_\mathrm{d}L - k_\mathrm{r}D. $$ {#eq:bod-balance}

Hãy đọc nó một lần bằng lời. Phần thiếu tăng thêm bằng lượng vi sinh vật lấy, và giảm đi bằng lượng không khí cho. Năm 1925, hai người viết dòng này cho sông Ohio, H. W. Streeter và Earle B. Phelps [@streeterphelps1925]. Họ đã đo con sông ở dưới Cincinnati và muốn biết các thị trấn làm gì với nó. Mọi điều còn lại trong mục này đều nằm trong một dòng ấy.

## Đi xuôi dòng sông từng nửa ngày {#sec:bod-walk}

Bạn không cần toán học mới để đi theo dòng nước. Bạn cần một cây bút chì và những bước nhỏ. Hãy lấy một con sông có nhu cầu $L_0 = 20$ mg/L dưới đường ống và độ thiếu hụt ban đầu 1 mg/L, với $k_\mathrm{d} = 0{,}3$ và $k_\mathrm{r} = 0{,}6$ mỗi ngày. Các con số này do chúng tôi tự nghĩ ra, và chúng cỡ như những số mà Streeter và Phelps đã dùng. Mỗi bước là nửa ngày.

Trong nửa ngày đầu, vi sinh vật lấy $0{,}5 \times 0{,}3 \times 20 = 3{,}0$ mg/L. Không khí cho $0{,}5 \times 0{,}6 \times 1 = 0{,}3$ mg/L. Vậy độ thiếu hụt đi từ 1 đến 3,7, và nhu cầu từ 20 đến 17. Rồi lại làm như thế với các con số mới.

| Ngày | Nhu cầu $L$ | Lấy trong nửa ngày tới | Cho trong nửa ngày tới | Độ thiếu hụt $D$ | Oxygen còn lại |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 20,0 | 3,0 | 0,3 | 1,0 | 8,1 |
| 0,5 | 17,0 | 2,6 | 1,1 | 3,7 | 5,4 |
| 1 | 14,5 | 2,2 | 1,5 | 5,1 | 4,0 |
| 1,5 | 12,3 | 1,8 | 1,7 | 5,8 | 3,3 |
| 2 | 10,4 | 1,6 | 1,8 | 5,9 | 3,2 |
| 2,5 | 8,9 | 1,3 | 1,7 | 5,7 | 3,4 |
| 3 | 7,5 | 1,1 | 1,6 | 5,3 | 3,8 |
| 4 | 5,4 | 0,8 | 1,3 | 4,3 | 4,7 |
| 6 | 2,8 | 0,4 | 0,8 | 2,6 | 6,5 |

Mọi con số tính bằng mg/L, và cột cuối là cho 20 °C. Giữa các hàng cuối có bỏ bớt vài bước.

Hãy nhìn cột thứ ba và cột thứ tư. Lúc đầu lấy nhiều mà cho ít, và oxygen giảm. Sau một ngày rưỡi, hai số gần bằng nhau. Sau hai ngày, không khí cho nhiều hơn lượng vi sinh vật lấy, và con sông hồi phục. Ở chỗ ấy không có chuyện gì xảy ra. Không có đường ống nào, cũng không có thị trấn nào. Đó chỉ là chỗ mà hai bàn tay mạnh bằng nhau.

Bước nửa ngày là bước thô. Trong một bước, cả hai bàn tay đều thay đổi, mà bảng thì không nhìn thấy. Với những bước mịn dần, bạn đến được một công thức:

::: law law:bod-sag (Đường cong suy giảm oxygen) {lean="none: nghiệm của một phương trình vi phân, ở đây được kiểm tra bằng cách đi từng bước"}
Trong một con sông chảy đều sau một đường ống duy nhất, độ thiếu hụt sau thời gian $t$ là
$$ D = \frac{k_\mathrm{d}L_0}{k_\mathrm{r}-k_\mathrm{d}}\left(\mathrm{e}^{-k_\mathrm{d}t} - \mathrm{e}^{-k_\mathrm{r}t}\right) + D_0\,\mathrm{e}^{-k_\mathrm{r}t}. $$ {#eq:bod-sag}
Nếu $k_\mathrm{r}D_0 < k_\mathrm{d}L_0$, oxygen lúc đầu giảm rồi sau đó tăng, và có một điểm thấp nhất. Nếu không, oxygen tăng ngay từ đầu.
:::

Đồ thị này gọi là [[oxygen-sag>|đường cong suy giảm oxygen]]. **Đường cong suy giảm oxygen** là chỗ võng xuống của oxygen trong một con sông bên dưới một nguồn chất thải. Công thức có hai phần. Dấu ngoặc là việc chất thải làm: có một thứ lớn lên vì chất thải phân huỷ, và không khí lấy nó đi. Đây là cái bồn thứ hai trong chuỗi bồn của Chương 1 (@sec:wdg-two-tubs). Phần cuối là phần thiếu mà con sông đã có từ trước, và không khí bù lại phần ấy.

::: figure fig:bod-sag {fig=e2-08-sag width=1}
Đường cong suy giảm của con sông trong bảng. Đường liền: oxygen theo công thức. Đường đứt: nhu cầu oxygen còn lại. Các vòng tròn: cách đi từng bước nửa ngày. Cách đi thô làm phần thiếu lớn quá đến 0,8 mg/L. Tính ra.
:::

*Khi nào nó đúng?* Công thức chỉ biết một đường ống, một tốc độ chảy và một nhiệt độ. Nó không biết ánh sáng, cũng không biết bùn dưới đáy. Nó cũng không biết rằng oxygen không thể nhỏ hơn 0. Nếu $D$ tính ra lớn hơn độ bão hoà thì công thức đã rời khỏi thế giới thật. Khi ấy có một đoạn sông không còn oxygen, và những vi sinh vật khác làm tiếp mà không cần oxygen. Chúng dùng gì thay vào đó thì E6, Chương 5 kể.

## Chỗ xấu nhất {#sec:bod-lowest}

Điểm thấp nhất ở đâu? Ở chỗ phần thiếu không tăng nữa mà cũng chưa giảm. Ở đó hai bàn tay bằng nhau:

$$ k_\mathrm{d}L = k_\mathrm{r}D. $$ {#eq:bod-equal}

Streeter và Phelps tả nó bằng những lời gần như thế. Đồ thị có một điểm thấp nhất rõ rệt, nơi hai tốc độ bằng nhau trong một khoảnh khắc. Nếu bạn đặt @eq:bod-decay và @eq:bod-sag vào dòng này rồi giải, bạn được thời gian:

$$ t_\mathrm{low} = \frac{1}{k_\mathrm{r}-k_\mathrm{d}}\,\ln\!\left[\frac{k_\mathrm{r}}{k_\mathrm{d}}\left(1 - \frac{D_0\,(k_\mathrm{r}-k_\mathrm{d})}{k_\mathrm{d}L_0}\right)\right]. $$ {#eq:bod-lowest}

Chữ "low" là "thấp nhất". Một bài tập ở cuối chương dẫn bạn qua các bước (@exr:bod-lowest-time).

::: example ex:bod-sag (Hai ngày dưới thị trấn)
Hãy lấy con sông trong bảng: $L_0 = 20$, $D_0 = 1$ mg/L, $k_\mathrm{d} = 0{,}3$ và $k_\mathrm{r} = 0{,}6$ mỗi ngày. Khi nào oxygen thấp nhất, và ở 20 °C còn lại bao nhiêu?

Trước hết hãy đoán: bảng nói khoảng hai ngày, và khoảng 3 mg/L.

Phép tính. Dấu ngoặc bên trong là $1 - 1 \times 0{,}3/(0{,}3 \times 20) = 0{,}95$. Vậy $t_\mathrm{low} = \ln(2 \times 0{,}95)/0{,}3 = 0{,}642/0{,}3 = 2{,}1$ ngày. Nhu cầu còn lại là $20\,\mathrm{e}^{-0{,}3 \times 2{,}14} = 10{,}5$ mg/L. Theo @eq:bod-equal, độ thiếu hụt là $0{,}3 \times 10{,}5/0{,}6 = 5{,}3$ mg/L. Còn lại $9{,}1 - 5{,}3 = 3{,}8$ mg/L.

*Điều này có nghĩa là:* chỗ xấu nhất cách đường ống hai ngày. Nếu con sông chảy nửa mét trong một giây thì đó là 92 km. Và gần một nửa chất thải đã mất khi nước ở lúc xấu nhất. Những người đứng ở đó thấy một con sông bệnh mà không thấy lí do.
:::

::: figure fig:bod-river {fig=e2-08-river-with-the-curve width=1}
Vẫn đồ thị ấy, đặt trên con sông. Thị trấn có đường ống ở bên trái, còn lũ cá gặp chuyện ở một thị trấn khác. Các khoảng cách là cho một con sông chảy nửa mét trong một giây. Hình vẽ với một đường tính ra.
:::

Vậy đáp án cho câu hỏi ở trang đầu là đáp án thứ ba. Nếu bạn đã vẽ điểm thấp nhất ở đường ống thì nhiều người cũng nghĩ như bạn. Ta sẽ trở lại chuyện này trong mục về những ý hay hiểu nhầm (@sec:bod-wrong-ideas).

Sông Ohio đã ra sao? Từ tháng 6 đến giữa tháng 10 năm 1914, nước ở dưới Cincinnati trung bình có 5,7 phần triệu oxygen, tức là khoảng 5,7 mg/L. Đó là 68 phần trăm của độ bão hoà. Hai tác giả tính rằng gần ba phần tư lượng oxygen mà con sông cần đã đến từ không khí trên đường đi, và chỉ một phần tư có trong nước từ đầu [@streeterphelps1925]. Con sông không phải là một cái bể chỉ có đồ dự trữ. Nó là một cái bể có vòi nước.

Và đây là một đường cong suy giảm mà không ai gây ra bằng đường ống. Tháng 8 năm 2022, một cơn dông trút mưa xuống một khu rừng đang cháy bên sông Klamath ở California. Bùn từ các sườn núi cháy trôi xuống nước. Ở một trạm cách đó 71 km dưới hạ lưu, oxygen giảm xuống 0 trong 5 giờ, và ở dưới 5 mg/L hơn 16 giờ. Ở trạm kế tiếp, xa thêm 115 km, oxygen chỉ giảm từ 7,4 xuống 6,7 mg/L [@curtis2025]. Trên đường đi, nước sạch từ các nhánh sông đã chảy vào, và cả oxygen mới từ không khí. Người ta thấy cá chết dọc theo 95 km. Vi sinh vật gặp thức ăn thì ăn, chúng không hỏi thức ăn từ đâu đến.

## Thay đổi con sông {#sec:bod-change}

Bây giờ hãy thử nghịch với nó. Thay đổi nào giúp con sông nhiều nhất: một nửa chất thải, một con sông chảy nhanh hơn, hay một mùa hè mát hơn?

::: figure fig:bod-set {fig=e2-08-four-rivers width=1 interactive=set-the-river}
Trên web, bạn đặt nhu cầu dưới đường ống, lượng oxygen mới từ không khí và nhiệt độ. Đường oxygen và điểm thấp nhất của nó thay đổi theo. Trên giấy in, bạn thấy bốn con sông: con sông của @fig:bod-sag, và vẫn con sông ấy với mỗi lần một thay đổi. Các chấm là những điểm thấp nhất. Tính ra; độ ấm làm thay đổi lượng oxygen mới thế nào là giả định của chúng tôi.
:::

Vài kết quả, luôn với $D_0 = 1$ mg/L:

| Thay đổi điều gì | Thấp nhất sau | Oxygen còn lại |
| --- | ---: | ---: |
| không gì cả | 2,1 ngày | 3,8 mg/L |
| một nửa chất thải, $L_0 = 10$ | 2,0 ngày | 6,3 mg/L |
| chất thải nhiều hơn một nửa nữa, $L_0 = 30$ | 2,2 ngày | 1,3 mg/L |
| oxygen mới gấp đôi, $k_\mathrm{r} = 1{,}2$ | 1,4 ngày | 5,8 mg/L |
| một mùa hè nóng, 25 °C | 1,8 ngày | 2,6 mg/L |
| một mùa thu mát, 10 °C | 3,0 ngày | 6,7 mg/L |

Hãy đọc lại hai hàng đầu một lần nữa. Một nửa chất thải *không* để lại cho bạn gấp đôi oxygen. Nó làm độ thiếu hụt do chất thải còn một nửa. Vì thế người ta tính với độ thiếu hụt chứ không tính với oxygen.

*Độ ấm trong bảng này.* Ba thứ thay đổi theo nó: độ bão hoà, sự phân huỷ và lượng oxygen mới. Với sự phân huỷ, chúng tôi lấy nhanh hơn 4,7 phần trăm cho mỗi độ, theo bản báo cáo năm 1925. Với oxygen mới, chúng tôi giả định 2,4 phần trăm cho mỗi độ. Con số này là giả định của chúng tôi.

Còn một cách thua thứ hai, và đó là thời tiết. Trong một mùa hè khô hạn, con sông có ít nước hơn, còn đường ống vẫn mang bấy nhiêu chất thải như trước. Vẫn lượng chất thải ấy gặp ít nước hơn, và $L_0$ tăng. Nước cạn, nước ấm và những đêm dài lặng gió cùng đến trong một tuần của năm. Phải xây nhà máy xử lí nước cho tuần lễ ấy, chứ không phải cho trung bình của cả năm.

## Thị trấn thứ hai {#sec:bod-second-town}

Hai ngày dưới thị trấn thứ nhất có một thị trấn thứ hai, và nó cũng có một đường ống. Mỗi thị trấn mang đến cho con sông một nhu cầu 10 mg/L. Nếu đứng một mình, thị trấn nào cũng vô hại.

::: figure fig:bod-two-pipes {fig=e2-08-two-pipes width=1}
Hai thị trấn bên một con sông. Đường liền: cả hai đường ống. Đường đứt: chỉ thị trấn thứ nhất. Đường ống thứ hai ở 2 ngày, đúng chỗ con sông vừa thấp nhất lần đầu. Với $D_0 = 1$ mg/L và 20 °C. Tính ra; con sông là tự nghĩ ra.
:::

Sau đường ống thứ nhất, oxygen giảm xuống 6,3 mg/L. Chất thải thứ hai chảy vào khi con sông chưa kịp hồi phục, và 3,7 ngày sau đường ống thứ nhất chỉ còn 4,4 mg/L (@fig:bod-two-pipes). Lỗi của ai?

Công thức cho một câu trả lời mà một toà án có thể dùng. Trong đó không có tích của hai tải lượng, nên các độ thiếu hụt cộng lại với nhau. Ở chỗ xấu nhất, độ thiếu hụt là 4,7 mg/L. Trong đó 2,2 đến từ thị trấn thứ nhất, 2,4 từ thị trấn thứ hai, và 0,1 còn lại từ phần mà con sông vốn đã thiếu. Thị trấn nào cũng có thể nói với lương tâm yên ổn: "Dưới đường ống của *chúng tôi*, nước vẫn tốt." Cả hai đều đúng, còn cá thì chết ở giữa họ. Một con sông cần một cuốn sổ chung cho mọi thị trấn của nó. Uỷ ban mà bạn sẽ gặp trong @sec:bod-river-back ra đời vì việc này.

::: check chk:bod-sag
@fig:bod-check-sag cho thấy oxygen bên dưới cùng một đường ống trong hai con sông, 1 và 2.

1. Con sông nào có $k_\mathrm{r}$ lớn hơn?
2. Con sông nào sâu và chậm, con sông nào nông và đầy đá?
3. Một người bạn nói: "Trong sông 1, chất thải phân huỷ nhanh hơn." Mà $k_\mathrm{d}$ ở cả hai như nhau. Bạn ấy đã nhầm cái gì với cái gì?
:::

::: figure fig:bod-check-sag {fig=e2-08-check-sag width=1}
Dùng cho @chk:bod-sag. Cả hai con sông nhận cùng lượng chất thải. Tính ra cho hai con sông tự nghĩ ra.
:::

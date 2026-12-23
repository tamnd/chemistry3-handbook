---
title: Khi hai vật dừng lại
source: content/P3-chemical-thermodynamics/01-what-a-thermometer-tells/01-when-two-bodies-stop.md
source_hash: 59793ea6
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba đồ vật và một bàn tay thì quá nhiều cho bước đầu. Hãy lấy hai phần nước. Một chiếc cốc kim loại mỏng chứa 100 g nước ở 50 °C. Cốc đứng trong một hộp xốp, và quanh nó là 200 g nước ở 20 °C. Kim loại cho nhiệt đi qua nhưng không cho nước đi qua. Lớp xốp ngăn cách với căn phòng. Chuyện gì xảy ra?

Bạn biết rồi. Nước ấm nguội đi, và nước lạnh ấm lên. @fig:zer-blocks-share-heat cho thấy cả hai nhiệt độ. Lúc đầu chúng thay đổi nhanh, rồi chậm dần, và sau đó không còn gì thay đổi nữa.

::: figure fig:zer-blocks-share-heat {fig=p3-01-blocks-share-heat width=1 interactive=blocks-share-heat}
Hai phần nước có một vách mỏng ở giữa. Các đường cong lấy từ một mô hình, trong đó dòng nhiệt tỉ lệ với hiệu của hai nhiệt độ. Mất bao nhiêu phút là tuỳ vách ngăn, và vách ngăn của chúng tôi chỉ là phỏng đoán. Điểm cuối thì không phụ thuộc vào vách ngăn.
:::

::: example ex:zer-mix-two-waters (Nơi hai phần nước gặp nhau)
*Hệ.* Cả hai phần nước gộp lại. Không có nhiệt đi qua lớp xốp.

*Tính sổ.* Nước ấm cho bao nhiêu, nước lạnh nhận bấy nhiêu. Gọi nhiệt độ cuối là $t$. Mỗi gam nước cần $c = \qty{4.18}{J/(g.K)}$ cho mỗi kelvin.
$$ \qty{100}{g} \times c \times (\qty{50}{°C} - t) = \qty{200}{g} \times c \times (t - \qty{20}{°C}) $$

*Kết quả.* Thừa số $c$ có ở cả hai vế nên bị triệt tiêu. Vậy $5000 - 100t = 200t - 4000$, và $t = \qty{30}{°C}$.

*Nhìn lại.* Nước ấm giảm 20 độ còn nước lạnh chỉ tăng 10 độ, vì nước lạnh nhiều gấp đôi. Hai lượng nhiệt cho và nhận bằng nhau: $100 \times 4{,}18 \times 20 = 200 \times 4{,}18 \times 10 = \qty{8360}{J}$.
:::

Điểm cuối không nằm chính giữa 20 và 50. Nhiều người thoạt đầu nói 35 °C, và nếu hai khối lượng bằng nhau thì họ đúng.

## Lúc cuối, cái gì bằng nhau? {#sec:zer-what-is-equal}

Bây giờ hãy nhìn hai phần nước khi chúng đã dừng lại. @fig:zer-what-is-equal đặt chúng cạnh nhau. Khối lượng khác nhau, và thể tích cũng vậy. Bên lạnh đã nhận 8,36 kJ, còn bên ấm đã cho đi đúng chừng ấy. Thế mà phần lớn hơn vẫn chứa nhiều hơn. Muốn đưa nó từ 0 °C lên 30 °C, ta cần 25 kJ, còn với phần nhỏ hơn thì cần 12,5 kJ. Vậy hai phần nước dừng lại không phải vì đã chia đều năng lượng. Chúng có chia đều đâu.

Cái bằng nhau là cái bạn đọc trên nhiệt kế. Ta nói theo chiều ngược lại. Khi hai vật được nối bằng một vách cho nhiệt đi qua, và ở cả hai không còn gì thay đổi, thì chúng có một điểm chung. Ta *gọi* điểm chung ấy là nhiệt độ của chúng.

::: figure fig:zer-what-is-equal {fig=p3-01-what-is-equal width=0.96}
Hai phần nước lúc cuối. Trong tất cả các đại lượng ta có thể viết ra, chỉ một đại lượng có cùng giá trị ở hai bên.
:::

::: definition def:zer-thermal-equilibrium (Cân bằng nhiệt) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hai vật ở trạng thái **cân bằng nhiệt** với nhau nếu một vách cho nhiệt đi qua nối chúng lại, và không đại lượng nào của vật này thay đổi vì vật kia, dù bạn chờ bao lâu.
:::

Chỉ cần một vách ngăn là đủ. Không có chất nào đi qua, và không có gì đẩy nhau. Hai vật chạm nhau thì được nối ở chính chỗ chạm. Nếu muốn biết hai vật ở hai ngôi nhà khác nhau có cân bằng nhiệt với nhau không, bạn phải đem chúng lại gần nhau, hoặc hình dung là mình làm thế.

"Không có gì thay đổi" là điều ta thấy từ bên ngoài. Bên trong thì mọi thứ không bao giờ ngừng. Nguyên tử ở hai bên vách rung, chúng va vào nhau và va vào các nguyên tử của vách. Mỗi giây, năng lượng đi từ trái sang phải thành nhiều phần nhỏ, và cũng đi từ phải sang trái. Khi hai nhiệt độ khác nhau, chiều này chở nhiều hơn chiều kia. Khi hai nhiệt độ bằng nhau, hai chiều chở như nhau. Vậy cân bằng nhiệt nghĩa là *tính gộp lại thì không có dòng nào*, chứ không phải là mọi thứ đứng yên. Hãy nhớ điều này cho đến Chương 12, nơi một phản ứng cũng làm như thế.

## Bàn tay cảm thấy gì {#sec:zer-hand}

Ta trở lại căn bếp. Thìa thép, thìa gỗ và tờ giấy đã nằm trên cùng một chiếc bàn suốt mười tiếng. Thứ nào cũng chạm vào không khí và mặt bàn, nên thứ nào cũng đã cân bằng nhiệt với căn phòng, và cả ba đều ở 20 °C. (Có hai ngoại lệ: đồ ướt thì tự làm mình lạnh đi, còn đồ nằm dưới nắng thì nhận nhiệt từ mặt trời. @exr:zer-body-in-a-room hỏi phải chờ bao lâu.)

Tay bạn thì không cân bằng với chúng. Da tay ở khoảng 32 °C, và máu giữ cho nó ấm. @fig:zer-three-views-warm-hand cho thấy bàn tay đặt trên thép. Nhiệt chảy từ da vào thìa, vì da nóng hơn.

::: figure fig:zer-three-views-warm-hand {fig=p3-01-three-views-warm-hand width=1}
Cùng một lúc theo ba cách nhìn: bạn thấy gì, các nguyên tử làm gì, và kí hiệu nói gì. Các nguyên tử của da rung mạnh hơn. Trong hình, vạch dài hơn nghĩa là chuyển động mạnh hơn, và các kích thước không theo tỉ lệ.
:::

Da báo cho não biết *da* đang ấm đến đâu. Vậy ta phải hỏi chuyện gì xảy ra với da. Khi da chạm vào một thứ lạnh hơn, hai bề mặt nhanh chóng có chung một nhiệt độ, nằm đâu đó giữa hai nhiệt độ ban đầu. Chính xác là ở đâu? Điều đó tuỳ vào mỗi bên đưa nhiệt đến bề mặt, hoặc lấy nhiệt đi khỏi đó, giỏi đến mức nào.

Một vật liệu làm việc này giỏi nhờ ba lẽ. Nó dẫn nhiệt tốt. Nó có khối lượng riêng lớn. Và nó cần nhiều nhiệt cho mỗi kelvin. Nhân ba số ấy với nhau rồi lấy căn, bạn được một con số cho vật liệu. Tên của nó là [hệ số thấm nhiệt]{.idx} (tiếng Anh là "thermal effusivity"). Ở đây ta gọi nó là hệ số chạm $\beta$.

::: model mod:zer-touch (Hai vật chạm nhau)
Hai vật dày có nhiệt độ $T_1$ và $T_2$ chạm vào nhau. Khi ấy, ngay từ lúc đầu, chỗ chạm có nhiệt độ
$$ T_\mathrm{touch} = \frac{\beta_1 T_1 + \beta_2 T_2}{\beta_1 + \beta_2}. $$ {#eq:zer-touch}
Đó là một giá trị trung bình, và vật có hệ số chạm lớn hơn thì nặng kí hơn trong phép tính. Mô hình đúng chừng nào nhiệt chưa đi đến mặt bên kia của vật mỏng hơn. Nó bỏ qua dòng máu và lớp không khí có thể có giữa hai vật.
:::

Một nghiên cứu cho $\beta = 1450$ với ngón tay người và 331 với gỗ thông mềm, cả hai tính bằng $\mathrm{J/(m^2\,s^{1/2}\,K)}$ [@bhattacharjee2020]. Với thép không gỉ, chúng tôi tính ra khoảng 7200 từ ba tính chất của nó [@hust1975; @robie1995]. Hãy đặt các số ấy vào @eq:zer-touch, với da ở 32 °C và đồ vật ở 20 °C:

| Bạn chạm vào | $\beta$ | Da đi đến | Nhiệt đi vào đồ vật sau 1 s |
| --- | --- | --- | --- |
| thép không gỉ | 7200 | 22,0 °C | 0,82 W cho mỗi cm² |
| gỗ thông mềm | 331 | 29,8 °C | 0,18 W cho mỗi cm² |

Câu đố chỉ có thế. Cả hai chiếc thìa đều ở 20 °C. Nhưng thép kéo da bạn xuống mười độ, còn gỗ chỉ kéo xuống hai độ. Da báo 22 °C và 30 °C, và nó báo đúng nhiệt độ của chính nó. Ta mắc lỗi ở bước sau, khi nói rằng đó là nhiệt độ của chiếc thìa.

Còn tờ giấy? Nó là một tấm lưới sợi có nhiều không khí ở giữa, mà không khí thì dẫn nhiệt kém. Hệ số chạm của nó hẳn phải nhỏ hơn của gỗ. Chúng tôi không có số đo nào cho khăn giấy, nên trong bảng không có nó.

Có kiểm tra được sự khác nhau này không? Nếu mô hình đúng, gỗ đủ lạnh phải cho cảm giác giống kim loại ở nhiệt độ phòng. Các tác giả của nghiên cứu ấy mời 32 người chạm vào một khối nhôm ở 22,5 °C và một khối gỗ thông vừa lấy từ tủ đông ra. Họ đã đo ngón tay của từng người, và mô hình cho họ biết gỗ phải lạnh đến đâu. Với da ở 32 °C, @eq:zer-touch đòi khoảng −16 °C. Với một cặp như vậy, người ta nhầm gỗ với kim loại [@bhattacharjee2020]. Bàn tay đo dòng nhiệt, và nó đo giỏi.

::: figure fig:zer-heat-leaves-the-hand {fig=p3-01-heat-leaves-the-hand width=0.77}
Nhiệt rời một xentimét vuông da nhanh đến đâu, theo mô hình của @eq:zer-touch. Ở mọi thời điểm, thép lấy nhiều gấp 4,5 lần gỗ. Một chiếc thìa mỏng ấm lên rồi lấy ít đi, nên với thìa thật, đường cong phía trên chỉ đúng trong những giây đầu.
:::

@fig:zer-hand-and-thermometer so sánh hai dụng cụ. Nhiệt kế cũng là một vật nhỏ, và lúc đầu nó làm giống bàn tay: nó nhận nhiệt hoặc cho nhiệt. Nhưng không ai giữ ấm cho nó. Sau một hai phút, nó có nhiệt độ của đồ vật, và dòng nhiệt dừng lại. Nếu bạn đọc đúng lúc này, nhiệt kế cho bạn biết hai điều: nhiệt độ của chính nó, và rằng không còn gì thay đổi nữa.

::: figure fig:zer-hand-and-thermometer {fig=p3-01-hand-and-thermometer width=1}
Hai dụng cụ trên cùng một chiếc bàn. Bàn tay không bao giờ đạt đến cân bằng với đồ vật. Nhiệt kế thì có, nếu bạn chờ.
:::

## Vật thứ ba nói thay cho hai vật {#sec:zer-third-body}

Nhưng đến đây nhiệt kế mới chỉ kể cho ta về chính nó và một chiếc thìa. Ta muốn nhiều hơn. Nó nằm trên thép và chỉ 20,0 °C, rồi nằm trên gỗ và chỉ 20,0 °C. Hai chiếc thìa chưa bao giờ chạm vào nhau. Ta có được phép nói rằng nếu chúng chạm nhau thì sẽ chẳng có gì xảy ra không?

Nghe thì như chẳng có gì phải chứng minh. Nếu A bằng C và B bằng C thì A bằng B. Nhưng "cân bằng nhiệt với" không phải là chữ "bằng". Đó là một phát biểu về chuyện xảy ra khi các vật gặp nhau, và chỉ thiên nhiên mới cho ta biết kết cục. Đây là một trường hợp mà lập luận cùng kiểu lại hỏng. Nam châm C giữ chiếc đinh sắt A. Nó cũng giữ chiếc đinh sắt B. Bây giờ đặt hai chiếc đinh cạnh nhau, không có nam châm. Chúng không giữ nhau.

Với nhiệt, lập luận ấy chưa bao giờ hỏng. Đó là một định luật của tự nhiên.

::: law law:zer-zeroth (Định luật thứ không) {lean="none: một định luật của tự nhiên; các chứng minh của tập này coi nó là cho trước"}
Nếu hai vật cùng cân bằng nhiệt với một vật thứ ba thì chúng cân bằng nhiệt với nhau.
:::

Bây giờ nhiệt kế mới có quyền lên tiếng. Định luật nói rằng mọi vật chia thành các nhóm. Trong mỗi nhóm, vật nào cũng cân bằng nhiệt với mọi vật khác, và không vật nào ở trong hai nhóm. Vì thế ta có thể dán cho mỗi nhóm một cái nhãn, và nhãn có thể là một con số. Con số ấy là nhiệt độ. Không có định luật này, "nhiệt độ của chiếc thìa" sẽ chẳng có nghĩa gì, vì câu trả lời có thể thay đổi theo nhiệt kế bạn dùng.

::: figure fig:zer-third-body {fig=p3-01-third-body width=0.96}
Định luật thứ không. Vật thứ ba C thì nhỏ và có thang chia trên mình, và ta gọi nó là nhiệt kế. Với hai chiếc đinh và nam châm, kết luận cùng kiểu lại sai.
:::

Định luật này được đặt tên muộn, khi định luật thứ nhất và thứ hai của nhiệt động lực học đã có tên từ lâu [@sharp2025]. Người ta thấy rằng cả hai đều dùng chữ nhiệt độ, và ở bên dưới chúng còn thiếu một bậc. Dưới số một thì chỉ còn số không.

Cũng từ bức tranh ấy suy ra hai lời nhắc về nhiệt kế thật.

- *Nó cần thời gian.* Lúc nào nhiệt kế cũng chỉ nhiệt độ của chính nó, kể cả khi nó còn đang trên đường đi.
- *Nó lấy nhiệt.* Một nhiệt kế lạnh cho vào chén trà nhỏ sẽ làm trà nguội đi. Nó chỉ nhiệt độ chung của cả hai, chứ không phải nhiệt độ của trà lúc trước. @exr:zer-thermometer-disturbs tính xem chuyện này lớn đến đâu.

::: check chk:when-two-bodies-stop
1. 300 g nước ở 10 °C và 100 g nước ở 90 °C được nối với nhau như trong @fig:zer-blocks-share-heat. Chúng dừng ở đâu? Trước hết hãy đoán xem trên hay dưới 50 °C.
2. Một chén trà và một nồi súp lớn đứng cạnh nhau, cả hai đều ở 60 °C. Những đại lượng nào bằng nhau? Khi nguội xuống 20 °C, bên nào cho được nhiều năng lượng hơn?
3. @fig:zer-check-ice cho thấy hai viên nước đá trên hai tấm đế. Viên nào chảy hết trước? Hãy giải thích bằng dòng nhiệt.
4. Trong một phòng xông hơi khô, chiếc ghế gỗ và đầu một cái đinh sắt đóng trong ghế có cùng nhiệt độ, 80 °C. Vì sao người ta cẩn thận để không chạm vào cái đinh?
5. "Nhiệt kế đo nhiệt độ của vật mà nó nằm lên." Thật ra nó đo cái gì, và điều gì phải đúng thì câu ấy mới đúng?
:::

::: figure fig:zer-check-ice {fig=p3-01-check-ice-on-two-boards width=0.75}
Dùng cho câu 3. Cả hai tấm đế đã ở trong phòng từ hôm qua.
:::

Nhãn của một nhóm có thể là một con số, nhưng đến đây thì số nào cũng được. Có người có thể gọi căn bếp là "7" và nước sôi là "3". Con số nào mới là con số đúng?

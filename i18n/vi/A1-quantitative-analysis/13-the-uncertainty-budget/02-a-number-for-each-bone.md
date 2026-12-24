---
title: Mỗi cái xương một con số
source: content/A1-quantitative-analysis/13-the-uncertainty-budget/02-a-number-for-each-bone.md
source_hash: 15818c41
translator: agent:vi-2026-12
reviewed_by: ""
---

Bộ xương đã vẽ xong, và chưa cái nào có con số. Các con số từ đâu mà có? Bạn không phải bịa ra chúng, và phần lớn cũng không phải đo chúng. Nhiều con số đã được in ở đâu đó. Việc cần làm là đọc chúng cho đúng, vì cùng một dấu ± có thể có ba nghĩa.

## Ba con đường đến một con số {#sec:ubg-three-ways}

@fig:ubg-three-ways đặt ba con đường cạnh nhau.

::: figure fig:ubg-three-ways {fig=a1-13-three-ways-to-a-number width=1}
Ba con đường đến một độ không đảm bảo đo chuẩn. Bên trái: bạn lặp lại và lấy độ lệch chuẩn. Ở giữa: một giấy chứng nhận cho $U$ và $k$. Bên phải: nhà sản xuất cho một giới hạn.
:::

**Bạn lặp lại.** Bạn làm bước ấy vài lần và tính độ lệch chuẩn $s$. Nếu bạn dùng một số chỉ thì độ không đảm bảo đo chuẩn của nó là $s$. Nếu bạn dùng trung bình của $n$ số chỉ thì nó là $s/\sqrt{n}$ (@law:sca-mean-of-many).

**Bạn đọc một giấy chứng nhận.** Nó cho một độ không đảm bảo đo mở rộng $U$ và một hệ số $k$. Hãy chia: $u = U/k$. @fig:ubg-certificate làm việc đó cho loại muối sẽ gánh cột mốc của chúng ta, một potassium dichromate của NIST với 99,9954 ± 0,0044 phần trăm và $k = 2{,}00$ [@srm136f]. Vậy $u = 0{,}0022$ phần trăm. (Bạn chỉ gặp muối này dưới dạng con số. Nó độc và có thể gây ung thư [@pubchem2026], và việc cân nó, chuẩn độ nó thuộc về một phòng thí nghiệm có người giám sát.)

::: figure fig:ubg-certificate {fig=a1-13-u-from-a-certificate width=1}
Từ một dòng của giấy chứng nhận đến một dòng của bảng thành phần. Các con số là của SRM 136f [@srm136f].
:::

**Bạn đọc một giới hạn.** Nhà sản xuất ghi "30 mL ± 0,03 mL" trên một burette. Đó là lời hứa rằng sai lệch không lớn hơn thế. Nó không nói sai lệch nằm ở đâu bên trong giới hạn. Nếu bạn không biết gì thêm, hãy coi mọi chỗ đều dễ xảy ra như nhau, và chia cho $\sqrt{3}$ (@eq:bud-flat). Khi ấy $u = 0{,}03/\sqrt{3} = 0{,}017$ mL.

Sao không dùng luôn 0,03? Vì nó là mép của một khối phẳng chứ không phải một khoảng cách thường gặp. @fig:ubg-box-and-bell vẽ một khối phẳng, một hình tam giác và một hình chuông, cả ba có cùng một độ không đảm bảo đo chuẩn. Mép của chúng nằm ở những chỗ khác nhau. Khi bạn cộng các bình phương thì chỉ độ không đảm bảo đo chuẩn là đáng kể, và không ai hỏi đến hình dạng.

::: figure fig:ubg-box-and-bell {fig=a1-13-flat-hill-and-bell width=1}
Ba hình dạng có cùng một độ không đảm bảo đo chuẩn. Giới hạn của khối phẳng nằm ở 1,73 $u$, của hình tam giác ở 2,45 $u$. Hình chuông không có mép.
:::

| Điều được in ra | Nó là gì | $u$ |
| --- | --- | --- |
| "$s = 0{,}9$ %, năm viên, trung bình" | một độ phân tán | $0{,}9/\sqrt{5} = 0{,}40$ % |
| "99,9954 % ± 0,0044 %, $k = 2{,}00$" | một độ không đảm bảo đo mở rộng | $0{,}0044/2 = 0{,}0022$ % |
| "30 mL ± 0,03 mL" | một giới hạn | $0{,}03/\sqrt{3} = 0{,}017$ mL |
| "± 0,5 mg" và không có gì khác | không ai biết | hãy hỏi, và lấy 0,5 cho đến khi bạn biết |

Dòng cuối cùng là dòng hay gặp nhất. Một dấu ± không kèm chữ nào thì không phải là một con số dùng được, và @sec:rep-back-to-u nói thêm về nó.

## Bốn cái xương nhận con số của mình {#sec:ubg-four-numbers}

Bây giờ đến viên thuốc. Phòng thí nghiệm có một burette 30 mL, một bình định mức 250 mL và hai pipette. Con đường của iodine sẽ được đi từng bước trong @sec:ubg-one-tablet. Ở đây bạn chỉ cần độ lớn của mỗi nỗi ngờ. Mọi số chỉ đều do chúng tôi đặt ra. Giới hạn của dụng cụ thuỷ tinh là của một danh sách năm 1959 [@hughes1959], và giới hạn của bình lấy từ một bảng của Đại học Malta [@grima2003].

**Iodine.** Bốn cái xương nhỏ gắn vào xương này, và hai trong số đó có hai nguyên nhân mỗi cái. Muối có độ tinh khiết và khối lượng của nó, còn dụng cụ thuỷ tinh của phép so sánh có pipette và giọt cuối cùng.

| Nguyên nhân | Điều chúng ta biết | Phần trăm |
| --- | --- | --- |
| độ tinh khiết của muối | giấy chứng nhận, $U/k$ | 0,002 |
| khối lượng của muối | 0,15 mg trên 255 mg | 0,06 |
| độ phân tán của ba lần chuẩn hoá | 0,09 % chia cho $\sqrt{3}$ | 0,05 |
| pipette 50 mL | giới hạn 0,05 mL | 0,06 |
| giọt cuối cùng, thiosulfate với iodine | 0,03 mL trên 25 mL | 0,12 |
| tuổi: iodine bay khỏi chai | giới hạn 0,45 % về mỗi phía, trong một ngày làm việc | 0,26 |
| **gộp lại** | | **0,30** |

Hãy nhìn hai dòng cuối. Giấy chứng nhận, cái cân và pipette tốt đến vài phần trăm của một phần trăm, và chúng không đáng kể. Lượng iodine bay khỏi chai chiếm ba phần tư diện tích. Không chữ số nào của một cái cân nhìn thấy được nó.

**Dụng cụ thuỷ tinh.** Burette có 0,077 phần trăm ở 22,6 mL, pipette 100 mL có 0,046, và bình có 0,028. Gộp lại là 0,09 phần trăm. Phòng thí nghiệm ghi 0,10, vì căn phòng không phải lúc nào cũng ở 20 °C.

**Điểm cuối.** Cái này khó. Một viên thuốc có tinh bột và những bột trắng khác bên trong, và chất lỏng bị đục. Màu xanh lam đầu tiên hiện ra, nhạt đi rồi trở lại. Người ngồi bên burette thấy rằng có thể gọi điểm cuối ở bất cứ chỗ nào trong một quãng 0,47 mL, dài chín giọt. Vậy giới hạn là 0,235 mL về mỗi phía. Chia cho $\sqrt{3}$ thì được 0,136 mL, và so với 22,56 mL thì đó là 0,60 phần trăm.

Như thế có quá nhiều không? Có một phép thử cho việc này. Một lượng vitamin C tinh khiết đã biết đi qua mọi bước, và 99,3 phần trăm của nó trở lại (@sec:sep-recovery). Ai ghi 0,60 phần trăm cho điểm cuối thì không ngạc nhiên vì 0,7. Ai ghi 0,1 phần trăm thì có chuyện phải giải thích.

**Các lần lặp lại.** Năm viên thuốc có độ phân tán 0,90 phần trăm. Trung bình của chúng có $0{,}90/\sqrt{5} = 0{,}40$ phần trăm.

Vậy là bạn có bốn con số: 0,30; 0,60; 0,10 và 0,40. Đó là các thanh của phần mở đầu.

## Một nguyên nhân, một cái xương {#sec:ubg-twice}

Các lần lặp lại là một cái xương kì lạ. Mọi xương khác có một nguyên nhân, còn cái này có nhiều. Khi bạn làm cả phép phân tích năm lần thì mọi thứ thay đổi từ lần này sang lần khác đều nằm trong độ phân tán: các viên thuốc, giọt cuối cùng, việc đọc giữa hai vạch, làn gió thoảng trên đĩa cân. Vậy các lần lặp lại đã đo sẵn một phần của những cái xương kia.

Nếu bây giờ bạn thêm "đọc burette, 0,01 mL" thành một dòng riêng thì bạn tính nó hai lần (@fig:ubg-twice). Trong một bảng thành phần năm dòng, chuyện này có thể vô hại. Trong một bảng ba mươi dòng, tổng trở nên rộng đến mức không ai tin, và rồi có người tự tay sửa cho nó nhỏ lại. Như thế còn tệ hơn.

::: figure fig:ubg-twice {fig=a1-13-counted-twice width=1}
Cùng một nguyên nhân ở hai chỗ. Việc đọc giữa hai vạch thay đổi từ lần này sang lần khác, nên nó nằm trong độ phân tán của các lần lặp lại. Những cái vạch sai thì không thay đổi, nên không lần lặp lại nào nhìn thấy chúng.
:::

Bản hướng dẫn của các phòng thí nghiệm châu Âu đặt mọi thứ thay đổi từ lần này sang lần khác lên một cái xương chung [@ellison2012]. Vậy với mỗi nguyên nhân, hãy hỏi một câu: *nó có thay đổi từ lần lặp lại này sang lần sau không?*

- **Có:** nó nằm trong độ phân tán. Đừng tính nó thêm lần nữa.
- **Không:** các lần lặp lại không nhìn thấy nó, và nó cần một cái xương riêng. Những nguyên nhân như thế là các vạch của burette, muối, tuổi của iodine nếu mọi lần đều làm với một chai, và con mắt của người làm, lần nào cũng dừng ở cùng một màu xanh lam.
- **Một phần của nó:** khi ấy hãy tách nó ra. Điểm cuối có một phần nhảy từ lần này sang lần khác, và các lần lặp lại đã có phần ấy. Nó có một phần khác lần nào cũng như nhau, chẳng hạn "người này dừng quá sớm". Con số 0,60 phần trăm là của phần thứ hai này.

Độ thu hồi cũng không phải là một cái xương mới. Nó là một *phép thử* cho hình vẽ. Nó cho bạn biết những con số bạn đưa ra có độ lớn hợp lí hay không.

## Một giờ không phải là một tuần {#sec:ubg-days}

Trong từ "lặp lại" có một cái bẫy. Một phòng thí nghiệm trộn bột của năm mươi viên thuốc để mọi phần đều như nhau. Hôm thứ Hai, một người đo năm phần trong một giờ, và sau đó, trong năm ngày, mỗi ngày đo một phần (@fig:ubg-days).

::: figure fig:ubg-days {fig=a1-13-within-and-between-days width=1}
Năm kết quả trong một giờ, và năm kết quả trong năm ngày, của cùng một thứ bột đã trộn. Các thanh dày là độ lệch chuẩn. Mọi giá trị do chúng tôi đặt ra.
:::

Năm kết quả trong một giờ có độ lệch chuẩn 0,7 mg, tức là 0,15 phần trăm. Năm kết quả của cả tuần có 2,8 mg, tức là 0,57 phần trăm. Cả hai đều được đếm cẩn thận. Trong một giờ thì iodine vẫn thế, ánh sáng vẫn thế, và người làm có cùng một màu xanh lam trong đầu. Trong một tuần mọi thứ ấy thay đổi, và các thay đổi hiện ra trong độ phân tán.

Cái nào thuộc về bảng thành phần? Cái nào hợp với lời hứa của bạn. Nếu một khách hàng gửi một viên hôm nay và một viên khác vào tháng sau thì kết quả phải đứng vững cho cả hai ngày. Khi ấy độ phân tán của một giờ nhỏ đi bốn lần so với mức cần có, và nhiều chữ số của nó làm bạn thấy yên tâm một cách sai lầm. Hoặc bạn lấy độ phân tán của một giờ, rồi cho mỗi ngày những cái xương riêng, như chúng tôi đã làm với tuổi của iodine. Điều bạn không được làm là bỏ cả hai. Chương 14 bắt đầu từ đây, và nó hỏi cùng câu hỏi ấy cho cả một năm.

::: check chk:ubg-which-u
@fig:ubg-check-u có ba dòng chữ in.

1. Hãy đổi mỗi dòng thành một độ không đảm bảo đo chuẩn tính bằng phần trăm.
2. Trong ba cái, cái nào lớn nhất?
3. Có người còn đo độ phân tán của mười lần xả pipette, lần nào cũng dùng cùng một pipette. Bây giờ giới hạn của nhà sản xuất có được rời khỏi bảng thành phần không?
:::

::: figure fig:ubg-check-u {fig=a1-13-check-which-u width=1}
Dùng cho phần kiểm tra. Ba dòng từ ba tờ giấy: hộp của một pipette, một giấy chứng nhận, và một trang sổ ghi. Các con số do chúng tôi đặt ra.
:::

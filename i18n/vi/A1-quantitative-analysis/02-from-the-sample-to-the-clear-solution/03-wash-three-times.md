---
title: Rửa ba lần
source: content/A1-quantitative-analysis/02-from-the-sample-to-the-clear-solution/03-wash-three-times.md
source_hash: 6f90737e
translator: agent:vi-2026-12
reviewed_by: ""
---

Cát nằm trên giấy, và giọt cuối cùng đã rơi. Dung dịch trong cốc thì trong, và cát trông sạch. Muối ở đâu, mỗi chỗ bao nhiêu?

## Lớp màng ở lại {#sec:sep-film}

@fig:sep-three-views nhìn cát ướt theo ba cách. Mắt bạn chỉ thấy nó sẫm màu và dính vào nhau. Giữa các hạt, bạn tìm ra lí do: một lớp màng nước mà các hạt cát giữ lấy, với các ion vẫn còn trong đó. Phần nước này không rơi xuống, vì nó bám vào cát mạnh hơn sức kéo của trọng lượng nhỏ bé của nó.

::: figure fig:sep-three-views {fig=a1-02-three-views-wet-sand width=1}
Cát ướt theo ba cách nhìn. Lớp màng chứa đúng thứ nước muối đã chảy vào cốc, với số ion trong mỗi mililít như nhau.
:::

Vậy cát giữ lại một *thể tích*, và cùng với nó là một *tỉ lệ* của muối. Nếu 60 mL nước đi vào và 6 mL ở lại thì một phần mười nước ở lại, và một phần mười muối ở lại theo. Lớp màng không biết là bạn cần muối. Nó lấy phần của nó trong mọi thứ đã tan.

Điều này cũng nói lên rửa là gì. Nước mới không đẩy muối ra. Nó làm *loãng* lớp màng, lớp màng ráo xuống còn thể tích cũ, và thứ ở lại vẫn là thể tích ấy, nhưng của một dung dịch loãng hơn.

## Sáu mươi mililít, hai cách {#sec:sep-sixty}

Bây giờ trở lại dự đoán của bạn. Tập F2 đã tráng cát ướt theo định luật tráng (@ex:cry-rinse-the-sand). Ở đây lúc đầu cát khô, nên lần rửa đầu là một lần đặc biệt: nó phải làm đầy lớp màng rồi mới có gì chảy ra. @fig:sep-salt-stays đi theo cả hai kế hoạch.

::: figure fig:sep-salt-stays {fig=a1-02-salt-stays-in-the-gaps width=1}
Muối ở lại trong lớp màng, sau một lần rửa bằng 60 mL và sau mỗi lần trong ba lần rửa bằng 20 mL. Lần nào lớp màng cũng giữ 6 mL. Màu biểu thị muối.
:::

::: example ex:sep-wash (Rửa một lần hay ba lần)
Cát khô có 5,00 g muối và giữ lại 6 mL nước. Dùng 60 mL nước thì lấy lại được bao nhiêu muối, nếu rót một lần, và nếu chia làm ba?

*Một phần.* Trong 60 mL có 6 mL ở lại, vậy tỉ lệ ở lại là
$$ \frac{6}{60} = \qty{0.100}{}. $$
Một phần mười của muối, 0,50 g, ở lại trong cát, và 4,50 g trở về.

*Ba phần, mỗi phần 20 mL.* Sau phần đầu, trong 20 mL có 6 mL ở lại. Rồi 20 mL đến với 6 mL ấy, và trong 26 mL có 6 mL ở lại, hai lần như thế:
$$ \frac{6}{20} \times \frac{6}{26} \times \frac{6}{26} = \qty{0.016}{}. $$
Chỉ 1,6 phần trăm của muối, 0,08 g, ở lại, và 4,92 g trở về.
:::

Vẫn lượng nước ấy, cát ấy, sự kiên nhẫn ấy, mà lượng muối mất đi ít hơn sáu lần. Nếu bạn đã chọn dòng thứ hai của phần dự đoán thì bạn đã thận trọng, và vẫn còn thận trọng quá.

Trông như một trò ảo thuật, vậy hãy hỏi phần được thêm từ đâu ra. Ở kế hoạch A, tất cả nước ra đi với *một* độ đậm, và lớp màng ở lại cũng có đúng độ đậm ấy. Ở kế hoạch B, 14 mL đầu tiên mang đi ngay bảy phần mười của muối, và phần nước sau gặp một lớp màng loãng hơn nhiều. Không có nước nào phí vào phần muối đã đi rồi.

## Định luật rửa {#sec:sep-law}

Cát, giấy lọc, thành cốc, một giọt ở đầu pipet: chuyện lúc nào cũng như nhau. Mỗi lần rửa để lại một tỉ lệ cố định của những gì nó gặp.

::: law law:sep-n-washes (n lần rửa mang về được gì) {evidence=lab:sep-salt-back lean="none: một mệnh đề về việc rửa, có được nhờ đo; phần toán của nó là luỹ thừa của một số"}
Nếu mỗi lần rửa để lại tỉ lệ $f$ của những gì nó gặp thì sau $n$ lần rửa, tỉ lệ $f^n$ còn ở lại, và tỉ lệ đã đi qua là
$$ 1 - f^n . $$ {#eq:sep-n-washes}
Với một lớp màng thể tích $r$ và những lần rửa thể tích $v$ trộn hoàn toàn với nó, $f = r/(r+v)$. Với lần rửa đầu của một chất rắn khô, tỉ lệ ấy là $r/v$.
:::

Trong ví dụ, $f = 6/26 = 0{,}23$. Mỗi lần rửa lấy đi ba phần tư của những gì còn ở đó, dù là bao nhiêu. Vì vậy muối giảm nhanh lúc đầu và không bao giờ về đến không. Vẽ theo khối lượng thì đường cong nằm phẳng dần. Vẽ theo logarit thì được một đường thẳng, vì mỗi lần rửa là một bước dài như nhau (@fig:sep-share-left).

::: figure fig:sep-share-left {fig=a1-02-share-left-line width=1}
Tỉ lệ còn lại sau mỗi lần rửa bằng 20 mL, trên một thang đi theo những hệ số bằng nhau. Từ lần rửa đầu trở đi, các điểm nằm trên một đường thẳng. Lớp màng mỏng hơn, hoặc lần rửa nhiều nước hơn, làm đường dốc hơn.
:::

Đường thẳng này trả lời câu hỏi thực tế: bao nhiêu lần? Bạn muốn 99 phần trăm, vậy nhiều nhất 0,01 được ở lại. Với một lớp màng có sẵn từ đầu,
$$ f^n \le \qty{0.01}{} \quad\text{cho}\quad n \ge \frac{\log \qty{0.01}{}}{\log f} . $$
Với $f = 0{,}23$ thì được $2/0{,}64 = 3{,}1$. Không có một phần mười của lần rửa, vậy hãy rửa bốn lần.

Thế thì tốt nhất là chia nước thành thật nhiều phần bé tí? @fig:sep-one-three cho câu trả lời với 60 mL.

::: figure fig:sep-one-three {fig=a1-02-one-wash-three-washes width=1}
Muối ở lại khi cùng 60 mL nước được chia thành một, hai, ba hoặc sáu phần. Bước từ một đến ba đáng công. Sau đó bạn được thêm rất ít.
:::

Từ một phần lên ba phần, bạn được thêm 8,4 phần trăm của muối, còn từ ba lên sáu thì được 1,2 phần trăm. Và ở phía dưới có một giới hạn: mỗi phần phải đủ lớn để đến được khắp chỗ trong cát và trộn với lớp màng. Một thìa nước chỉ làm ướt chỗ giữa rồi chảy qua một cái rãnh. Vì vậy phòng thí nghiệm có thói quen dùng *ba đến năm phần*, và bây giờ bạn biết đó không phải là mê tín. @fig:sep-wash-row cho thấy cát nhạt màu dần ra sao.

::: figure fig:sep-wash-row {fig=a1-02-wash-slider interactive=wash-slider width=1}
Ba lớp cát, mỗi lớp 60 mL nước: rót một lần, chia hai, chia ba. Màu là lượng muối còn trong lớp màng. Ở bản web bạn chọn được số phần và lượng nước mà cát giữ lại.
:::

## Khi rửa lấy đi quá nhiều {#sec:sep-too-much}

Đến giờ bạn vẫn muốn phần đã tan, còn chất rắn thì vào thùng rác. Ở Chương 9 sẽ ngược lại. Ở đó chất rắn là chất phân tích, một thứ bột trắng trên giấy lọc, và rửa là để gỡ lớp màng ra khỏi nó. Định luật rửa vẫn như cũ. Nhưng không chất rắn nào hoàn toàn không tan. Mỗi lần rửa mang chất bẩn đi, và mang đi cả một ít chất rắn nữa (@fig:sep-wash-hurts).

::: figure fig:sep-wash-hurts {fig=a1-02-when-more-washing-hurts width=1}
Hai sai số của một chất rắn đem rửa, với các con số do chúng tôi đặt ra. Mỗi lần rửa, chất bẩn giảm theo cùng một hệ số. Mỗi lần rửa, phần chất rắn bị mất tăng thêm cùng một lượng. Tổng nhỏ nhất sau ba lần rửa.
:::

Chất bẩn đi xuống theo hệ số, còn phần mất đi lên theo những bước bằng nhau. Vậy có một số lần tốt nhất, và nó nhỏ. Người rửa mười lần "cho chắc" lại kém chắc hơn người dừng ở lần thứ ba.

## Cũng định luật ấy với hai chất lỏng {#sec:sep-two-layers}

Chất rắn có lớp màng chỉ là một trường hợp. Khi lắc nước có chất màu với một ít dầu, chất màu tự chia ra giữa hai bên. Hai lớp tách nhau, người ta lấy lớp dầu đi, và nước nhận dầu mới. Lần nào nước cũng giữ lại cùng một tỉ lệ, vậy là $f^n$ trở lại (@fig:sep-two-layers).

::: figure fig:sep-two-layers {fig=a1-02-two-layers width=1}
Một chất màu ở giữa nước và dầu. Trong hình, mỗi phần dầu lấy đi ba phần tư của những gì nước còn giữ. Sau ba phần, còn lại 1,6 phần trăm.
:::

Tập F2 đã cho thấy tay làm việc đó thế nào, và $f$ được suy ra ra sao từ các thể tích và từ việc chất màu ưa dầu đến đâu (@law:dis-many-portions). Với một phép phân tích thì phải nghĩ thêm một điều. Khi tỉ lệ $f$ là một phần tư, cần bốn phần dầu để được 99 phần trăm. Điều đó đúng chừng nào $f$ còn *như nhau* từ mẫu này sang mẫu khác. Khi nền mẫu thay đổi, $f$ có thể thay đổi theo, và lúc đó số phần cũ không còn đủ nữa. Chỉ cần trong mẫu có xà phòng là đã như vậy.

Có cách nào khôn hơn làm bốn lần không? Có: để các phần chất lỏng gặp chất rắn hết phần này đến phần khác, không nghỉ. Một [cột]{.idx} là một cái ống chứa bột mịn, và chất lỏng chảy qua từ trên xuống. Mỗi lớp bột mỏng làm được việc của cả một cái phễu, rồi chuyển chất lỏng của nó cho lớp sau (@fig:sep-funnel-column).

::: figure fig:sep-funnel-column {fig=a1-02-funnel-and-column width=1}
Một cái phễu chia chất màu một lần. Một cái cột giống như rất nhiều phễu nhỏ, cái nọ dưới cái kia. Hai chất màu chỉ khác nhau một chút sẽ rời xa nhau sau nhiều lớp. Đây là hình vẽ.
:::

Một cái phễu riêng lẻ không tách được hai chất ưa dầu gần như ngang nhau. Một trăm lớp thì tách được, vì những khác biệt nhỏ cũng nhân lên y như những khác biệt lớn. Đó là sắc kí (@sec:tlc-four-tools).

::: check chk:sep-washes-for-99
1. @fig:sep-check-99 có hai đường của hai cái lọc. Mỗi cái cần rửa bao nhiêu lần để 99 phần trăm đi qua?
2. Một lớp màng 2 mL được rửa mỗi lần bằng 8 mL. Tỉ lệ nào ở lại sau mỗi lần, và sau ba lần?
3. Bạn của bạn rửa một lần bằng 60 mL rồi nói: "Tớ dùng nhiều nước gấp ba lần mỗi lần rửa của cậu, vậy tớ sạch gấp ba." Bạn ấy quên điều gì?
:::

::: figure fig:sep-check-99 {fig=a1-02-check-washes-for-99 width=1}
Cho phần tự kiểm tra. Hai cái lọc. Vạch đứt là mục tiêu.
:::

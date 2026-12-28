---
title: Một con số cho chữ "quá nhiều"
source: content/T3-green-chemistry/02-hazard-and-exposure/02-a-number-for-too-much.md
source_hash: 1c3327ff
translator: agent:vi-2026-12
reviewed_by: ""
---

"Có cái gì đó trong không khí" là một cảm giác. "Mỗi mét khối có 10 miligam" là một dữ kiện, mà bạn vẫn chưa biết có nên mở cửa sổ không. Bạn cần thêm con số thứ hai đứng bên cạnh: được phép có bao nhiêu?

## Lấy cái này chia cho cái kia {#sec:hzx-divide}

::: definition def:hzx-hazard-quotient (Thương số nguy hại) {lean="none: một định nghĩa"}
**Thương số nguy hại** của một chất, với một nhóm người, là mức phơi nhiễm của họ chia cho giới hạn dành cho họ:
$$ \mathrm{HQ} = \frac{\text{phơi nhiễm}}{\text{giới hạn}} . $$ {#eq:hzx-hq}
Cả hai con số phải nói về cùng một lối vào cơ thể và cùng một khoảng thời gian, và phải có cùng đơn vị. Thương số thì không có đơn vị.
:::

Đơn vị triệt tiêu, và đó là chỗ hay. Không thể so miligam của hơi này với miligam của hơi kia. Nhưng "0,4 lần mức cho phép" và "0,8 lần mức cho phép" thì nằm trên cùng một thang.

Bạn cần gì để tính? Hai con số đầu vào. Con số thứ nhất đến từ một căn phòng, một cái bơm và một cái cân. Con số thứ hai đến từ một cái bảng do người khác viết. Và cái gì bị bỏ ra ngoài? Mọi thứ không có giới hạn, mọi người mà giới hạn ấy không nghĩ đến, và mọi chất khác trong chính không khí ấy.

::: figure fig:hzx-quotient-as-a-bar {fig=t3-02-quotient-as-a-bar width=1}
Ba căn phòng, mỗi phòng một thứ hơi khác. Thanh trên là mức phơi nhiễm, thanh dưới là giới hạn. Tính bằng miligam thì phòng thứ ba tệ nhất. Tính bằng thương số thì nó tốt nhất. Các con số do chúng tôi tự nghĩ ra.
:::

Mức phơi nhiễm lấy ở đâu, nếu chưa ai đo? Nhiều khi bạn ước lượng được nó bằng cái hộp ở đầu chương. Giả sử mỗi giờ, một chỗ rò đưa khối lượng $G$ vào không khí. Căn phòng có thể tích $V$, và không khí trong phòng được thay $n$ lần mỗi giờ. Khi lượng hơi đứng yên thì vào bao nhiêu, ra bấy nhiêu. Trong một giờ, $nV$ mét khối đi ra, và mỗi mét khối mang theo khối lượng $c$. Vậy

$$ c = \frac{G}{n\,V} . $$ {#eq:hzx-steady}

::: example ex:hzx-a-room-with-a-leak (Một căn phòng có chỗ rò)
*Câu hỏi.* Một cái can đậy không kín mất 1 g hơi mỗi giờ. Căn phòng rộng 50 m³, và không khí trong phòng được thay hai lần mỗi giờ. Giới hạn cho một ngày làm việc là 25 mg/m³. Thương số lớn bao nhiêu, và nếu mỗi giờ chỉ thay không khí một lần thì sao? Mọi con số đều là số tròn của chúng tôi.

*Đoán trước đã.* Một gam nặng cỡ một cái kẹp giấy. Nghe như không đáng gì.

*Thay hai lần.* Trong một giờ có $2\times 50 = 100$ m³ không khí đi ra, và chúng phải mang theo 1000 mg. Như thế là 10 mg/m³, và $\mathrm{HQ} = 10/25 = 0{,}4$.

*Thay một lần.* Bây giờ chỉ có 50 m³ đi ra. Vậy mỗi mét khối phải mang 20 mg, và $\mathrm{HQ} = 0{,}8$.

*Nhìn lại.* Không ai làm đổ gì, không ai ngửi thấy tai hoạ nào, vậy mà mỗi giờ một lượng hơi bằng cái kẹp giấy đã đưa căn phòng đến gần giới hạn. Không khí giảm một nửa thì thương số tăng gấp đôi. Còn cái can vẫn thế.
:::

::: figure fig:hzx-room-fills {fig=t3-02-hzx-room-fills width=1 interactive=hzx-room-fills}
Căn phòng của @ex:hzx-a-room-with-a-leak trong một ca làm, lúc đầu là không khí trong lành. Tính cho không khí trộn đều. Trong hình động, bạn chọn chỗ rò và số lần thay không khí.
:::

Căn phòng không nhảy ngay đến giá trị cuối cùng (@fig:hzx-room-fills). Nó leo lên, lúc đầu nhanh, rồi chậm dần. Nếu mỗi giờ thay không khí hai lần thì sau 1,2 giờ đã đạt 90 phần trăm, còn nếu thay một lần thì sau 2,3 giờ. Bạn sẽ tự suy ra điều này trong @exr:hzx-ninety-percent.

Và hãy xem phép tính đã giả định gì: rằng không khí trộn đều. Ngay cạnh cái can thì không phải thế. Mũi của người làm việc ở đúng chỗ ấy, và hơi cũng đặc nhất ở đúng chỗ ấy. F2 đã cho thấy chênh lệch có thể lớn đến đâu (@sec:eha-room). Vậy @eq:hzx-steady cho số trung bình của căn phòng. Người đứng ở bàn làm việc có thể chịu nhiều gấp vài lần.

## Giới hạn từ đâu đến {#sec:hzx-where-limit}

::: figure fig:hzx-where-a-limit-comes-from {fig=t3-02-where-a-limit-comes-from width=1}
Từ một tác động đến một giới hạn, trên một thang mà mỗi bậc là mười lần. Các điểm do chúng tôi tự nghĩ ra. Liều cuối cùng chưa có dấu hiệu là 100, và giới hạn là 1.
:::

E2 đã kể câu chuyện về hai số mười, nên ở đây chỉ kể ngắn (@sec:jdg-two-roads). Người ta tìm liều cao nhất mà chưa thấy dấu hiệu nào của tác hại. Rồi chia cho mười vì con vật khác con người, và chia cho mười lần nữa vì người này khác người kia. Con số trong bảng là kết quả ấy (@fig:hzx-where-a-limit-comes-from).

Vậy giữa giới hạn và dấu hiệu đầu tiên có một khoảng cách. Rộng bao nhiêu? Với chất tưởng tượng của chúng ta là một trăm lần. Với một chất thật, khoảng cách ấy có thể là mười, là một nghìn, hoặc có khi không có. Khi đó, giới hạn chỉ tốt bằng những người đã viết ra nó.

Những giới hạn đầu tiên, họ viết rất vội.

::: figure fig:hzx-history-first-limits {fig=t3-02-history-first-limits width=1}
Sáu mươi năm của những giới hạn đầu tiên. Các mốc năm lấy từ Borak và Brosseau [@borak2015].
:::

Giới hạn đầu tiên mà ta biết cho không khí ở nơi làm việc có từ năm 1883. Nhà khoa học Max Gruber nghiên cứu carbon monoxide trên động vật và trên chính mình. Không ai nên làm lại như thế: chất khí này không màu, không mùi, và nó giết người [@epaco2026]. Năm 1921, một cơ quan về mỏ ở Hoa Kỳ in một tài liệu có 33 chất. Năm 1945, Warren Cook gom 132 hoá chất vào một danh sách. Lí do cho tất cả các chất ấy chiếm mười trang [@borak2015].

Vài lí do trong số đó đến nay vẫn đáng đọc. Với một chất khí, các con vật không có biểu hiện gì sau tám giờ, và chưa ai thử lâu hơn. Vì thế danh sách viết rằng giá trị 100 phần triệu "được đề nghị một cách tuỳ ý" [@borak2015]. Viết thế là trung thực. Nhưng trong một cái bảng, một lời đề nghị trông y hệt một phép đo. Một nghiên cứu về sau đã nhìn vào phía sau một danh sách giới hạn nổi tiếng. Với 15 chất, các lí do chỉ dựa vào những thông tin chưa công bố do các công ty gửi đến [@castleman1988].

::: figure fig:hzx-limits-move {fig=t3-02-limits-move width=1}
Các giới hạn cho benzene trong không khí ở nơi làm việc tại Hoa Kỳ, trên một thang mà mỗi bậc là mười lần. Chúng do những tổ chức khác nhau đưa ra, nên chúng là các điểm chứ không phải một đường. Vòng tròn rỗng là một giới hạn của năm 1978 mà toà án không cho áp dụng [@benzenecourt1980; @morton2022].
:::

Giới hạn cũng có thể di chuyển. @fig:hzx-limits-move cho thấy trường hợp benzene, một chất lỏng có trong xăng và từng có trong nhiều dung môi [@benzenecourt1980]. Năm 1946, 100 phần triệu được coi là an toàn. Năm 1969, một tiêu chuẩn thông dụng ghi 10 [@benzenecourt1980]. Danh sách của hội các nhà vệ sinh công nghiệp, lúc đầu ghi 100, từ năm 1997 ghi 0,5 [@morton2022]. Trong 51 năm, con số ấy giảm hai trăm lần.

Benzene có trở nên tệ hơn không? Không một nguyên tử nào thay đổi. Cái thay đổi là danh sách những tác hại mà người ta đi tìm. Các giới hạn đầu tiên nhằm chống lại tác hại hiện ra sớm, sau những lần tiếp xúc ngắn [@borak2015]. Còn việc chính thứ hơi ấy, nhiều năm sau, có thể gây bệnh bạch cầu thì đến năm 1976 mới được coi là đã chứng minh [@benzenecourt1980].

Vậy hãy viết một năm bên cạnh mỗi giới hạn mà bạn dùng. Và hãy đọc "dưới giới hạn" là "dưới mức mà người ta biết vào năm ấy".

## Ở số một không có bức tường {#sec:hzx-no-wall}

Chuyện gì xảy ra khi thương số đi từ 0,9 đến 1,1? Trong một đạo luật thì nhiều. Trong một cơ thể thì hầu như không có gì.

::: figure fig:hzx-two-numbers-with-tails {fig=t3-02-two-numbers-with-tails width=1}
Hai con số có đuôi. Ngọn đồi bên trái: lượng mà những người khác nhau trong một xưởng hít vào trong những ngày khác nhau. Ngọn đồi bên phải: lượng mà từ đó từng người cảm thấy dấu hiệu đầu tiên. Cả hai đều do chúng tôi tự nghĩ ra. Hai giá trị trung bình nằm cách xa nhau, mà hai cái đuôi vẫn gặp nhau.
:::

Cả hai con số đầu vào của thương số đều trải rộng (@fig:hzx-two-numbers-with-tails). Mức phơi nhiễm là trung bình của một căn phòng, một ngày và một nhóm người. Có một người trong họ đứng ngay cạnh cái can. Còn giới hạn là một con số cho những người chẳng ai giống ai.

- *0,9 chưa phải là yên ổn.* Số trung bình che khuất người đứng cạnh cái can, và phép đo có thể lệch đến một phần ba. Nếu bạn đo vào một ngày có gió thì bạn không biết gì về tháng 1.
- *1,1 chưa phải là cái chết.* Giới hạn nằm dưới liều có dấu hiệu đầu tiên, và thường thấp hơn nhiều. Thương số 1,1 nói rằng: hãy thay đổi điều gì đó ở đây, rồi xem lại.

Cơ quan môi trường của Hoa Kỳ dùng thương số này cho không khí của cả những thành phố. Cơ quan ấy nói gọn trong một câu. Trên 1 thì khả năng có hại tăng lên, "nhưng chúng tôi không biết tăng bao nhiêu" [@epaairtox2026]. Cơ quan này chỉ dùng thương số cho những tác hại không phải là ung thư. Với ung thư, họ ước lượng một xác suất cho cả đời người.

Vì thế thương số 0,8 không phải là "80 phần trăm của một tác hại", và cũng không phải là một xác suất. Nó là khoảng cách đến một vạch. Nó giúp *xếp thứ tự*: phòng nào trước, chất nào trước. Và đó đúng là thứ bạn cần khi có mười căn phòng mà chỉ có một kĩ sư thông gió.

Khi có hai thứ hơi trong cùng một không khí, có được cộng hai thương số không? Đôi khi được. Cơ quan nói trên cộng chúng nếu cả hai tác động lên cùng một cơ quan của cơ thể, và gọi tổng ấy là chỉ số nguy hại [@epaairtox2026]. Tổng trên 1 chưa có nghĩa là tác hại dễ xảy ra. Khi đó họ xem xét từng trường hợp riêng. Nếu chất này làm chảy nước mắt còn chất kia hại gan thì cái tổng không có nghĩa gì. Bạn thử trong @exr:hzx-two-mild-leaks.

::: figure fig:hzx-check-quotient {fig=t3-02-check-quotient width=1}
Dùng cho câu hỏi 2. Cùng một thứ hơi trong ba căn phòng, suốt một ca làm. Nét đứt là giới hạn.
:::

::: check chk:a-number-for-too-much
1. Mức phơi nhiễm là 6 mg/m³ và giới hạn là 15 mg/m³. Hãy tính thương số. Bạn *chưa* biết được điều gì?
2. Hãy nhìn @fig:hzx-check-quotient. Bạn sẽ xem xét phòng nào trước, và vào giờ nào? Ở phòng nào thì số trung bình của cả ca là một người dẫn đường tồi?
3. Một giới hạn là 50 vào năm 1960 và là 5 ngày nay. Có người nói: "Vậy là công nhân năm 1960 ai cũng bệnh." Câu này thiếu điều gì?
:::

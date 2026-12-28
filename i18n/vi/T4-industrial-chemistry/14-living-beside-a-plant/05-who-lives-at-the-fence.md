---
title: Ai sống bên hàng rào?
source: content/T4-industrial-chemistry/14-living-beside-a-plant/05-who-lives-at-the-fence.md
source_hash: daeeb281
translator: agent:vi-2026-12
reviewed_by: ""
---

Tấm bản đồ với các vòng tròn cho thấy những ngôi nhà. Nó không cho thấy ai sống trong đó, hay vì sao. Và khi vài người trong một ngôi nhà ấy mắc bệnh, bản đồ không nói nhà máy có liên quan hay không. Mục này xét cả hai câu hỏi, và câu thứ hai cần đến các con số.

## Ai đã được lựa chọn? {#sec:rtk-who-chose}

::: figure fig:rtk-who-had-the-choice {fig=t4-14-who-had-the-choice width=1}
Hai con đường khiến một gia đình rốt cuộc sống cạnh một nhà máy.
:::

Ở hàng trên của @fig:rtk-who-had-the-choice, gia đình đã ở đó trước. Khi nhà máy đến, giá ngôi nhà giảm, và bây giờ họ bán nhà cũng không đủ tiền mua một ngôi nhà khác. Ở hàng dưới, nhà máy đã ở đó trước. Gia đình đến vì tiền thuê nhà rẻ.

Câu "Họ biết mình dọn đến chỗ nào mà" không hợp với hàng nào cả. Gia đình thứ nhất không dọn đi đâu. Gia đình thứ hai có chọn, nhưng chọn giữa những cánh cửa nào?

::: definition def:rtk-fence-line-community (Cộng đồng sát hàng rào nhà máy) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Cộng đồng sát hàng rào nhà máy** là nhóm người sống gần hàng rào của một nhà máy, gần đến mức tiếng ồn, mùi, các chất thải ra và tai nạn của nhà máy đến với họ trước tiên.
:::

Có thể thấy bằng con số những người này là ai không? Ở Hoa Kỳ, một nghiên cứu đã đặt hai cuốn sổ công khai cạnh nhau, cho 712 nhà máy lớn. Một cuốn nói ai làm việc ở đó. Cuốn kia nói các nhà máy thải ra những gì và ai sống ở nơi những thứ ấy bay tới [@ash2018].

::: figure fig:rtk-shares-at-the-fence {fig=t4-14-shares-at-the-fence width=1}
Ai chịu sự phơi nhiễm, và ai có việc làm? Phần của hai nhóm, tính bằng phần trăm, cho 712 nhà máy lớn ở Hoa Kỳ [@ash2018].
:::

Nếu các nhà máy cho đi bằng những gì họ lấy, thì các cột của một nhóm sẽ cao bằng nhau. Các cột không bằng nhau (@fig:rtk-shares-at-the-fence). Người da đen chịu 17,4 phần trăm sự phơi nhiễm với các chất độc và có 10,8 phần trăm số việc làm. Trong số việc làm được trả lương cao hơn, họ có 6,9 phần trăm. Với người gốc Tây Ban Nha và Mỹ Latinh, bức tranh cũng vậy. Nghiên cứu còn xem những nhà máy gây nhiều rủi ro hơn cho hàng xóm có đem lại nhiều việc làm hơn không, và không thấy dấu hiệu nào như thế.

Chỉ riêng một nơi đã cho thấy điều này còn rõ hơn. Ở hạt St. James, bang Louisiana, 49 phần trăm người dân là người Mỹ gốc Phi. Một nghiên cứu năm 2003 đã xem mười một nhà máy ở đó. Trong nhân viên của các nhà máy ấy, có từ 5 đến 19 phần trăm là người Mỹ gốc Phi [@wikipediacanceralley2026]. Hiệp hội của ngành không đồng ý với những gì người ta nói về vùng này và các bệnh ở đây. Còn phần của mỗi nhóm trong số nhân viên thì là một phép đếm.

## Một trăm thị trấn không có nhà máy {#sec:rtk-hundred-towns}

Bây giờ đến chuyện bệnh tật. Ở một thị trấn cạnh nhà máy, trong một năm có chín người mắc cùng một bệnh. Con số thường gặp cho một thị trấn cỡ này là năm. Gần gấp đôi! Có phải do nhà máy không?

::: example ex:rtk-hundred-towns (Một trăm thị trấn bằng nhau)
*Câu hỏi.* Ở một thị trấn có cỡ cho trước, trung bình mỗi năm có năm người ngẫu nhiên mắc một bệnh. Hãy lấy một trăm thị trấn như thế. Trong một năm, ở bao nhiêu thị trấn có từ chín người trở lên mắc bệnh?

*Kế hoạch.* Cộng định luật cho các sự kiện hiếm với trung bình 5, từ 0 đến 8 ca, rồi lấy phần còn lại (@eq:cha-poisson).

$$ P(9 \text{ trở lên}) = 1 - \sum_{k=0}^{8} \frac{5^k}{k!}\,\mathrm{e}^{-5} = 1 - \qty{0.932}{} = \qty{0.068}{} . $$

Trong một trăm thị trấn có khoảng bảy thị trấn có từ chín ca trở lên.

*Nhìn lại.* Không thị trấn nào trong số này có nhà máy. Nếu bạn đi khắp cả nước để tìm những thị trấn có nhiều ca bệnh, thì năm nào bạn cũng tìm được vài nơi. Năm sau sẽ là những nơi khác.
:::

::: figure fig:rtk-hundred-towns {fig=t4-14-hundred-towns width=1 interactive=rtk-hundred-towns}
Một trăm thị trấn bằng nhau trong một năm, do một chương trình vẽ ra. Các thị trấn màu đỏ có từ chín ca trở lên. Trong hình động, bạn chọn trung bình và giới hạn, rồi chuyển sang năm khác.
:::

Hãy nhìn hai thị trấn cạnh nhau có 10 và 2 ca ở hàng đầu tiên của @fig:rtk-hundred-towns. Nếu sống ở thị trấn thứ nhất, bạn sẽ đặt câu hỏi, và bạn hỏi như thế là đúng. Nhưng chỉ riêng con số thì không thể phân biệt thị trấn của bạn với sáu thị trấn kia.

Trong công việc của các cơ quan y tế, chuyện này có một cái tên: cụm ca bệnh. Một bài tổng quan đã xem lại 428 cuộc điều tra về các cụm ca ung thư ở Hoa Kỳ trong hai mươi năm. Với 72 bệnh ung thư trong số được xem xét, người ta xác nhận là có nhiều ca hơn thường lệ. Ba trong số này có mối liên hệ với một sự phơi nhiễm bị nghi ngờ, và ở một trường hợp người ta tìm ra nguyên nhân rõ ràng [@goodman2012].

Cách người ta tìm ra những cụm như thế có một cái bẫy. Có người thấy các ca bệnh trước, rồi mới vẽ đường ranh giới quanh chúng. Làm vậy giống như bắn vào tường kho thóc rồi vẽ bia quanh các lỗ đạn. Cách làm ngay thẳng là vẽ ranh giới trước, theo bản đồ hay theo quy hoạch của thị trấn. Sau đó mới đếm.

## Mười bảy trong bảy nghìn {#sec:rtk-seventeen}

Còn sau một tai nạn có thật thì sao? Khi ấy, người ta sẽ nghĩ, chính nhà máy đã gây ra, chẳng còn gì phải nghi ngờ.

::: example ex:rtk-seventeen-of-seven-thousand (Một con số nhỏ gánh được bao nhiêu)
*Câu hỏi.* Ba mươi năm sau Bhopal, các nhà nghiên cứu dùng một cuộc khảo sát lớn của Ấn Độ. Trong đó, 17 trên 7031 người đàn ông nói rằng mình đã mắc một bệnh ung thư. Nghiên cứu tìm thấy tỉ lệ cao gấp tám lần ở những người đàn ông sinh trong vòng 100 km quanh Bhopal vào năm 1985, ngay sau vụ rò rỉ [@mccord2023]. Một con số như thế gánh được bao nhiêu?

*Kế hoạch.* Trước hết là độ xê dịch của số đếm. Căn bậc hai của 17 là 4,1 (@eq:cha-root). Vậy cũng cuộc khảo sát ấy, nếu làm lại, có thể dễ dàng tìm thấy 13 hay 21.

Sau đó phải chia 17 ca này ra: sinh năm 1985 hay không, ở gần hay ở xa. Trong mỗi góc của bảng chỉ còn vài ca, mà vài ca thì xê dịch nhiều nhất. Các tác giả đã làm một phép tính thứ hai theo dạng khác. Nó cho hệ số 3,36, với khoảng từ 0,1 đến 111,8.

*Nhìn lại.* Một khoảng như thế chứa cả "ít hơn mười lần", "không khác gì" và "nhiều hơn một trăm lần". Kết quả ấy là lí do để xem kĩ hơn. Nó chưa phải là bằng chứng, và chính các tác giả nói rõ ai đang thiếu: những người đã dọn đi nơi khác, và những người đã chết trước đó.
:::

::: figure fig:rtk-small-numbers {fig=t4-14-small-numbers width=1}
Bên trái là độ xê dịch của 17 ca đặt cạnh độ xê dịch của 170 ca, đã chia cho mười. Bên phải là kết quả thứ hai của nghiên cứu cùng với khoảng của nó [@mccord2023]. Thang bên phải đi theo từng bước gấp mười.
:::

Như vậy có nghĩa là ở Bhopal không xảy ra chuyện gì sao? Không. Chất khí ấy đã làm hại con người, điều này không ai nghi ngờ (@sec:rtk-five-off). Điều còn nghi ngờ là về *một* ảnh hưởng muộn, ở *một* nhóm, trong *một* cuộc khảo sát. Người đọc giỏi không lẫn hai điều này.

## Một nghiên cứu cho thấy được gì? {#sec:rtk-what-a-study}

Một bài tổng quan năm 2026 thu thập các nghiên cứu về công nghiệp và sức khoẻ ở một bang, Louisiana. Bài này tìm được 53 nghiên cứu. Nhiều nghiên cứu trong đó thấy có nhiều bệnh hơn ở gần các nhà máy, tức là thấy một mối liên hệ. Nhưng chỉ 21 trong 53 nghiên cứu có tính đến các nguyên nhân khác. Và các tác giả cảnh báo rằng một nghiên cứu không tìm thấy gì thì ít khi được in hơn [@simon2026].

Bạn muốn thấy những gì trước khi nói "vì"?

- *Ranh giới đã được vẽ trước.*
- *Sự phơi nhiễm đã được đo,* chứ không phải chỉ đo khoảng cách đến hàng rào.
- *Các nguyên nhân khác đã được tính đến,* trước hết là thuốc lá, tuổi, thu nhập và nghề nghiệp.
- *Phơi nhiễm nhiều hơn thì bệnh nhiều hơn,* từng bậc một.
- *Người khác cũng tìm thấy điều đó,* ở một nơi khác.

Hầu như không nghiên cứu nào có đủ cả năm. Thiếu điều nào thì còn để ngỏ một cánh cửa, mà cánh cửa thì có hai phía. Một nghiên cứu thiếu những điều này không cho thấy là nhà máy đã gây ra. *Nó cũng không cho thấy là nhà máy vô hại.* "Chúng tôi không tìm thấy bằng chứng" có thể nghĩa là chẳng có gì. Nó cũng có thể nghĩa là chưa ai tìm đủ kĩ. Hãy hỏi xem nghiên cứu ấy đáng ra thấy được một ảnh hưởng lớn cỡ nào.

Vậy có nhiều bệnh hơn cạnh một nhà máy là lí do để xem xét. Và không cần đợi đến nghiên cứu cuối cùng mới sửa một cái van bị rò.

> *Sức khoẻ của chính bạn* không phải là câu hỏi cho cuốn sách này. Nếu bạn thấy không khoẻ, hoặc lo lắng về nơi mình sống, hãy nói chuyện với bác sĩ, và cho bác sĩ biết bạn sống và làm việc ở đâu.

::: check chk:who-lives-at-the-fence
1. Một tờ báo viết: "Thị trấn cạnh nhà máy có tám ca thay vì năm. Nhà máy làm người ta mắc bệnh." Hãy kể hai lí do để thận trọng.
2. Hãng ấy đáp: "Chưa nghiên cứu nào chứng minh là có hại, vậy là không có hại." Câu này sai ở đâu?
3. Một thị trấn trung bình có 100 ca một năm. Năm nay có 180 ca. Chuyện này có giống 9 thay vì 5 không?
4. Trong @fig:rtk-shares-at-the-fence, phần phơi nhiễm của người da đen lớn gấp mấy lần phần của họ trong số việc làm được trả lương cao hơn?
:::

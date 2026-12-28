---
title: Từ một số đếm đến tuổi carbon phóng xạ
source: content/P10-nuclear-and-radiochemistry/07-reading-old-things/02-a-count-becomes-a-radiocarbon-age.md
source_hash: 5cae7717
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao đi từ những tiếng tích của một máy đếm đến một tuổi tính bằng năm? Bằng ba bước: một số đếm, một tỉ lệ, và một tuổi. Bước thứ ba có một điều bất ngờ. Trong đó các phòng thí nghiệm dùng một chu kì bán rã mà họ biết là sai hai phần trăm. Họ cố ý làm vậy, và chẳng hại gì.

## Các nguyên tử ấy từ đâu đến {#sec:old-from-the-air}

Các hạt từ vũ trụ va vào không khí ở trên cao và làm các neutron bật ra. Một neutron gặp một hạt nhân nitrogen (nitơ), và một proton bị phóng ra:
$$ {}^{14}_{7}\mathrm N + {}^{1}_{0}\mathrm n \to {}^{14}_{6}\mathrm C + {}^{1}_{1}\mathrm p . $$ {#eq:old-made-in-the-air}
Carbon mới cháy thành carbon dioxide và trộn lẫn với tất cả phần còn lại. Cây cối lấy nó vào, và động vật ăn cây cối (@fig:old-from-air-to-bone).

::: figure fig:old-from-air-to-bone {fig=p10-07-from-air-to-bone width=1}
Đường đi của carbon-14 từ không khí đến một mẩu xương. Sinh vật sống trao đổi carbon với không khí. Khi một sinh vật chết, việc trao đổi ngừng lại, và các nguyên tử lần lượt trở về nitrogen.
:::

::: example ex:old-libby (Vào bao nhiêu thì phải ra bấy nhiêu)
*Câu hỏi.* Trong bài giảng năm 1960, Willard Libby làm một phép tính mà ai cũng kiểm tra được. Trên mỗi xentimét vuông của Trái Đất, trong mỗi giây có khoảng 2 neutron biến thành carbon-14. Dưới chính xentimét vuông ấy có 8,5 g carbon tham gia vào sự trao đổi, và phần lớn số đó hoà tan trong biển [@nobellibby1960]. Một gam carbon sống phải cho bao nhiêu phân rã trong một phút?

*Ý tưởng.* Nếu việc này đã diễn ra lâu hơn một chu kì bán rã nhiều lần, thì số nguyên tử phân rã bằng số nguyên tử được tạo ra.

*Phép tính.* Hai phân rã trong mỗi giây cho 8,5 g là
$$ \frac{\qty{2.0}{}\times60}{\qty{8.5}{}} = 14 \text{ phân rã trong một phút và một gam.} $$

*So sánh.* Ông đã đo các sinh vật sống từ khắp Trái Đất và được 15,3. Chính ông nói rằng hai số ấy khớp nhau trong khoảng mười phần trăm. Một ước lượng thô như vậy về kho carbon không hứa được hơn thế.

*Nhìn lại.* Trong phép tính này không có gì được chỉnh cho khớp. Các neutron được đếm ở trên cao trong không khí, lượng carbon được ước lượng từ biển, còn những tiếng tích đến từ gỗ. *Ba thứ chẳng biết gì về nhau đã cho cùng một con số.* Điều đó cho Libby biết rằng đồng hồ của ông xuất phát từ một mức ổn định.
:::

## Một phần nghìn tỉ {#sec:old-one-in-a-trillion}

Mười bốn phân rã trong một phút nghe có vẻ dồi dào. Có bao nhiêu nguyên tử đứng đằng sau chúng?

::: example ex:old-one-in-a-trillion (Carbon-14 hiếm đến mức nào?)
*Câu hỏi.* Một gam carbon sống cho 14 phân rã mỗi phút. Trong đó có bao nhiêu nguyên tử carbon-14, và chúng chiếm phần nào của tất cả các nguyên tử?

*Số phân rã trong một giây.* $14/60 = 0{,}233$ trong mỗi giây.

*Xác suất.* Chu kì bán rã là 5700 năm, tức $1{,}80\times10^{11}$ s. Vậy $\lambda = \ln 2/(1{,}80\times10^{11}\ \mathrm s) = 3{,}85\times10^{-12}$ trong mỗi giây.

*Số nguyên tử.* $N = 0{,}233/(3{,}85\times10^{-12}) = 6{,}1\times10^{10}$.

*Tất cả các nguyên tử.* Một gam carbon có $6{,}022\times10^{23}/12{,}01 = 5{,}01\times10^{22}$ nguyên tử.

*Tỉ lệ.* $6{,}1\times10^{10}/5{,}01\times10^{22} = 1{,}2\times10^{-12}$. Tức là một nguyên tử trong 800 tỉ nguyên tử.

*Nhìn lại.* Sáu mươi tỉ nguyên tử đang chờ, và cứ bốn giây thì một trong số chúng phân rã. *Một máy đếm phân rã hầu như chẳng thấy gì trong số những thứ có ở đó.*
:::

::: figure fig:old-one-in-a-trillion {fig=p10-07-one-in-a-trillion width=1}
Số nguyên tử của mỗi đồng vị trong một gam carbon sống. Mỗi bước trên trục là một hệ số 100 000.
:::

@fig:old-one-in-a-trillion cho thấy vì sao việc này khó. Nó cũng chỉ ra một lối thoát. Đừng đợi các nguyên tử phân rã. *Hãy đếm chúng.* Từ cuối những năm 1970, đã có những cỗ máy làm được việc ấy. Chúng biến carbon thành một chùm ion rồi xếp các ion theo khối lượng. Một máy đếm phân rã cần hàng gam vật liệu. Một cỗ máy đếm nguyên tử chỉ cần nửa miligam carbon là đủ [@wikipediaradiocarbon2026]. Vì vậy ngày nay bảo tàng chỉ cho một sợi chỉ, ở chỗ mà ngày trước họ phải cho cả một ống tay áo. Cỗ máy ấy làm việc ra sao là chuyện của Tập A5. Trong chương này, cả hai cách đều kết thúc ở cùng một con số.

## Phần còn lại {#sec:old-share}

Không phòng thí nghiệm nào tính xem mẫu *đã từng có* bao nhiêu nguyên tử hay bao nhiêu phân rã. Có quá nhiều điều không biết: phần mà máy đếm nhìn thấy, những mất mát dọc đường. Thay vào đó, họ đo hai thứ trong cùng một máy, trong cùng một ngày: mẫu và một *mẫu chuẩn*. Cái không biết thì như nhau ở cả hai, và nó triệt tiêu trong thương số. Bạn đã quen mẹo này từ mọi lần hiệu chuẩn (@sec:cal-order).

::: figure fig:old-check-age-from-share {fig=p10-07-check-age-from-share width=1}
Bốn mẫu và mẫu chuẩn, được đếm trong cùng một cỗ máy tự nghĩ ra. Số đếm nền đã được trừ.
:::

Mẫu chuẩn là một mẻ acid oxalic mà ngày trước một viện quốc gia đã cho làm từ một vụ củ cải đường. Mọi phòng thí nghiệm đều quy về nó. Con số được tính là 1 thì do thoả thuận: đó là tỉ lệ mà carbon của cây cối năm 1950 *lẽ ra* có, nếu không ai từng đốt than và không ai từng thử bom [@wikipediaradiocarboncalculation2026]. Vậy ta viết
$$ F = \frac{r_\text{mẫu}}{r_\text{mẫu chuẩn}} , $$ {#eq:old-share}
trong đó cả hai là tốc độ đếm thực, đã trừ số đếm nền. Một mẫu chuẩn thứ hai, hoặc chính mẫu chuẩn ấy đo lại lần nữa, cho biết cỗ máy có trôi đi không. Các đồng vị của mẫu cũng cần một phép hiệu chỉnh nhỏ, vì cây không lấy mọi loại carbon vào như nhau. Trong chương này việc ấy đã được làm sẵn cho bạn, còn Tập E10 chỉ ra cách làm.

## Từ tỉ lệ đến tuổi {#sec:old-share-to-age}

Bây giờ định luật phân rã làm phần việc của nó. Nếu mẫu bắt đầu với $F = 1$ và không có gì đi vào hay đi ra, thì $F = \mathrm e^{-t/\tau}$, vậy $t = -\tau\ln F$. Ở đây phải dùng thời gian sống trung bình nào?

::: definition def:old-radiocarbon-age (Tuổi carbon phóng xạ) {lean="none: một quy tắc của các phòng thí nghiệm"}
**Tuổi carbon phóng xạ** của một mẫu có tỉ lệ $F$ là
$$ t_\mathrm{BP} = -8033\,\ln F , $$ {#eq:old-radiocarbon-age}
tính bằng năm, kèm hai chữ BP. Số 8033 là 5568 chia cho $\ln 2$. BP viết tắt cụm tiếng Anh *before present*, nghĩa là trước hiện tại, và theo thoả thuận thì hiện tại là năm 1950.
:::

::: figure fig:old-three-half-lives {fig=p10-07-three-half-lives width=1}
Ba chu kì bán rã của cùng một nuclit, và mỗi số dùng để làm gì.
:::

Hãy nhìn ba con số trong @fig:old-three-half-lives. Năm 1950, giá trị tốt nhất là 5568 ± 30 năm. Đó là trung bình của ba phép đo thời ấy [@nobellibby1960]. Công việc về sau cho 5730, con số vẫn còn đứng trong nhiều cuốn sách [@usgsclocks2001]. Các bảng ngày nay ghi 5700 ± 30 [@iaealivechart2026]. Đến lúc đó, hàng nghìn tuổi đã được in ra với con số đầu tiên. Có nên sửa tất cả, rồi lại sửa mỗi lần có một giá trị tốt hơn không?

Các phòng thí nghiệm quyết định giữ mãi con số cũ. *Họ coi nó là một quy tắc, chứ không còn là một khẳng định về tự nhiên.* Một chiều dài tính bằng foot không sai chỉ vì foot chẳng phải là một đơn vị của tự nhiên. Và sai số ấy tự biến mất ở bước tiếp theo. Bởi vì đường cong đổi một tuổi như thế thành năm cũng được làm ra với chính số 8033 ấy. *Nếu bạn dùng cùng một cây thước sai hai lần, một lần cho mẫu và một lần cho thang đo, thì cái sai của nó tự rút lui.*

Vậy một tuổi carbon phóng xạ không phải là tuổi tính bằng năm. Nó là một cách viết một tỉ lệ. Đó là lí do có hai chữ cái ấy: "2250 BP" nói $F = 0{,}7557$, và không nói gì khác. Đừng bao giờ viết nó thành "2250 năm trước".

::: example ex:old-half-of-it (Một nửa)
*Câu hỏi.* Một mẫu có đúng một nửa lượng carbon phóng xạ của mẫu chuẩn. Tuổi carbon phóng xạ của nó là bao nhiêu, và cây đã chết cách đây bao lâu?

*Tuổi.* $-8033\times\ln 0{,}5 = 5568$ BP.

*Thời gian.* Nếu không khí lúc nào cũng như nhau, thì cây đã chết cách đây 5700 năm, vì các nguyên tử cần chừng ấy thời gian. Hai số lệch nhau 132 năm.

*Nhìn lại.* Phòng thí nghiệm có sai 132 năm không? Có, nếu họ bán "5568 BP" như một thời gian. Họ không làm vậy. Và không khí đã *không* lúc nào cũng như nhau. Với một tỉ lệ bằng một nửa, đường cong thật cho khoảng 6350 năm lịch. Không số nào trong hai số kia là câu trả lời.
:::

## Độ không chắc {#sec:old-doubt-of-an-age}

Một tuổi không kèm độ không chắc thì không dùng được. Độ không chắc từ đâu mà có? Từ số đếm. Tỉ lệ là thương của hai tốc độ đếm thực, nên độ không chắc tương đối của nó được làm từ độ không chắc của chúng, cộng dưới dạng bình phương (@eq:prp-relative). Nó đi qua lôgarit như thế nào? Khi $F$ thay đổi một chút là $u(F)$, thì $\ln F$ thay đổi $u(F)/F$. Vậy
$$ u(t_\mathrm{BP}) = 8033\,\frac{u(F)}{F} . $$ {#eq:old-doubt}

*Một phần trăm không chắc trong tỉ lệ là 80 năm, với mọi tuổi.* Đó là con số cần nhớ. Muốn đạt 25 năm, bạn cần 0,31 phần trăm, tức là hơn 100 000 tiếng đếm. Đếm gấp bốn thì độ không chắc còn một nửa.

::: figure fig:old-share-to-age {fig=p10-07-share-to-age width=1 interactive=old-share-to-age}
Từ tỉ lệ đến tuổi. Một dải ±0,003 của tỉ lệ được đặt lên đường cong ở ba chỗ. Trên màn hình, một thanh trượt làm tỉ lệ thay đổi. Mô hình.
:::

@fig:old-share-to-age cho thấy cùng điều ấy với một bước cố định của tỉ lệ. Một cỗ máy đo $F$ chính xác đến ±0,003 cho ±24 năm khi mẫu còn trẻ. Ở $F = 0{,}10$, cũng bước ấy là ±241 năm. Ở $F = 0{,}01$ thì là hàng nghìn năm. Một mẫu già còn lại ít nguyên tử, và so với chúng thì một sai lệch nhỏ đã là lớn. Gần 50 000 năm thì phương pháp này dừng lại. Ở đó còn lại chưa đến ba phần nghìn, và mỗi lần đo mẫu trắng của cỗ máy cũng hiện ra chừng ấy.

::: check chk:age-from-share
1. Hãy đọc bốn tốc độ đếm trong @fig:old-check-age-from-share. Hãy tính $F$ và tuổi carbon phóng xạ của mỗi mẫu.
2. Một phòng thí nghiệm báo cáo $F = 0{,}7000 \pm 0{,}0035$. Tuổi và độ không chắc của nó là bao nhiêu?
3. Một sinh viên dùng 5700 năm thay cho 5568 và lấy làm tự hào. Các tuổi của anh ấy già hơn bao nhiêu phần trăm? Vì sao kết quả của anh ấy sẽ không khớp với đường cong của mục sau?
4. Một chiếc lá ngày nay có $F$ hơi lớn hơn 1. @eq:old-radiocarbon-age sẽ cho gì, và bạn kết luận gì về "lúc đầu" của chiếc lá này?
:::

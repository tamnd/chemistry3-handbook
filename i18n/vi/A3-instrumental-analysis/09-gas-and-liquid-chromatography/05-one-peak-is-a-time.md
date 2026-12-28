---
title: Một pic là một thời gian
source: content/A3-instrumental-analysis/09-gas-and-liquid-chromatography/05-one-peak-is-a-time.md
source_hash: d10374c9
translator: agent:vi-2026-12
reviewed_by: ""
---

Màn hình ghi 3,4 phút, và chương trình ghi "caffeine". Máy đã thấy gì, và ai đó đã đưa gì vào chương trình?

## Khi nào, chứ không phải chất gì {#sec:clm-when}

Đầu dò thấy có *một thứ gì đó* đến ở phút 3,4 và hấp thụ ánh sáng. Chỉ thế thôi. Cái tên thì lấy từ một danh sách: sáng nay, một mẫu caffeine đã biết ra ở phút 3,4. Vậy câu trung thực là "Đã có một chất đi ra, chất này trong cột này cư xử giống caffeine." Bạn đã quen loại câu này từ các vết của Chương 8.

::: figure fig:clm-two-under {fig=a3-09-two-under-one-hill width=1}
Hai chất và tổng của chúng, theo một mô hình. Đầu dò chỉ cho thấy đường đậm.
:::

Chuyện có thể tệ đến đâu? Hãy nhìn @fig:clm-two-under. Đường đậm có một đỉnh và trơn tru. Bên dưới nó là hai chất với độ phân giải 0,40. Nhìn đường này, không ai nói được là có hai chất, mà chất thứ hai lại góp một phần ba diện tích.

Cái gì giúp được? *Hỏi thêm một câu khác.* Đó có thể là một đầu dò biết nhiều hơn, hoặc một cột thứ hai với hoá học khác.

::: figure fig:clm-another {fig=a3-09-another-column-tells width=1}
Ngọn đồi của cột thứ nhất tách thành hai trên cột thứ hai có chất nhồi khác, theo một mô hình.
:::

Nếu hai chất ngồi lâu như nhau trong cột thứ nhất, chẳng có lí do gì để chúng lại như thế trong cột thứ hai (@fig:clm-another). Nếu ngọn đồi vẫn là một ngọn đồi, câu nói của bạn đã mạnh hơn. Nhưng nó chưa thành bằng chứng chắc chắn. Vậy một pic chứng tỏ được điều gì? Nó chứng tỏ *cái gì không có mặt*. Nếu caffeine ra ở phút 3,4 và mẫu không cho gì ở thời gian ấy, thì mẫu không có caffeine, tính đến lượng nhỏ nhất mà máy nhìn thấy được. Đây là một câu mạnh, và nhiều phép kiểm tra thực phẩm sống nhờ nó.

## Diện tích cho biết lượng chất {#sec:clm-area}

Lượng chất là bao nhiêu? *Diện tích* của một pic tăng theo lượng chất, chừng nào đầu dò còn đáp ứng như thế. Sao không lấy chiều cao? Vì một pic ra muộn hơn thì thấp hơn và rộng hơn, mà vẫn chứa cùng một lượng. Diện tích không bận tâm đến chuyện đó.

Với một ngọn đồi chuẩn, diện tích bằng $1{,}064$ nhân chiều cao nhân bề rộng ở nửa chiều cao. Pic furan của @ex:clm-furan cao 117 340 đơn vị, nên ta được $1{,}064 \times 117\,340 \times 0{,}0907 = 11\,300$. Cộng tất cả các số đọc lại thì được 11 700. Chênh lệch 3 phần trăm không phải là tính nhầm. Pic có một cái đuôi, và quy tắc đơn giản kia không biết gì về nó.

::: figure fig:clm-tail {fig=a3-09-area-with-a-tail width=1}
Một pic có đuôi và hai đường nền, theo một mô hình. Dải gạch chéo chiếm 6 phần trăm diện tích.
:::

Một pic có đuôi thì kết thúc ở đâu? Chương trình phải vẽ đường nền ở một chỗ nào đó (@fig:clm-tail). Một trong hai đường trong hình cắt mất một dải ở chân, và kết quả thay đổi 6 phần trăm. Không đường nào là đường đúng. Nhưng có một quy tắc: *mọi pic trong cùng một ngày được xử lí như nhau*, cả chất chuẩn lẫn mẫu. Khi đó phần lớn ảnh hưởng của sự lựa chọn sẽ triệt tiêu.

## Một người bạn đi cùng {#sec:clm-friend}

Không có hai giọt nào to đúng bằng nhau. Nếu một lần bơm mẫu nhỏ hơn 5 phần trăm thì mọi diện tích đều nhỏ hơn 5 phần trăm, và chẳng ai nhận ra. Làm sao bắt được lỗi ấy?

::: figure fig:clm-standard-inside {fig=a3-09-standard-inside width=1}
Hai lần bơm cùng một mẫu, theo một mô hình. Lần thứ hai ít hơn một phần mười. Các diện tích thay đổi, còn tỉ số của chúng thì không.
:::

Bạn đã biết mẹo này từ Tập A1: chất nội chuẩn (@def:cal-internal-standard). Ngay từ đầu, một lượng đã biết của một chất khác được cho vào mỗi mẫu. Chất cần đo chịu gì thì nó chịu nấy. Trong @fig:clm-standard-inside, các diện tích giảm từ 500 và 400 xuống 450 và 360, còn tỉ số cả hai lần đều là 1,25. Người bạn này phải có chỗ riêng trên trục thời gian, và tự nhiên không được có sẵn trong mẫu.

## Khi đầu dò hét lên {#sec:clm-top}

::: figure fig:clm-real {fig=a3-09-real-chromatogram width=1}
Một sắc kí đồ thật với 0,10 mg/mL một chất furan, lấy từ một bản ghi mở. Pic khổng lồ đầu tiên có đỉnh phẳng như trần nhà, còn ngọn đồi nhỏ ở phút 4,93 là chất furan.
:::

Đây là bản ghi đã cho ta @ex:clm-furan, và @fig:clm-real vẽ toàn bộ bản ghi ấy [@fischer2023]. Furan là hợp chất có một vòng nhỏ chứa một oxygen, và chất furan ở đây mang cái tên dài 3-acetamido-5-acetylfuran. Hợp chất đơn giản nhất của họ này dễ cháy, có hại và có thể gây ung thư [@pubchem2026], nên không ai coi thường một chất họ hàng của nó. Đứng trước nó là một pic khổng lồ có đỉnh phẳng.

::: example ex:clm-top-of-the-scale (Trần không phải là pic)
*Từ 2,36 đến 2,88 phút, bản ghi có 50 số đọc liền nhau, và số nào cũng là 3 820 587. Đây có phải là một dòng đều đặn của một chất không?*

*Lời giải.* Không dòng nào đều đến thế. Ở những đoạn yên tĩnh của bản ghi này, các số đọc run chừng mười đơn vị. Ở đây chúng không run chút nào, năm mươi lần liền. Vậy con số này không đến từ mẫu. Nó là mức cao nhất trên thang đo của đầu dò.

*Kiểm tra.* Pic furan cao 117 340 đơn vị. Cái trần cao gấp 33 lần thế, và không ai biết ngọn đồi thật còn vượt lên quá trần bao xa.
:::

Diện tích dưới một cái trần không có giá trị gì. Phần bị mất không phải là nhỏ, mà là *không biết được*. Điều ta có thể làm là đưa vào ít mẫu hơn.

## Từ một diện tích đến một cốc trà {#sec:clm-cup}

::: example ex:clm-tea-in-a-cup (Caffeine trong trà xanh)
*Một nghiên cứu ở Istanbul mua sáu loại trà và đo caffeine bằng một cột sắc kí lỏng. Trung bình của mười hai loại trà xanh nằm giữa 11 và 28 mg trong 200 mL, tuỳ theo nước nóng đến đâu và ngâm bao lâu. Giới hạn phát hiện của phương pháp là 0,13 mg/L [@ayakdas2025]. Giới hạn ấy có gây khó khăn không?*

*Lời giải.* Một lít gấp năm lần 200 mL, nên các trung bình là từ 55 đến 140 mg/L. Ngay cả trung bình thấp nhất cũng gấp khoảng 420 lần giới hạn.

*Kiểm tra.* $55/0{,}13 = 423$. Pha loãng thứ trà ấy một trăm lần thì vẫn còn nhìn thấy caffeine.
:::

Vậy cái gì giới hạn câu trả lời? Cũng nghiên cứu ấy pha mỗi loại trà hai lần, và hai lần pha khác nhau với độ phân tán 13 phần trăm. Từ loại trà xanh này sang loại khác, độ phân tán là 64 phần trăm, với nước 80 °C và hai phút ngâm. Máy tốt hơn thế nhiều. Vậy chính *lá trà* quyết định con số tốt đến đâu. Bạn đã gặp điều này ở Tập A1: sai số lớn nhất đứng phía trước cái máy, và nó đeo tạp dề.

::: figure fig:clm-check-proves {fig=a3-09-check-what-it-proves width=1}
Một sắc kí đồ của một thứ đồ uống, kèm thời gian của một chất đã biết, theo một mô hình. Dùng cho @chk:clm-proves.
:::

::: check chk:clm-proves
1. Chất đã biết X ra ở phút 5,0. Những câu nào sau đây về @fig:clm-check-proves là được phép nói? (i) "Đồ uống này có X." (ii) "Đồ uống này có thể có X." (iii) "Chất Y, vốn ra ở phút 7,0, không có mặt, tính đến giới hạn của máy."
2. Làm sao để câu (i) chắc chắn hơn?
3. Một pic cao 100 đơn vị và rộng 0,20 phút ở nửa chiều cao. Tính diện tích của nó. Sau đó, cùng lượng chất ấy ra muộn hơn và rộng 0,40 phút. Nó cao bao nhiêu?
4. Chất cần đo có diện tích 330 và chất nội chuẩn 300. Ở lần bơm mẫu thứ hai, chất nội chuẩn có 270. Bạn dự đoán chất cần đo có bao nhiêu?
:::

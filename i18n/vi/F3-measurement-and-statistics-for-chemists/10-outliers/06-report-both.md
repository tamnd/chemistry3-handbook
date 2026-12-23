---
title: Báo cáo cả hai
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/06-report-both.md
source_hash: 4018fb1d
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy trở lại với uỷ ban và bột mì của họ. Ngày làm việc sắp hết. Trên bàn bạn có 24 kết quả, một trong số đó là 28,95, và không có quyển sổ nào giải thích nó. Bạn viết gì?

Dù bạn quyết định thế nào, có ba điều vẫn đúng. Giá trị ấy đã được đo. Bạn không biết vì sao nó cao như vậy. Và người đọc báo cáo của bạn không thể hỏi lại bột mì được nữa.

## Giá trị ấy ở lại trong bảng {#sec:odd-stays}

Một kết quả không được dùng thì vẫn là một kết quả. Nó ở lại trong bảng, đúng chỗ của nó, kèm một dấu, và dấu ấy dẫn đến một dòng nói rõ đã làm gì và vì sao. @fig:odd-line-in-the-report có một ví dụ.

::: figure fig:odd-line-in-the-report {fig=f3-10-line-in-the-report width=0.9}
Một phần của bảng trong một bản báo cáo. Giá trị trong ngoặc không được dùng cho trung bình, và lời chú nói rõ điều đó. Sáu giá trị là các vị trí từ 14 đến 19 của bảng bột mì. Dữ liệu: [@possolo2015, example E22].
:::

Trong lời chú phải có ba sự thật: có một giá trị bị để ra ngoài, theo quy tắc nào, và bạn có tìm được nguyên nhân không. "Không tìm thấy nguyên nhân" cũng là một sự thật, và là một sự thật trung thực. Sau đó mới đến kết quả, kèm số lượng số đọc làm ra nó:

*Đồng trong bột mì: 3,21 µg/g với độ không đảm bảo đo chuẩn 0,14 µg/g, trung bình của 23 trên 24 kết quả. Một kết quả, 28,95 µg/g, không được dùng (phép thử Grubbs, 5 phần trăm). Không tìm thấy nguyên nhân. Nếu có nó thì trung bình là 4,28 µg/g và độ không đảm bảo là 1,08 µg/g.*

Chỉ cần bốn câu, và người đọc nào không đồng ý với bạn cũng có thể từ đó đi theo đường của mình.

## Bốn cách, một loại bột {#sec:odd-four-ways}

Chọn cách nào thì khác nhau bao nhiêu? Hãy thử tất cả.

::: example ex:odd-four-ways (Bột mì, bốn lần)
Hãy cho lượng đồng trong bột mì theo bốn quy tắc, mỗi lần kèm độ không đảm bảo đo chuẩn.

| quy tắc | $N$ | kết quả, µg/g | độ không đảm bảo, µg/g |
| --- | --- | --- | --- |
| giữ tất cả, trung bình | 24 | 4,28 | 1,08 |
| không có 28,95, trung bình | 23 | 3,21 | 0,14 |
| không có 28,95 và 5,28, trung bình | 22 | 3,11 | 0,11 |
| giữ tất cả, trung vị | 24 | 3,39 | 0,13 |

Số 0,13 đến từ quy tắc cho hình chuông. Bột mì này không phải là hình chuông, và trong @lab:odd-flour một máy tính tìm ra 0,19.

Trung bình của cả 24 đứng riêng ra. Ba số kia nằm gần nhau hơn nhiều, nhưng chúng không nói cùng một điều. Từ số thấp nhất đến số cao nhất là 0,27 µg/g, gấp khoảng hai lần độ không đảm bảo mà mỗi số tự ghi. Vậy một phần điều chưa chắc về loại bột này đến từ việc chọn quy tắc, và không dòng nào của bảng cho thấy phần ấy (@fig:odd-both-results). Nếu bạn chỉ báo cáo một dòng, người đọc không bao giờ biết về phần đó.
:::

::: figure fig:odd-both-results {fig=f3-10-both-results width=0.95}
Cùng 24 kết quả sau năm cách xử lí, mỗi cách kèm một độ không đảm bảo đo chuẩn. Cách thứ năm là của NIST. Dữ liệu: [@possolo2015, example E22].
:::

Trong hình có một cách thứ năm. Chính uỷ ban đã khuyên dùng một phương pháp mà trong đó giá trị nằm xa vẫn giữ lá phiếu của nó, nhưng lá phiếu có giới hạn: quá một khoảng cách nào đó, nó không kéo mạnh hơn một giá trị ở gần hơn. NIST đã làm thế với 24 kết quả và tìm được 3,21 µg/g, với độ không đảm bảo 0,14 µg/g [@possolo2015, example E22]. Con số này gần đúng bằng con số bạn được khi không có 28,95. Khác nhau ở chỗ không ai phải quyết định gì.

Khi mọi cách đều hợp nhau, hãy lấy cách bạn đã định trước và nhắc đến các cách kia trong nửa câu. Khi chúng không hợp nhau thì chính điều đó là kết quả của bạn: câu trả lời phụ thuộc vào một giá trị. Khi ấy bước tiếp theo không phải là tính toán. Nhà hoá học cân một mẫu mới.

## Khi giá trị nằm xa chính là câu trả lời {#sec:odd-far-is-true}

Một người đãi vàng lấy mười túi cát từ một con sông (@fig:odd-not-the-sample). Trong chín túi, ông không tìm thấy chút vàng nào. Một túi có một hạt 0,3 g. Trung vị của mười túi là 0, và phép thử Grubbs đánh dấu túi thứ mười. Ông có nên về nhà không?

::: figure fig:odd-not-the-sample {fig=f3-10-not-the-sample width=1}
Mười túi từ một con sông, mọi con số đều do chúng tôi đặt ra. Giá trị nằm xa không phải là lỗi. Tất cả vàng của mười túi nằm trong đó.
:::

Người đãi vàng không hỏi một túi tiêu biểu trông thế nào. Ông hỏi một nghìn túi cho ông bao nhiêu vàng. Với câu hỏi ấy, trung bình của cả mười túi là con số đúng: 0,03 g mỗi túi, kèm một độ không đảm bảo lớn, vì nó phụ thuộc vào đúng một hạt. Ai để túi thứ mười ra ngoài thì báo cáo một con sông không có vàng.

Chuyện ấy cũng xảy ra với cái giếng duy nhất trong làng có quá nhiều arsenic, hay với viên thuốc duy nhất trong hộp chứa liều gấp đôi. Trung vị mô tả những cái khác. Với người uống nước giếng ấy, giá trị nằm xa mới là giá trị đáng kể. Vậy trước khi chọn giữa trung bình và trung vị, hãy hỏi con số dùng để làm gì. @fig:odd-what-to-do xếp mọi bước của chương này theo đúng thứ tự.

::: figure fig:odd-what-to-do {fig=f3-10-what-to-do width=1}
Phải làm gì với một giá trị nằm xa, theo thứ tự. Tính toán đứng ở bước thứ ba. Trường hợp nào giá trị ấy cũng ở lại trong bảng.
:::

::: check chk:report-both
1. Ở đây còn thiếu gì? "Trung bình các thể tích chuẩn độ: 20,13 mL. Đã loại một giá trị bất thường."
2. Bạn báo cáo trung vị và giữ mọi giá trị. Bạn có còn phải nhắc đến giá trị nằm xa không?
3. Mười mẫu nước hồ có từ 2 đến 4 µg chì trong một lít, và thêm một mẫu có 60. Với câu hỏi nào thì bạn dùng trung vị, và với câu hỏi nào thì bạn quay lại cái hồ?
:::

Khi vào chương này, bạn có ba câu trả lời để chọn: gạch bỏ, giữ lại, sửa lại. Đến đây bạn sẽ không làm cách nào trong ba cách ấy một cách lặng lẽ nữa. Bạn giữ 28,95 trong bảng, tìm nguyên nhân của nó, báo cáo kết quả khi có nó và khi không có nó, rồi nói bạn tin kết quả nào. Và bạn nói cho người đọc biết điều bạn không biết.

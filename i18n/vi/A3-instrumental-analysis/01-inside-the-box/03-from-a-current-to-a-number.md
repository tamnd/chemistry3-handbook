---
title: Từ dòng điện đến con số
source: content/A3-instrumental-analysis/01-inside-the-box/03-from-a-current-to-a-number.md
source_hash: b832c8aa
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái nhiệt kế trên tường chỉ 21,4 °C suốt buổi sáng. Đến mười một giờ nó nhảy lên 21,5 °C. Căn phòng có nhảy không? Không. Phòng vẫn ấm dần lên suốt thời gian ấy, mỗi phút một chút. *Căn phòng* đi lên một con dốc, còn *con số* đi lên một cầu thang.

## Cầu thang {#sec:ins-stairs}

Cho đến giờ, tín hiệu của chúng ta có thể lớn bao nhiêu tuỳ ý. Dòng điện \qty{0.2823}{\micro A} cũng tốt như dòng điện \qty{0.2824}{\micro A}. Nhưng màn hình, bộ nhớ và chương trình thì cần số nguyên. Bộ phận làm ra chúng là *bộ số hoá*. Nó nhận một điện áp và cho biết điện áp ấy nằm ở bậc nào của một cầu thang (@fig:ins-voltage-steps).

::: figure fig:ins-voltage-steps {fig=a3-01-voltage-in-steps width=1}

Một điện áp tăng đều, và điều mà một bộ số hoá có tám bậc làm ra từ nó. Giữa hai bậc, bộ số hoá không nói thêm điều gì mới.

:::

Có bao nhiêu bậc? Một bộ số hoá $n$ bit đếm bằng $n$ chữ số, mỗi chữ số là 0 hoặc 1, nên nó có $2^n$ con số khác nhau. Gọi $U$ là khoảng đo, từ điện áp thấp nhất đến điện áp cao nhất của nó, thì một bậc là

$$ \Delta U = \frac{U}{2^n} . $$ {#eq:ins-step}

| Số bit $n$ | Số bậc $2^n$ | Một bậc của khoảng \qty{5}{V} | Một bậc so với cả khoảng |
| ---: | ---: | ---: | ---: |
| 8 | 256 | \qty{20}{mV} | 0,4 % |
| 10 | 1024 | \qty{4.9}{mV} | 0,1 % |
| 12 | 4096 | \qty{1.2}{mV} | 0,02 % |
| 16 | 65 536 | \qty{76}{\micro V} | 0,0015 % |

Thêm một bit là mỗi bậc bị cắt làm đôi. Hãy kéo thanh trượt của @fig:ins-steps-by-bits và xem đến bao nhiêu bit thì mắt bạn chịu thua. Trong lúc ấy, điện áp không hề thay đổi.

::: figure fig:ins-steps-by-bits {fig=a3-01-steps-by-bits interactive=steps-by-bits width=1}

Một làn sóng chậm, được đọc bằng 3, 6 và 10 bit. Trên trang web, bạn chọn số bit, và dòng kết quả cho biết một bậc lớn bao nhiêu và cầu thang có thể gây ra sai số lớn nhất là bao nhiêu.

:::

## Tín hiệu nhỏ trên một cầu thang lớn {#sec:ins-few-steps}

Mười sáu bit nghe như thừa đủ. Nhưng số bậc ghi trong tờ thông số thuộc về *cả* khoảng đo. Với bạn, điều quan trọng là tín hiệu của bạn dùng được bao nhiêu bậc.

::: example ex:ins-steps (Hai mươi bậc cho tất cả)

Một bộ số hoá có 10 bit và khoảng đo từ 0 đến \qty{5}{V}. Dải tín hiệu mà bạn quan tâm chỉ cao \qty{0.1}{V}. Nó được vẽ bằng bao nhiêu bậc? Một bộ khuếch đại đặt trước bộ số hoá thay đổi điều gì?

*Lời giải.* Một bậc là $\qty{5}{V}/1024 = \qty{4.9}{mV}$. Dải tín hiệu có $\qty{0.1}{V}/\qty{4.9}{mV} = 20$ bậc. Nếu một bộ khuếch đại làm điện áp lớn gấp 50 lần thì dải ấy cao \qty{5}{V} và dùng hết 1024 bậc.

*Kiểm tra.* Dải tín hiệu bằng 2 phần trăm của khoảng đo, và 2 phần trăm của 1024 là 20. Bộ khuếch đại phải đứng *trước* bộ số hoá. Ở phía sau, một chương trình vẫn nhân được với 50, nhưng khi ấy các con số đi 0, 50, 100, 150. Các bậc chỉ cao lên thôi.

:::

::: figure fig:ins-few-steps {fig=a3-01-small-signal-few-steps width=1}

Cùng một dải tín hiệu nhỏ, vẽ hai lần. Bên trái, dải có 20 trong 1024 bậc. Bên phải, một bộ khuếch đại đã làm nó lớn gấp 50 lần trước khi vào bộ số hoá. Một mô hình.

:::

Đây là trường hợp đầu tiên mà *thứ tự* của hai việc quyết định tất cả, và bạn sẽ còn gặp lại nhiều lần. Điều đã mất ở một hộp thì hộp sau không lấy lại được. Hãy tăng độ sáng của một bức ảnh ngay trên màn hình điện thoại: các vùng tối thành những mảng xám, chứ không hiện ra chi tiết.

## Quá mịn, hay quá thô? {#sec:ins-too-coarse}

Các bậc phải mịn đến mức nào? Hãy nhớ lại độ run ở cuối @sec:ins-dark. Số đọc nào của máy cũng run một chút. Hãy so độ lớn của một bậc với độ lớn của độ run này.

- *Bậc nhỏ hơn hẳn độ run.* Khi ấy các chữ số cuối nhảy múa từ lần đọc này sang lần đọc khác. Chúng không gây hại, và cũng không nói gì về mẫu.
- *Bậc lớn hơn hẳn độ run.* Khi ấy mười lần đọc liền nhau cho đúng một con số. Trông thật tuyệt vời. Nhưng nó chỉ có nghĩa là bộ số hoá quá thô, không cho thấy tín hiệu dao động bao nhiêu.

Vậy trường hợp thứ hai mới nguy hiểm, và nó nguy hiểm chính vì trông quá sạch sẽ. **Mười số đọc bằng nhau không chứng tỏ rằng máy tốt.** Đó có thể là dấu hiệu cho thấy nó mù một nửa.

*Bạn sẽ làm gì với một cái cân chỉ \qty{12}{g} mười lần liền cho một đồng xu?* Hãy đặt mười đồng xu như thế lên cân cùng một lúc, rồi chia.

Giờ hãy nhìn lại cái máy thứ nhất của phần mở đầu. Chủ của nó đã đọc cái chai ba lần (@fig:ins-digits).

::: figure fig:ins-digits {fig=a3-01-digits-that-mean-nothing width=1}

Ba lần đọc một cái chai bằng máy thứ nhất. Những chữ số giữ nguyên thì đậm. Các chữ số khác mỗi lần một khác. Một mô hình.

:::

Ba số đọc là 0,2134; 0,2201 và 0,2087. Chúng khác nhau từ chữ số thứ hai sau dấu phẩy. Trung bình là 0,214, và độ lệch chuẩn là 0,006. Vậy hai chữ số cuối của 0,2134 đến từ bộ số hoá, nơi có thừa bậc, chứ không đến từ cái chai. Một màn hình trung thực sẽ ghi 0,21. Trong sổ, ta giữ thêm một chữ số, vì ta còn muốn tính tiếp.

Còn cái máy thứ hai? Nó sẽ nói 0,2 cả ba lần. Bậc của nó là 0,1, lớn hơn hẳn mọi độ run, và nó không có cách nào biết rõ hơn.

::: example ex:ins-digits-to-keep (Giữ lại bao nhiêu chữ số?)

Một máy đo màu cho bốn chữ số sau dấu phẩy. Mười lần đọc cùng một cái cốc có độ lệch chuẩn 0,003. Hãy ghi kết quả 0,4527 vào báo cáo.

*Lời giải.* Độ run 0,003 nằm ở chữ số thứ ba sau dấu phẩy. Vậy chữ số thứ ba không chắc, và chữ số thứ tư thì rỗng. Báo cáo ghi 0,453, bên cạnh là độ lệch chuẩn 0,003.

*Kiểm tra.* Nếu không có 0,003 thì người đọc báo cáo phải đoán xem các chữ số có nghĩa gì. Số chữ số là một lời gợi ý, còn độ lệch chuẩn là một lời khẳng định (@def:sca-standard-deviation).

:::

::: check chk:from-a-current-to-a-number

1. @fig:ins-check-coarse cho thấy một tín hiệu, được đọc bằng ba bộ số hoá có cùng khoảng đo. Chúng có 4, 5 và 8 bit. Cái nào là cái nào?
2. Một bộ số hoá có 12 bit và khoảng đo \qty{2}{V}. Một bậc lớn bao nhiêu?
3. Tín hiệu của bạn nằm giữa 1,90 và \qty{1.95}{V}, trên khoảng đo từ 0 đến \qty{2}{V}. Một bộ khuếch đại 40 lần có giúp được bạn không?
4. Một người bạn nói: "Máy đo của mình hoàn hảo, lần nào nó cũng cho cùng một con số." Bạn hỏi lại bạn ấy điều gì?

:::

::: figure fig:ins-check-coarse {fig=a3-01-check-too-coarse width=1}

Một tín hiệu và ba bộ số hoá. Dùng cho phần tự kiểm tra.

:::

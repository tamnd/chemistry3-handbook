---
title: Không tìm thấy gì
source: content/T3-green-chemistry/09-designed-to-be-less-toxic/05-nothing-found.md
source_hash: fd33f681
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bản báo cáo được đặt lên bàn: "Đã thử, và không tìm thấy dấu hiệu nào có hại." Sau @sec:dlt-worth, bạn đọc một câu *có* thật cẩn thận, vì biết nó thường yếu. Giờ đến phía bên kia. Phép thử không kêu "có hại"; nó không tìm thấy gì cả. "Không tìm thấy gì" có nghĩa là "không có gì ở đó" không? Không, và khoảng cách giữa hai câu ấy là một con số mà bạn viết ra được.

## Không tìm thấy gì không phải là không có gì {#sec:dlt-nothing}

Giả sử có cái hại, ở phần $p$ của các chất, và phép thử của bạn sẽ bắt được nó nếu nhìn vào một chất có hại. Hãy thử hai mươi chất và không thấy dấu hiệu nào. Cái hại vẫn có thể phổ biến chứ? Hãy tính xác suất. Nếu phần $p$ có hại, một lần rút trượt cái hại với xác suất $1 - p$, và hai mươi lần rút độc lập cùng trượt với xác suất $(1 - p)^{20}$. Hãy hỏi $p$ có thể lớn đến đâu mà vẫn còn một cơ hội vừa phải, chẳng hạn một phần hai mươi, để không thấy dấu hiệu nào. Đặt $(1 - p)^{20} = 0{,}05$ rồi giải: $p = 1 - 0{,}05^{1/20}$, khoảng 0,14. Vậy hai mươi phép thử sạch vẫn không loại trừ được một cái hại có ở tới mười bốn trong mỗi trăm chất. Cái trần này chỉ đúng khi các lần rút độc lập với nhau và phép thử bắt được mọi cái hại mà nó nhìn vào; một phép thử có thể bỏ sót thì để cho phần thật leo cao hơn nữa.

::: remark rem:dlt-rule-of-three (Quy tắc số ba) {lean="none: dạng nhanh 3/n của một cận một phía"}
Nếu không thấy dấu hiệu nào trong $n$ phép thử độc lập, phần có hại vẫn có thể cao đến khoảng $3/n$, với khoảng mười chín cơ hội trong hai mươi. Đầu mút chính xác là $1 - 0{,}05^{1/n}$; dạng nhanh $3/n$ gần đúng và không cần máy tính. Việc không thấy dấu hiệu nào không chứng minh được rằng không có cái hại; nó chỉ đặt một cái trần lên phần có thể đang trốn.
:::

Quy tắc nhanh này hợp để tính nhẩm: lấy ba chia cho số phép thử. Hai mươi phép thử, và cái hại có thể lên đến $3/20$, khoảng mười lăm trong một trăm; một trăm phép thử, và nó giảm xuống $3/100$, ba trong một trăm.

::: example ex:dlt-nothing-found (Không thấy gì nói cho bạn điều gì)
Một phép sàng lọc nhìn hai mươi chất và không cắm cờ chất nào. Quy tắc nhanh cho $3/20 = 0{,}15$; đầu mút chính xác là $1 - 0{,}05^{1/20} = 0{,}139$. Cái hại vẫn có thể nằm ở khoảng mười bốn trong một trăm chất. Mở rộng phép sàng lọc lên một trăm chất, vẫn không có cờ nào, thì đầu mút giảm xuống $3/100 = 0{,}03$, khoảng ba trong một trăm. Bản báo cáo sạch về hai mươi chất là một lời hứa yếu hơn nhiều so với bản báo cáo sạch về một trăm chất, dù cả hai đều không tìm thấy gì.
:::

## Càng thử nhiều, càng ít thứ trốn được

Cái trần hạ xuống khi các phép thử chồng lên nhau, nhưng nó không bao giờ xuống đến 0. Chỉ có vài phép thử sạch thì cánh cửa còn mở rộng; phải có nhiều phép thử mới khép bớt được nó.

::: figure fig:dlt-zero-of-twenty {fig=t3-09-zero-of-twenty width=1}
Phần có hại lớn nhất vẫn hợp với việc không thấy dấu hiệu nào, vẽ theo số phép thử đã không tìm thấy gì. Ở hai mươi phép thử, cái hại có thể lên đến khoảng mười bốn trong một trăm; ở một trăm phép thử, khoảng ba. Đường đứt nét là quy tắc nhanh, ba chia cho số phép thử, chạy ngay phía trên đường cong chính xác. Tính ra với khoảng mười chín cơ hội trong hai mươi, không phải chất có thật.
:::

Vậy hình dạng trung thực của một câu *không* là một cái cận, không phải số 0. "Chúng tôi đã làm hai mươi phép thử và không tìm thấy gì" là một câu đúng và yếu; "chúng tôi đã làm một nghìn phép thử và không tìm thấy gì" là chính câu ấy, nhưng nặng hơn nhiều. Người đọc gặp một bản báo cáo sạch nên hỏi không chỉ tìm thấy gì, mà còn đã nhìn bao nhiêu chất, và nhìn kĩ đến đâu.

## Và với nhiều chất thì chưa ai nhìn

Còn một sự im lặng cuối cùng, lớn hơn. Muốn một câu "có" hay một câu "không" có nghĩa gì đó, phải có một phép thử đã được làm, và với rất nhiều chất thì chưa có phép thử nào. Khi Judson và các đồng nghiệp gom lại những gì hồ sơ công khai có về 9912 hoá chất trong môi trường, từ hơn hai trăm nguồn, khoảng một phần ba không có gì cả, và chỉ khoảng một phần tư có những nghiên cứu chất lượng cao về cái hại của chúng [@judson2009].

::: figure fig:dlt-known-and-not-known {fig=t3-09-known-and-not-known width=1}
Trong 9912 hoá chất trong môi trường, khoảng một phần tư có những nghiên cứu chất lượng cao về cái hại của chúng, phần ở giữa có một ít thông tin, và khoảng một phần ba không có gì trong nguồn công khai nào. Judson và các đồng nghiệp đếm, 2009. Hình vẽ.
:::

Vậy với nhiều chất, "không tìm thấy gì" thậm chí không phải là "chúng tôi đã nhìn và không thấy gì". Nó là "chưa ai nhìn". Đó là bản báo cáo yếu nhất, và dễ bị nhầm với sự an toàn nhất. Ba cái cổng của @sec:dlt-reach và những thay đổi nhỏ đóng chúng lại là một cách để bớt dựa vào một phép thử có thể không bao giờ được làm. Hãy dựng phân tử sao cho cái hại không qua được một cái cổng, và một phần của sự an toàn nằm trong thiết kế, không chỉ nằm trong hồ sơ thử nghiệm.

::: figure fig:dlt-check-nothing-found {fig=t3-09-check-nothing-found width=1}
Dành cho các câu hỏi bên dưới. Hai bản báo cáo, cả hai không tìm thấy dấu hiệu nào, một bản dựa trên hai mươi phép thử và một bản dựa trên một trăm. Hình vẽ.
:::

::: check chk:dlt-nothing-found
1. Dùng quy tắc nhanh số ba để đặt trần cho phần cái hại đang trốn ở mỗi bản báo cáo. Bản nào mạnh hơn, và mạnh hơn bao nhiêu?
2. Bản báo cáo thứ ba viết "không có dấu hiệu nào trong năm mươi phép thử". Cái trần của nó nằm ở đâu, giữa hai bản kia? Cho con số nhanh.
3. Một nhãn hàng viết "không có tác hại nào được biết đến". Nói trong một câu vì sao điều đó có thể nghĩa là chưa từng có phép thử nào, và bạn sẽ hỏi gì trước khi tin nó.
:::

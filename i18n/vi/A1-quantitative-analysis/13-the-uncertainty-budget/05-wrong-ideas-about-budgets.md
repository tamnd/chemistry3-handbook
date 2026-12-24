---
title: Ba ý nghĩ sai về bảng thành phần
source: content/A1-quantitative-analysis/13-the-uncertainty-budget/05-wrong-ideas-about-budgets.md
source_hash: bdf97512
translator: agent:vi-2026-12
reviewed_by: ""
---

Tập F3 có hai ý nghĩ sai về bảng thành phần: rằng các sai lệch lúc nào cũng cộng dồn (@mis:bud-all-add), và rằng một cái cân tốt hơn lúc nào cũng có ích (@mis:bud-better-scale). Trong phòng thí nghiệm, cả hai trở lại trong bộ quần áo mới, và có thêm một ý thứ ba đi cùng.

::: misconception mis:ubg-more-readings (Càng nhiều số chỉ thì mọi thứ càng tốt)
*"Kết quả của chúng ta chưa đủ tốt. Vậy hãy đo năm mươi viên thuốc, rồi nó sẽ đủ tốt."* Điều gì xảy ra?

Dòng của các lần lặp lại giảm từ 0,40 xuống 0,13 phần trăm. Tổng đi từ 0,79 xuống 0,69 rồi đứng yên ở đó. Iodine thì giống nhau trong cả năm mươi lượt, và các vạch của burette cùng con mắt của người đo cũng vậy (@sec:ubg-salesman). Nếu con số trên chai cao hơn 0,3 phần trăm thì cả năm mươi kết quả đều cao hơn 0,3 phần trăm, và chúng đồng ý với nhau về điều đó một cách tuyệt vời.

Andy Buffler, Saalih Allie và Fred Lubben đã mô tả sinh viên vật lí năm thứ nhất nghĩ thế nào về các số chỉ lặp lại [@buffler2001]. (Chúng tôi chỉ đọc phần tóm tắt.) Có người đi tìm một số chỉ đúng duy nhất, có người lại nhìn các số chỉ như một tập hợp. Nhìn chúng như một tập hợp là một bước tiến thật sự. Bước tiếp theo là hỏi cả tập hợp ấy có chung điều gì, vì không số chỉ nào trong đó cho bạn biết điều này.
:::

::: misconception mis:ubg-worst-case (Thanh trung thực là tổng cộng thẳng)
*"Tôi cộng mọi sai lệch lại, không bình phương. Như thế tôi ở phía an toàn, và không ai trách tôi được."*

Hãy nhìn @fig:ubg-error-straight. Bốn người đẩy một chiếc xe. Nếu mỗi người đẩy theo một hướng riêng thì chiếc xe đi được một đoạn ngắn. Nó chỉ đi hết quãng đường khi cả bốn cùng đẩy về một phía, và ai cũng đẩy mạnh. Với viên thuốc, tổng cộng thẳng là 1,4 phần trăm, và trong 800 phép phân tích chỉ có một phép mà cả bốn sai lệch đều nằm về một phía và cái nào cũng lớn (@ex:ubg-straight-sum ở @sec:ubg-dice).

Một thanh quá rộng cũng không trung thực. Tổng cộng thẳng cho 1,4 phần trăm, tức là 7 mg, và với $k = 2$ thì là 14 mg. Một khách hàng nghe "±14 mg" sẽ vứt đi những viên thuốc vẫn tốt, hoặc mua một phép phân tích đắt hơn mà không cần đến. Nếu bạn muốn chắc hơn, hãy lấy một hệ số $k$ lớn hơn và nói rõ đó là hệ số nào. Khi ấy người đọc có thể tính ngược trở lại.

Chúng tôi đã tìm một nghiên cứu đếm xem bao nhiêu người học cộng theo cách này, và không tìm thấy nghiên cứu nào. Vì vậy chúng tôi không thể cho bạn biết ý nghĩ này phổ biến đến đâu.
:::

::: figure fig:ubg-error-straight {fig=a1-13-error-add-them-straight width=1}
Bốn sai lệch vẽ thành mũi tên. Bên trái, tất cả đi về cùng một phía, và độ dài của chúng cộng lại. Bên phải, mỗi mũi tên có hướng riêng, như trong phần lớn các phép phân tích, và điểm cuối nằm gần điểm đầu hơn nhiều.
:::

::: misconception mis:ubg-more-digits (Càng nhiều chữ số thì càng đúng)
*"Dụng cụ mới cho thấy 496,0387 mg. Cái cũ cho thấy 496. Vậy cái mới gần với giá trị thật hơn."*

Các chữ số đến từ màn hình, còn giá trị thật phải đến từ một nơi khác (@fig:ubg-error-digits). Bạn đã biết 77 sinh viên ở Valencia trong Chương 3 (@mis:std-no-standard). Nhiều người trong số họ coi dụng cụ là một cái hộp đen tự nó đã chính xác. Phần lớn không ai nhắc đến việc hiệu chuẩn nó [@domenech2010].

Làm sao biết bao nhiêu chữ số là có nghĩa? Hãy tính $U$ trước, làm tròn nó đến một hoặc hai chữ số, rồi cắt kết quả ở đúng chỗ ấy. Với viên thuốc, $U$ là 8 mg, nên kết quả dừng ở miligam: 496 ± 8 mg (@sec:ubg-compare). Bốn chữ số sau dấu phẩy vẫn nói đúng về màn hình. Chúng không cho bạn biết gì về viên thuốc.
:::

::: figure fig:ubg-error-digits {fig=a1-13-error-more-digits width=1}
Một màn hình có bảy chữ số, và thanh của cùng kết quả ấy. Bốn chữ số sau dấu phẩy nhỏ đến mức không cây bút nào vẽ được chúng trên thang này.
:::

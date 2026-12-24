---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/09-equilibrium-by-computer/notes.md
source_hash: 928b5613
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Làm sao biết trong một hỗn hợp đã cân bằng có những gì, khi có nhiều phản ứng? Năm 1958, William White, Selmer Johnson và George Dantzig xem đó là việc đi tìm giá trị thấp nhất của một con số, năng lượng tự do của hỗn hợp [@white1958]. Chúng tôi chỉ đọc phần tóm tắt bài báo của họ. Bảng gồm viên gạch và dạng về sau mới được dùng cho nước tự nhiên, cùng với những chương trình mà ai cũng có thể lấy về và sửa. PHREEQC của Cục Khảo sát Địa chất Hoa Kỳ là một trong số đó, và các tệp dữ liệu của nó là văn bản thuần [@parkhurst2013]. Các hằng số của chúng tôi lấy từ đó. Bạn có thể mở một tệp như thế, và ở nhiều hằng số bạn đọc được ai đã đo chúng.
:::

## Dành cho thầy cô

::: note {for=teachers}
Không cần máy tính. Hãy viết 15 cái tên của @fig:eqc-table lên các tấm thẻ, và phát cho từng cặp học sinh năm loại viên gạch nhỏ hoặc chữ cái bằng giấy. Để các em ghép từng tấm thẻ. Câu hỏi ghép $\ce{OH-}$ thế nào sẽ tự đến, và tốt nhất là cả lớp tự tìm ra câu trả lời "lấy đi một viên". Phải cho phép nước là thứ có sẵn và không được đếm.

Chỗ khó nhất là chuyện xếp hàng (@mis:eqc-one-after-another). Nên hỏi các em phản ứng thứ hai làm gì với kết quả của phản ứng thứ nhất, và làm một lần với con số. Chỗ khó thứ hai là lòng tin: nhiều người học tin ngay một trang đầy số có ba chữ số. Hãy bỏ cặp $\ce{CaHPO4}$ ra khỏi danh sách, và để các em tìm bài kiểm thử nhìn thấy điều đó. Không có bài nào cả. Ba ngộ nhận trong chương này là do chúng tôi tự suy nghĩ về vấn đề mà nêu ra. Chúng tôi không tìm thấy nghiên cứu nào về chúng.

@sec:eqc-below-zero và @ex:eqc-one-acid có thể làm trên bảng trong một tiết. Với lớp không học lập trình, hãy lấy các Mục 1, 2, 4 và bài thực hành, dùng kết quả in sẵn. Bài thực hành chỉ làm việc với con số nên không cần chuẩn bị gì. Chưa có lớp nào làm nó.
:::

## Các con số lấy từ đâu {#sec:eqc-numbers-from}

- *Các hằng số của @fig:eqc-table.* Từ tệp `wateq4f.dat` của PHREEQC [@usgswateq4f2026], ở 25 °C. Hằng số của $\ce{H3PO4}$ lấy từ tệp `phreeqc.dat` của chính chương trình ấy. Hằng số 6,27 trong @sec:eqc-two-tables nằm trong `phreeqc.dat`. Cả hai tệp được đọc vào tháng 12 năm 2026. Nước có $-14{,}000$.
- *Lai lịch của hai hằng số.* Báo cáo năm 1991 của Ball và Nordstrom [@ball1991] cho $1{,}11 \pm 0{,}07$ với $\ce{CaHCO3+}$ và 12,5 với $\ce{HPO4^{2-}}$. Bài của Plummer và Busenberg [@plummer1982] thì chúng tôi chỉ đọc phần tóm tắt.
- *Acetic acid.* Hằng số 4,757 lấy từ bảng của Harvey [@harveyacpka2026].
- *Các độ không đảm bảo của @fig:eqc-shake.* Từ báo cáo năm 1991 nói trên: 0,01 cho hai hằng số của carbonic acid, 0,03 cho $\ce{H2PO4-}$ và $\ce{HPO4^{2-}}$, 0,07 cho $\ce{CaHCO3+}$ và 0,14 cho $\ce{CaCO3}$. Với bốn hằng số còn lại, chúng tôi phỏng đoán: 0,01 cho nước, 0,05 cho $\ce{NH4+}$ và $\ce{H3PO4}$, và 0,10 cho $\ce{CaHPO4}$. Một trăm lần rút từ các đường cong hình chuông. Còn độ phân tán do từng hằng số gây ra, trong mục ấy, thì chúng tôi rút 1500 lần cho mỗi hằng số, bằng một chương trình thứ hai.
- *Các dung dịch đệm.* Do Bates và Acree đo [@bates1943], nằm trong thư mục `data/P2/phosphate-buffers-nbs` của chúng tôi. Chúng tôi coi mol trên mỗi kilôgam nước như mol/L.
- *Tính ra.* Mọi lượng khác của nước giếng, bằng chương trình của chương này và Go 1.26.5 trên Linux. Một chương trình thứ hai viết bằng ngôn ngữ khác cho ra đúng những con số ấy.
- *Bịa ra.* Công thức pha của nước giếng, cái chai trong phần tự kiểm tra của Mục 4, nhãn của chai nước khoáng, sulfate và năm lỗi gõ phím.

## Từ đây đi tiếp

Chương 8 để cho các phản ứng có thời gian của chúng, còn chương này chỉ hỏi chúng dừng ở đâu. Chương 10 nhìn vào một số phân tử ít đến mức một lượng không còn là con số trơn tru nữa. Vẫn cái bảng ấy, thêm một chất rắn, một chất khí hay một kim loại, là công việc hằng ngày của những người nghiên cứu hồ, đất và nước thải.

## Cùng trao đổi

1. Một thị trấn hỏi nước giếng của họ có để lại cặn đá vôi trong ống nước không. Bạn có một chương trình và một bản phân tích từ năm ngoái. Bạn nói gì, và bạn hỏi xin điều gì trước tiên?
2. Hai bảng không khớp nhau, và bạn không đọc được phép đo nằm sau bảng nào cả. Bạn quyết định thế nào? Bạn ghi lại những gì?
3. Một chương trình không mất tiền, và hàng nghìn người dùng nó. Điều đó có làm các hằng số của nó đáng tin hơn không? Hãy tìm một lí do ủng hộ và một lí do phản đối.

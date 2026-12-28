---
title: Đếm các mạch
source: content/M1-polymer-chemistry/03-counting-chains/index.md
source_hash: e8de6930
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:avg-opening {fig=m1-03-opening-one-label-two-masses width=1}
Một cái chai, một tờ nhãn, hai khối lượng mol. Các con số là của một giấy chứng nhận có thật. Cái chai thì vẽ theo tưởng tượng.
:::

Trong một phòng kho có một cái chai đựng hạt nhựa trắng. Nhãn nói rằng đây là một loại polyethylene (polietilen). Rồi đến hai dòng:

> 18 310 g/mol
>
> 53 070 g/mol

Cả hai dòng đều cho khối lượng mol của thứ ở bên trong. Chúng không khớp nhau. Con số thứ hai lớn gần gấp ba con số thứ nhất.

Có ai đã nhầm chăng? Bạn tìm giấy chứng nhận, và đó là một tờ giấy nghiêm túc. Cục Tiêu chuẩn Quốc gia Hoa Kỳ in nó năm 1978, với tên của chín người đã đo. Người ta bán cái chai *để các phòng thí nghiệm khác dùng nó mà thử máy của mình* [@nbs1475]. Dưới hai con số là một bảng có 57 dòng. Bảng nói phần nào của khối lượng nằm trong mạch ngắn và phần nào nằm trong mạch dài. Không ai nhầm cả. Cả hai con số đều đúng.

Với nước thì không thể có chuyện ấy. Mọi phân tử trong một cốc nước có cùng một khối lượng, chênh nhau chỉ vì đồng vị, nên chỉ có một khối lượng mol và không có gì phải hỏi. Một mẫu chất dẻo thì khác hẳn. Nó là một đám đông. Có mạch năm mươi mắt xích, có mạch hai mươi nghìn mắt xích, và tất cả nằm trong cùng một hạt nhựa (@fig:avg-three-views). Nếu bạn muốn một con số cho một đám đông, bạn phải nói con số ấy nghĩa là gì.

::: figure fig:avg-three-views {fig=m1-03-three-views-of-a-sample width=1}
Một mẫu với ba cách nhìn: các hạt nhựa mà bạn thấy, bốn mươi mạch lấy từ đám đông, và đường cong nói khối lượng được chia cho các độ dài ra sao. Đường cong là số đo. Bốn mươi mạch thì do một chương trình bốc thăm từ đường cong ấy, vậy chúng là mô phỏng. Hai trung bình của chúng là 12 300 và 32 100 g/mol, thấp hơn nhiều so với trên nhãn: bốn mươi mạch thì quá ít để biết một đám đông.
:::

Chương này hỏi làm sao một thứ bột lại có hai khối lượng mol, và mỗi con số dùng được vào việc gì. Câu trả lời là một câu hỏi ngược lại: *hỏi ai?* Bạn có thể hỏi từng mạch xem nó nặng bao nhiêu, hoặc hỏi từng gam xem nó sống trong loại mạch nào. Các mạch và các gam không trả lời giống nhau. Khi đã thấy điều này, một phần lớn của hoá học polymer mở ra, vì mỗi phương pháp đo hỏi một trong hai bên, và phần lớn các phương pháp không nói cho bạn biết là bên nào.

Đến cuối chương, 57 dòng ấy là của bạn. Bạn sẽ cắt đường cong đo được thành các dải, tính cả hai trung bình, và đặt con số của mình bên cạnh con số của giấy chứng nhận.

Một lời trước khi bắt đầu. Một *mạch* có một độ dài và một khối lượng mol. Một *mẫu* thì có các trung bình. Trong sách này bạn sẽ không đọc thấy "khối lượng mol của polyethylene", vì không có con số nào như thế. Chỉ có trung bình của mẫu *này*, trong cái chai *này*.

## Mục tiêu

Sau chương này bạn có thể:

- tính trung bình số và trung bình khối của một danh sách mạch, và nói vì sao trung bình thứ hai không bao giờ nhỏ hơn;
- nói một phương pháp đếm các mạch hay cân chúng;
- đi từ thể tích đã ra khỏi một cột hạt gel nhỏ đến một khối lượng mol, nhờ một phép hiệu chuẩn;
- lấy cả hai trung bình từ một đường cong đo được, và nói có thể tin mỗi trung bình đến đâu.

## Bạn đã sẵn sàng chưa?

Bạn cần ba công cụ, và bạn đã dùng cả ba.

1. Một mẫu có các giá trị 10; 10 và 40. Trung bình là bao nhiêu, và một giá trị thường cách trung bình bao xa? (Chương 3 của Tập F3 có độ lệch chuẩn.)
2. Có bao nhiêu mol mạch trong 5 g, nếu mạch có 20 000 g/mol? ([[molar-mass|Khối lượng mol]] nằm ở Tập P1.)
3. Logarit thập phân của một khối lượng mol tính bằng g/mol là 4,0. Khối lượng mol ấy là bao nhiêu? Còn nếu logarit là 4,3?

Các câu trả lời là: trung bình là 20, và khoảng cách thường gặp là 14 (căn của trung bình các bình phương: các khoảng cách là 10; 10 và 20); 0,00025 mol, một phần tư milimol; 10 000 g/mol, và 4,3 là thêm một hệ số 2, vậy 20 000 g/mol. Hãy nhớ câu cuối. Trên một trục logarit, mỗi bước 0,3 làm mạch dài gấp đôi.

Nếu lần sắc kí đầu tiên trong đời bạn là một vạch mực trên giấy ướt, thì thế là đủ cho @sec:avg-large-ones-first.

## Dự đoán

Có người lấy 10 g mạch có 10 000 g/mol và 10 g mạch có 100 000 g/mol rồi trộn thật đều. Khối lượng mol trung bình của một mạch trong hỗn hợp này là bao nhiêu? Có gần 55 000 g/mol không?

Hãy viết ra một con số và một câu bênh vực nó. Ta sẽ trở lại với nó ở @sec:avg-mixing.

---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/05-fitting/notes.md
source_hash: 2fac245e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Bảng số của lần đo 26 là của Farrington Daniels và Elmer Johnston, năm 1921 [@daniels1921]. Họ không có máy tính. Họ vẽ bằng tay một đường cong trơn qua các số đo của mình, đọc trên đó áp suất ở những thời điểm tròn số, rồi tính hằng số từ các logarit. Chương trình của chúng ta làm chính việc ấy trong chưa đầy một giây, và nó thừa hưởng luôn các quyết định của họ, vì chúng ta chỉ có những con số họ đã in.

Francis Anscombe công bố bốn bộ số của ông năm 1973. Cả bốn có cùng một đường thẳng và cùng một $r^2$, mà chỉ một bộ là một đường thẳng với ít nhiều phân tán [@anscombe1973]. Chúng tôi biết các bộ số ấy từ một cuốn sổ tay trên mạng, và chúng tôi chưa mở bài báo của ông.
:::

## Dành cho thầy cô

::: note {for=teachers}
Hai bước làm bằng tay (@sec:cur-two-steps) đáng mười phút ở mọi lớp, có máy tính hay không. Em nào đã điền hai cái bảng ấy thì biết rằng một phép khớp chỉ là một phép cộng nhỏ, làm đi làm lại. Bốn em có thể chia nhau bốn hàng.

Màn sương mù cũng chơi được. Một em nhắm mắt lại, và chỉ được hỏi độ dốc ở chỗ em ấy "đứng" trên một đường cong do bạn khác cầm. Em ấy nói mình đi bao xa. Sau ba vòng, cả lớp nói chuyện về thung lũng bên kia sống núi. Hãy chơi tại bàn, bằng một ngón tay trên giấy, đừng đi lại trong phòng.

Chưa có người nào làm thử @lab:cur-cup-for-an-hour. Nó vừa hai tiết học, nếu các cốc được rót đầy lúc bắt đầu tiết đầu. Mỗi nhóm khớp cốc của mình, rồi tất cả các hằng số được ghi lên bảng. Độ phân tán của chúng chính là @sec:cur-names-in-a-bag với dữ liệu của lớp.

Nếu ít thời gian, hãy lấy phần đầu của @sec:cur-one-number đến hết hai bước làm bằng tay, rồi @sec:cur-more-than-one-valley và @sec:cur-names-in-a-bag, và bỏ qua mọi đoạn mã.
:::

## Các con số lấy từ đâu

- *Kết quả in ra.* Mọi kết quả in ra là từ những lần chạy các chương trình trong `examples/F5/cmd`, với Go 1.26.5 trên một máy chủ Linux có bộ xử lí loại amd64. Tất cả đã được tính lần thứ hai bằng một chương trình Python không dùng chung dòng mã nào với chúng, và hai bên khớp nhau. Ngoại lệ duy nhất là số 67084 trong @ex:cur-lost, do làm tròn mà có: ở đó chương trình thứ hai cho 66214.
- *Các lần đo mô phỏng.* 4000 lần đo ở @sec:cur-equal-errors và 100 000 lần đo ở @ex:cur-next-point dùng các số ngẫu nhiên theo đường cong hình chuông, với sai số bằng nhau là 0,02. Các con số trong bảng của @ex:cur-next-point còn được tính bằng một công thức, không cần ngẫu nhiên. Lần đo của người sinh viên thứ hai ở @sec:cur-which-two chỉ là một lần, và một lần khác sẽ cho những con số khác trong phạm vi cùng dấu ± ấy.
- *Lần đo 26.* Các tác giả đọc áp suất từ một đường cong trơn, và áp suất lúc bắt đầu phản ứng được tính từ áp suất lúc cuối [@daniels1921]. Vì thế dấu ± trong các phép khớp của chúng tôi quá nhỏ. Trang này chỉ có những con số của bảng.
- *Enzyme.* 18 lần đo và giá trị $31 \pm 3$ µmol/L là từ bài báo và dữ liệu của nó [@frere2023]. Chúng tôi dùng cứ sáu số đo thì lấy một. Lượng chất lúc đầu của mỗi lần đo được tính từ độ hấp thụ cuối cùng của nó, như ở P4 Chương 11.
- *Tự đặt ra.* Bốn điểm ở @sec:cur-one-number, các điểm trong những hình dùng cho phần tự kiểm tra, người sinh viên với cái mẫu phát sáng, và các báo cáo trong phần bài tập. Bảng số của cái cốc là do máy tính ra.
- *Muốn thử thêm.* Viện Tiêu chuẩn và Công nghệ Quốc gia của Hoa Kỳ (National Institute of Standards and Technology) có một bộ dữ liệu công khai để kiểm thử các chương trình khớp đường cong, bộ nào cũng có đáp án được chứng nhận. Chúng được làm ra cố ý cho khó. Chúng tôi không in số đo nào của họ, vì ở đó có ghi thông báo bản quyền. Hãy tìm "StRD nonlinear regression", rồi cho chương trình của chính bạn đến đó thử sức.

## Từ đây đi tiếp

Chương 6 khớp các đỉnh, và ở đó hai số ràng buộc với nhau ngay khi hai đỉnh chạm nhau. Chương 7 tìm tần số của nhiều sóng cùng một lúc, không cần giá trị đầu nào. Ở Chương 8, chính mô hình là một loạt phản ứng mà chương trình phải giải bằng những bước nhỏ. Trọng số của từng điểm, và cái mức cuối mà không ai biết, có nhà của chúng ở P4 Chương 3.

## Cùng trao đổi

1. Một chương trình tìm ra đường cong tốt trong một giây. Ngày xưa người ta làm việc ấy bằng tay cả một buổi chiều. Trong lúc làm, họ đã nghĩ về những gì?
2. Trong một nhóm, ai cũng khớp cùng một bộ dữ liệu và được tự chọn mô hình. Báo cáo nên trình bày mọi kết quả hay chỉ kết quả tốt nhất?
3. "Máy tính bảo là ± 0,004." Ai chịu trách nhiệm về con số này?

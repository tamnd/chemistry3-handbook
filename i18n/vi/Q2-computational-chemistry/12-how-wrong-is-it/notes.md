---
title: Ghi chú
source: content/Q2-computational-chemistry/12-how-wrong-is-it/notes.md
source_hash: "527ed72b"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nguồn và số liệu

74 phân tử cùng năng lượng Gibbs đo được và tính được lấy từ phiên bản 0.52 của tệp FreeSolv [@freesolvfile2017]. Thư mục `hydration-kinds` của Q2 chứa chúng, kèm quy tắc mà chúng tôi dùng để chọn. Mọi tổng trên danh sách này, mọi khoảng và mọi danh sách bốc ra từ nó là của chúng tôi. Chương trình `12-doubt` trong thư mục ví dụ in ra phần lớn trong số đó, các hình tính phần còn lại.

Những câu chuyện ở @sec:err-one-line và @sec:err-wrong-name lấy từ bài báo về chính bảng ấy [@mobley2014]. Chúng tôi chưa xem bài tổng quan cũ đứng sau dòng ở phần mở đầu, và bài viết nói rõ điều đó. Các giá trị của $\ce{H2}$ từ năm 1960 đến năm 1995 lấy từ hai bài báo kể lại câu chuyện này [@doran2026; @mata2017], không phải từ chính các bài báo cũ. Với bài báo năm 2009 [@liu2009], chúng tôi đọc phần tóm tắt.

Bảng năm phiếm hàm lấy từ một bài báo về thống kê của các sai số [@pernot2018]. Chúng tôi đã đổi kcal/mol sang kJ/mol và làm tròn.

Ba năng lượng quy chiếu ở @sec:err-three-ways lấy từ bộ W4-11 [@karton2011]. Các sai số ở mục ấy và ở @sec:err-that-grow là của chúng tôi. Chúng tôi làm ra chúng từ năng lượng của các phân tử và của các nguyên tử riêng lẻ trong CCCBDB [@cccbdbenergy2022], nằm trong các thư mục `many-levels` và `free-atoms` của Q2. Bốn sóng của @fig:err-band-or-wave lấy từ cùng cơ sở dữ liệu ấy, thư mục `carbon-monoxide-wave`. Chúng tôi không chạy lại các phép tính này. Các lần chạy của chính chúng tôi cho thanh sai số của alanine, bằng chương trình PySCF [@sun2026], chưa kết thúc, và @rem:err-to-come nói điều đó ngay tại chỗ. Hai phương pháp của @fig:err-two-heaps, phương pháp nhân đôi mọi thứ, và các bảng trong phần bài tập là do chúng tôi nghĩ ra, và bên cạnh mỗi cái đều có ghi như vậy.

## Lịch sử

::: note {for=history}
Ý tưởng tách một phân tử trên giấy thành những mảnh nhỏ với các liên kết bằng nhau được Hehre, Ditchfield, Radom và Pople công bố năm 1970 [@hehre1970]. Chúng tôi chỉ đọc nhan đề của bài và những gì người khác viết về nó [@wikipediaisodesmic2026]. Theo chỗ chúng tôi hiểu, ý tưởng ấy sinh ra từ nhu cầu. Máy tính thời đó chỉ tính nổi một phân tử nhỏ bằng một phương pháp kém, và năng lượng tính đến các nguyên tử thì vô dụng. Với liên kết bằng nhau ở cả hai vế, cũng phương pháp kém ấy cho những nhiệt lượng mà một nhà hoá học dùng được.
:::

## Cho giáo viên

::: note {for=teachers}
Hãy bắt đầu bằng chuyến xe buýt ở @sec:err-next-one. Học sinh nào cũng có trong đầu một danh sách những chuyến xe trễ, và không ai trả lời cho ngày mai bằng số trung bình. Từ đó đến danh sách sai số chỉ là một bước nhỏ.

Hoạt động của @lab:err-find-the-odd-line vừa trong một tiết học. Hãy cho hai nhóm, mỗi nhóm đổi ba dòng, rồi trao danh sách cho nhau. Cuộc thảo luận hay nhất bắt đầu khi một nhóm đánh dấu một dòng vốn đúng. Chưa lớp nào làm thử, nên hãy kể cho chúng tôi nghe chuyện diễn ra thế nào.

Hãy lường trước rằng học sinh sẽ lẫn thanh của trung bình với khoảng của cái tiếp theo. @fig:err-short-bar được vẽ ra vì chuyện này. Trước hết hãy che dải rộng đi và hỏi dải hẹp phải chứa bao nhiêu điểm.
:::

## Một câu hỏi còn bỏ ngỏ

Có cách nào để một phương pháp tự nói ra sai số của mình, cho một phân tử, mà không cần danh sách nào không? Có những phương pháp làm cho tốt hơn được từng bước một, và độ lớn của bước cuối là một dấu hiệu. Những phương pháp khác không có cái thang như thế. Với chúng, người ta thử đoán trước sai số bằng những quy tắc học được từ nhiều sai số cũ. Cách ấy tốt đến đâu với một phân tử không giống phân tử cũ nào thì còn bỏ ngỏ, mà đó lại chính là trường hợp cần đến nó nhất.

## Đọc tiếp ở đâu

- Chương 13 xếp nghiên cứu về alanine cùng thanh sai số của nó vào một thư mục mà một người lạ có thể làm lại.
- F3, Chương 6, có các quy tắc cho những sai số có chung một nguyên nhân (@der:prp-shared).
- F5, Chương 5, có cách bốc lại từ danh sách của chính bạn và những phép khớp chạy theo nhiễu (@def:cur-bootstrap).
- Q3 gộp nhiệt đo được và các phép tính ở mức cao lại, rồi làm thành một mạng lưới.

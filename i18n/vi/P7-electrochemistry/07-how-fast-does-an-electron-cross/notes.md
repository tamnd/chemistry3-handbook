---
title: Ghi chú
source: content/P7-electrochemistry/07-how-fast-does-an-electron-cross/notes.md
source_hash: 91b2a53e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Bốn cái tên cho một đường cong

::: note {for=history}
Đường thẳng có trước, ngọn đồi đến sau. Năm 1905, Julius Tafel công bố hơn bảy mươi trang về hydrogen ở các cathode [@tafel1905]. Trên thuỷ ngân, chì và cadmium, ông thấy quá thế đi theo logarit của dòng điện [@wikipediatafel2026]. Năm 1924, John Alfred Valentine Butler viết về "cách giải thích thuyết Nernst bằng động học" [@butler1924]: một cân bằng là hai tốc độ bằng nhau. Năm 1930, Tibor Erdey-Grúz và Max Volmer có một bài về lí thuyết quá thế của hydrogen [@erdeygruz1930]. Phương trình thường được gọi theo tên Butler và Volmer, và vài cuốn sách thêm cả Erdey-Grúz [@wikipediabutlervolmer2026]. Với ba bài báo cũ, chúng tôi chỉ đọc nhan đề. Những gì chúng tôi nói về nội dung của chúng là lấy từ nhan đề và từ hai bài viết kia.
:::

Trong mô hình cái đinh bị gỉ, Tập P2 đã dùng 0,06 V cho một hệ số mười (@sec:cor-overvoltage). Chương này nói 0,118 V cho một electron với $\alpha = 0{,}5$. Cả hai đều có thể xảy ra, và @sec:btv-two-stories cho thấy hai lí do vì sao có những độ dốc khác.

## Những đầu dây còn để ngỏ

- *$\alpha$ có phải là hằng số không?* Chỉ khi dáng của ngọn đồi ở gần đỉnh không quan trọng. Thuyết của Marcus cho một ngọn đồi làm từ hai đường cong, và ở đó $\alpha$ thay đổi chậm theo $\eta$. Tập P12 có phần này.
- *Bước ấy nằm chính xác ở đâu?* Chúng tôi đặt cả $\eta$ vào giữa kim loại và ion phản ứng. Trong dung dịch loãng, một phần rơi trong đám mây. Nó làm đổi cái đẩy, và làm đổi cả số ion chờ ở ranh giới. Chương 4 có độ lớn của phần này.
- *Nồng độ của ai?* $j_0$ phụ thuộc nồng độ của cả hai dạng (@exr:btv-exchange-and-concentration). Một cái bảng cho $j_0$ mà không cho nồng độ thì chỉ cho một nửa thông tin.
- *Diện tích nào?* Mọi mật độ dòng điện trong chương này tính theo diện tích bạn nhìn thấy. Một điện cực nhám có bề mặt thật lớn hơn nhiều. Một phần chỗ lệch giữa các bảng có thể đến từ đó.
- *Điện áp lúc nghỉ của pin nhiên liệu.* Với hydrogen và không khí, chúng tôi chờ đợi gần 1,2 V, mà chồng pin cho 0,95 V. Có thể một phản ứng khác nhận electron ở phía oxygen, hoặc một ít hydrogen lọt qua màng. Bộ số liệu này không nói được là cái nào. Chương 12 nói về những điện cực có hai phản ứng.
- *Độ dốc 82 mV.* Chúng tôi tìm ra nó với một điện trở như nhau ở mọi mức tải. Nếu màng khô hơn ở các mức tải nhỏ, một phần của độ dốc thuộc về màng. Các tác giả của bộ số liệu còn đo bằng những sóng nhỏ, và các phép đo ấy có thể trả lời câu hỏi. Chúng tôi đã không dùng chúng.
- *Chì trong acid.* Một bảng cho $j_0$ trên chì, một bảng khác cho quá thế ở 1 mA/cm², và chúng lệch nhau 37 lần. Chúng tôi chưa tìm ra bảng nào gần với chì sạch hơn.

## Các bài thực hành

Chưa có ai làm @lab:btv-seven-resistors cho cuốn sách này. Dự báo dựa trên ba con số tự nghĩ ra, và các số đọc trong bài là mô phỏng. Trong mô phỏng, độ dốc $b$ ra lớn quá 9 phần trăm và điện trở ra nhỏ quá 9 phần trăm. Kế hoạch đầu tiên có năm điện trở 100 ôm và 30 ôm trong giấm. Người đọc thứ hai đã tính độ dẫn điện từ các ion và thấy giấm có điện trở lớn hơn nhiều, nên chúng tôi đổi các điện trở. *Oxygen* là chỗ yếu nhất còn lại. Giả sử giấm chứa 0,25 mmol/L oxygen, mỗi phân tử nhận bốn electron, và nó phải đi bộ qua một lớp đứng yên dày nửa milimét. Khi đó, 10 cm² đồng nhận được khoảng 0,4 mA. Cả ba con số ấy đều là lời đoán. Các lá kim loại thật sẽ cho kết quả kém hơn, vì bề mặt của chúng thay đổi trong một giờ ấy. @lab:btv-logarithm-in-a-fuel-cell dùng số liệu thật. Chúng tôi đọc tệp bằng một chương trình, và chưa có người nào xem qua 220 megabyte của nó.

## Những cuốn sách khác

Sách giáo khoa điện hoá nào cũng có chương này, dưới tên "động học điện cực" hay "sự chuyển điện tích". Có ba thói quen khác nhau. Vài cuốn tính sự khử là dòng điện dương, và khi đó hai hàm mũ của họ đứng ngược lại. Vài cuốn viết $\beta$ cho hệ số chuyển điện tích, hoặc gán $\alpha$ cho sự oxi hoá. Và vài cuốn dùng $\eta$ chỉ cho độ lớn của nó. Hãy nhìn hình đầu tiên có đường cong trước khi so một công thức. Tập P13 đi tiếp với các chất xúc tác, và Tập P12 với chiều cao của ngọn đồi.

## Cùng trao đổi

1. Dòng trao đổi là một dòng điện mà không đồng hồ nào cho thấy. Nó có thật như dòng điện trong một cái đèn không? Điều gì sẽ thuyết phục được một người nghi ngờ nó?
2. Một đường thẳng qua mười chấm cho 116 mV, gần với con số trong sách giáo khoa, và nó sai. Bạn có hay ngừng kiểm tra khi một kết quả trông quen thuộc không?
3. Ắc quy chì chạy được nhờ một phản ứng chậm. Bạn kể được thêm ba thứ quanh mình chỉ tồn tại vì có gì đó chậm không?

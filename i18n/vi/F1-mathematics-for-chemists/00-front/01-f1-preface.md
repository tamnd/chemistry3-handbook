---
title: Lời nói đầu
source: content/F1-mathematics-for-chemists/00-front/01-f1-preface.md
source_hash: 25ba4de4
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên bàn có một tách trà đang nguội dần. Bạn đã thấy cảnh này cả trăm lần. Lúc đầu trà nóng quá, không uống được, và vài phút sau thì ấm vừa miệng. Rồi đến một quãng rất dài, trà chỉ còn ấm hơn căn phòng một chút. Lúc đầu nhanh, sau chậm dần, rồi chậm hơn nữa: đường cong ấy bạn đã biết rồi, bằng chính cái lưỡi của mình.

Đường phản ứng với acid cũng vậy. Một khí phóng xạ phân rã cũng vậy, và một thứ thuốc rời khỏi máu cũng vậy. Trong tất cả những chuyện ấy, tốc độ đi theo lượng còn lại. Các nhà hoá học viết điều đó thành một dòng:

$$ \frac{\mathrm{d}[\mathrm{A}]}{\mathrm{d}t} = -k\,[\mathrm{A}]. $$

Nếu bạn từng gặp một dòng như thế rồi gấp sách lại, tập này viết cho bạn. Dòng ấy là một câu nói. @fig:f1-sentence đọc to nó lên, từ trái sang phải.

::: figure fig:f1-sentence {fig=f1-00-sentence width=1}
Một phương trình tốc độ, đọc như một câu nói. Chất có tên là A, nồng độ của nó đứng trong ngoặc vuông, và thời gian là $t$.
:::

Để *hiểu* dòng này, bạn không cần thêm toán. Bạn cần thêm một ít toán để *dùng* nó: để nói sau một giờ còn lại bao nhiêu, hoặc để tìm $k$ từ một bảng số đo. Mười ba chương của sách nói về việc ấy. Chương nào cũng mở đầu bằng một chuyện của hoá học mà bạn chưa trả lời được. Rồi đến đúng mẩu toán trả lời được nó, và bạn dùng ngay.

## Nếu bạn sợ môn này

Có thể ai đó đã bảo rằng bạn không học được toán. Có thể bạn đã học qua một khoá rồi quên, hoặc đã trượt một khoá. Chúng tôi không hứa rằng sách này dễ. Có những phần khó, và có những trang bạn sẽ phải đọc ba lần, như tất cả chúng tôi đã làm. Điều chúng tôi hứa là thế này. Kí hiệu nào cũng có tên bằng lời. Bước nào cũng nằm trên trang giấy. Sau mỗi kết quả, bạn tự kiểm tra được một con số, nên không bao giờ phải tin suông. Phần lớn những người bị lạc không thiếu năng khiếu. Họ thiếu một bước mà ai đó đã bỏ qua.

## Đọc xong, bạn làm được gì

- Đọc một bảng hay một trục có đầu đề như $10^3\,k/\mathrm{s^{-1}}$, và nói được nó chỉ con số nào.
- Làm việc với luỹ thừa của mười và logarit, và tìm chu kì bán huỷ, bậc phản ứng hay năng lượng từ độ dốc của một đường thẳng.
- Cân bằng một phương trình mà không ai đoán được, và nói nó có bao nhiêu đáp án.
- Tính độ dốc và diện tích từ công thức, và cả từ những số đo có sai số, rồi cho mỗi thứ đúng đơn vị của nó.
- Viết phương trình tốc độ của một phản ứng, giải bằng tay những phương trình đơn giản, và để máy tính đi từng bước qua những phương trình còn lại.
- Tính góc liên kết từ một tệp tinh thể, và nói được khi nào một phân tử khác với ảnh của nó trong gương.
- Nói được một phép đếm chắc đến đâu, và vì sao trong một hộp không khí, không bao giờ mọi phân tử đều ở một bên.
- Quyết định được bỏ số hạng nào của một phương trình, và chứng minh rằng bỏ như thế là được phép.

## Cột mốc

Có hai cột mốc. Ở Chương 7, chất A biến thành B, và B biến thành C. Lần đầu, bạn gặp chuyện này qua 64 mẩu giấy trên bàn, rồi sau đó qua một phương trình. Bạn tìm ra lúc có nhiều B nhất, và lúc ấy có thật trong số liệu của một bài báo năm 1905. Ở Chương 8, bạn tính góc của methane, 109,47 độ, chỉ từ bốn liên kết hoàn toàn giống nhau. Hôm sau, bạn có thể dựng góc ấy bằng bìa cứng và dây.

::: example ex:f1-most-of-b (Một dòng của Chương 7)
A phản ứng với $k_1 = \qty{0.20}{1/min}$, và B với $k_2 = \qty{0.05}{1/min}$. Lúc nào có nhiều B nhất? Công thức của Chương 7 là $t_\mathrm{max} = \ln(k_2/k_1)/(k_2 - k_1)$. Ở đây, nó cho
$$ t_\mathrm{max} = \frac{\ln \qty{0.25}{}}{\qty{-0.15}{1/min}} = \qty{9.2}{min}. $$
Nhà hoá học nào muốn lấy B thì dừng phản ứng sau chín phút. Sau một giờ, hơn chín phần mười đã là C, và chẳng còn bao nhiêu B để giữ. Nếu bạn chưa theo được dòng tính này thì cũng đúng thôi. Học xong Chương 7, hãy quay lại đây.
:::

## Bạn cần gì

- **Hoá học của chương trình phổ thông.** Tập S17 của bộ sách này, về năng lượng và tốc độ của phản ứng, là đủ. Khi một chương dùng nhiều hơn thế, nó ghi rõ trang nào của Tập P1 hoặc P2.
- **Số học và đại số của chương trình phổ thông:** phân số, phần trăm, luỹ thừa, phương trình một ẩn và tam giác vuông. @sec:f1-are-you-ready có hai mươi câu hỏi ngắn. Câu nào cũng ghi tên tập sách của Math 3.0 giúp được bạn.
- **Chưa cần biết giải tích.** Chương 4 và Chương 5 dựng độ dốc và diện tích từ con số không, vừa đủ để dùng. Chứng minh đầy đủ và thêm nhiều bài luyện nằm trong Tập N1 của Math 3.0. Các vectơ của Chương 8 và Chương 9 thì được kể trọn vẹn trong Tập A1.
- **Giấy, bút chì và máy tính bỏ túi** có các phím $\ln$, $\mathrm{e}^x$ và $\sin$. Danh sách cho vài bài thực hành ở nhà nằm ở @sec:f1-kit.

## Sách này được làm và kiểm tra thế nào

Bạn nên biết ai đã làm ra thứ mình đang đọc. Một tác giả lên kế hoạch và dẫn dắt cuốn sách. Các tác tử AI viết phần lớn lời văn, hình vẽ và chương trình, rồi những tác tử khác đọc từng chương và sửa. Máy có thể sai mà vẫn rất bình thản, nên ở đây không có gì chỉ dựa vào lời của máy:

- Một chương trình vẽ từng hình từ đúng công thức hoặc đúng số liệu mà phần chữ dùng.
- Các con số trong ví dụ được tính lại lần nữa, bằng một chương trình không đọc kết quả của chúng tôi.
- Số liệu đo lấy từ các bài báo và các bảng có ghi tên. Các tệp nằm trong kho của sách.
- Một tác tử AI khác, chỉ làm một việc này, đã đọc lại các câu về an toàn và sơ cứu. Chưa có người nào được đào tạo về an toàn đọc chúng.

Có những việc còn chưa làm, và bạn cũng nên biết. Chưa có người nào đọc tập này từ trang đầu đến trang cuối. Chưa có người nào làm thử các bài thực hành: bài thực hành ở nhà nào cũng nói điều đó ngay dòng đầu, và số đo nào chúng tôi in kèm cũng có chữ "mô phỏng". Thời gian ghi cho các bài là do chúng tôi đoán. Nếu làm một bài, có thể bạn là người đầu tiên. Số đo của bạn đáng quý hơn của chúng tôi, nên hãy gửi cho chúng tôi.

Bản tiếng Việt cũng do các tác tử AI viết theo bản tiếng Anh. Chưa có thầy cô nào dạy toán hay dạy hoá bằng tiếng Việt đọc lại nó.

Sách thế nào cũng còn lỗi. Thấy lỗi nào, bạn hãy báo bằng một issue ở github.com/tamnd/chemistry3-handbook. Danh sách thay đổi ghi lại từng chỗ đã sửa.

## Vì sao vài trang có khung Lean

Lean là một chương trình kiểm tra từng bước của một chứng minh. Một suy dẫn có thể mang dấu **Trong Lean**. Khi ấy, một máy tính đã đi theo nó từ dòng đầu đến dòng cuối. Tập P2 nói kĩ hơn về chuyện này (@sec:p2-preface).

Lean không kiểm tra hoá học. Nó kiểm tra rằng một công thức suy ra được từ các giả thiết của mình. Các giả thiết có hợp với tách trà của bạn hay không thì phải hỏi tách trà. Bạn có thể bỏ qua mọi dấu như thế, và phần chữ không mất gì.

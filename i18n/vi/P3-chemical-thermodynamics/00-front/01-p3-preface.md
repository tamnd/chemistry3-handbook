---
title: Lời nói đầu
source: content/P3-chemical-thermodynamics/00-front/01-p3-preface.md
source_hash: 89b28cac
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn để cốc cà phê trên bàn, và nó nguội đi. Chưa ai thấy cuốn phim ấy chạy ngược: một cốc cà phê nguội lấy nhiệt từ không khí rồi sôi lên. Hãy đếm năng lượng, và chẳng có gì phản đối chuyện đó. Không khí có thừa năng lượng, và sổ sách sẽ khớp đến từng jun.

Vậy có một điều khác nói không. Nó nói không với cốc cà phê, với khối nước đá tự lớn lên trong căn phòng ấm, và với mọi động cơ muốn chạy chỉ bằng nhiệt của biển. Cũng chính điều ấy cho biết một cái lò cho được bao nhiêu ammonia, khi nào muối làm tan băng trên đường, và vì sao củ cà rốt mềm đi trong nước đường. Người ta mất khoảng một trăm năm mới tìm ra nó là gì, và viết được nó thành những công thức mà nhà hoá học dùng được. Cuốn sách này đi lại con đường ấy, với một đường biên vẽ quanh mọi thứ mà ta xem xét.

Ở cuối đường có bốn định luật, và chúng nằm trong @fig:p3-four-laws. Chúng rất ngắn. Cái khó là học cách dùng chúng.

::: figure fig:p3-four-laws {fig=p3-00-four-laws width=1}
Bốn định luật của tập này, mỗi định luật có một hình nhỏ và chương nói về nó. Định luật thứ không được đặt tên sau cùng, khi các định luật kia đã có số của mình.
:::

## Đọc xong, bạn làm được gì

- Vẽ một đường biên quanh một vật và lập sổ cho nó: cái gì đi vào dưới dạng nhiệt, cái gì dưới dạng công, mỗi thứ với dấu của nó.
- Nói được một đại lượng có quên con đường hay không, và thử điều đó bằng hai con đường.
- Biến đường ghi của một nhiệt kế thành nhiệt của một phản ứng, kèm độ không đảm bảo, rồi chuyển nhiệt ấy sang một nhiệt độ khác.
- Tính độ biến thiên entropy của một cốc cà phê *và* của căn phòng quanh nó.
- Nói được năng lượng nào giảm trong một cái chai đậy kín, năng lượng nào giảm trong một cái cốc để hở, và vì sao nhà hoá học cần cả hai.
- Biết một chất sẽ đi về phía nào: vào hơi, vào tinh thể, hay qua một vách ngăn.
- Chỉnh lại áp suất khi một chất khí không nghe lời, và chỉnh lại nồng độ khi một dung dịch không nghe lời.
- Tìm điểm cân bằng của một phản ứng từ các bảng nhiệt, ở mọi nhiệt độ và áp suất mà các bảng ấy vươn tới.
- Nói được bạn chắc chắn đến đâu, và phép đo nào sẽ làm bạn chắc chắn hơn.

## Cột mốc

Năm 1923, hai nhà hoá học cho nitơ và hydrogen chảy chậm qua một chất xúc tác nóng trong một cái ống sắt. Ở 450 °C và 100 atmôtphe, 16,35 phần trăm khí ở sau ống là ammonia [@larson1923]. Trong Chương 13, bạn tính con số ấy trước khi nhìn vào nó. Muốn thế, bạn không cần ống nào cả. Bạn cần vài hàng của một bảng, có nhiệt, entropy và nhiệt dung, cùng những gì bốn định luật nói về chúng.

Lần thử đầu cho 16,2, và trông thật tuyệt. Rồi bạn sửa lí thuyết cho đúng hơn, và nó cho 16,9, xa hơn trước. Đừng dừng ở đó. Điều bạn làm tiếp theo, với chỗ lệch này và 27 điểm khác, mới là cột mốc thật của cuốn sách: bạn tìm ra sự nghi ngờ nằm ở đâu.

## Bạn cần gì

Bạn cần mol, phương trình hoá học và chất khí của Tập P1, cùng nhiệt và cân bằng của Tập P2. Từ Tập F1, bạn cần logarit, độ dốc, diện tích dưới một đường cong và, từ Chương 6 trở đi, độ dốc khi một thứ được giữ yên. @sec:p3-are-you-ready có mười hai câu hỏi, và câu nào cũng chỉ ra trang sách giúp được bạn.

Bạn không cần phải từng thích môn này. Có thể bạn đã thi đỗ nó với một tờ công thức, mà vẫn không nói được $\Delta G$ *là* gì. Vậy thì @sec:p3-if-you-had-it-once được viết cho bạn.

## Cuốn sách này được làm và kiểm tra thế nào

Một tác giả lập kế hoạch và dẫn dắt bộ sách. Các tác nhân AI viết phần lớn lời văn, hình vẽ và chương trình của tập này. Mỗi chương có hai tác nhân AI khác đọc, một đọc phần hoá học và một đọc phần an toàn. Rồi một tác nhân đọc liền một mạch cả mười bốn chương để tìm những dấu, kí hiệu và con số không khớp nhau, và sửa những gì tìm thấy. Bản tiếng Việt cũng do một tác nhân AI viết, và hai tác nhân khác đọc lại. Máy có thể sai trong những câu văn hoàn hảo, nên chúng tôi không dừng ở đó:

- Các chương trình tính các con số và vẽ các hình. Nhiều chương trình trong số ấy dừng lại khi lời văn nói một con số khác.
- Các giá trị đo đến từ những bài báo và bảng có ghi tên. Các tệp nằm trong kho lưu trữ của cuốn sách.
- Con số nào do chúng tôi đặt ra cho một bài tập hay một hình thì có chữ "tự đặt ra" ở bên cạnh.
- Tác nhân lo về an toàn chỉ làm việc ấy. Chưa có người nào được đào tạo về an toàn đọc các trang của nó.

**Những gì chưa làm.** Chưa có người nào đọc trọn cuốn sách này. Chưa có người nào làm thử bài thực hành ở nhà nào của nó, và trang của mỗi bài đều nói rõ như thế. Ngoài chúng tôi, chưa ai thử cột mốc. Có vài bài báo chúng tôi chỉ đọc phần tóm tắt, và ghi chú của chương nói rõ đó là bài nào. Các bảng trong những bài báo cũ do chương trình gõ lại, và phần lớn chưa được người nào so với bài báo. Chưa có giáo viên nào xem các từ tiếng Việt. Nếu bạn làm một bài thực hành hay so một bảng, có thể bạn là người đầu tiên. Hãy cho chúng tôi biết bạn thấy gì.

Cuốn sách sẽ có lỗi. Xin hãy báo từng lỗi ở github.com/tamnd/chemistry3-handbook. Danh sách các thay đổi ghi lại mọi chỗ sửa.

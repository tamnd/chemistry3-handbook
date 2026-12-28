---
title: Ghi chú
source: content/M2-solid-state-chemistry/06-what-holds-salt-together/notes.md
source_hash: ea8f6d29
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1921, Ewald tách tổng khó thành hai tổng nhanh [@ewald1921]. Năm 1932, trong một bài báo, H. M. Evjen hỏi những tinh thể ion nào bền [@evjen1932], và ngày nay phép cộng theo các khối trung hoà mang tên ông. Cũng năm ấy, Born và Mayer bước từ luỹ thừa sang hàm mũ [@bornmayer1932]. Một năm sau, Mayer cho thấy các đám mây hút mạnh hơn người ta tưởng, và điều đó giải thích kiểu của caesium chloride [@mayer1933].

Bài báo năm 1956 của Benson dài ba trang và có chữ "simple", nghĩa là "đơn giản", ở nhan đề [@benson1956]. Năm 1985, David Borwein, Jonathan Borwein và Keith Taylor chứng minh cách cộng nào có chỗ dừng và cách nào không [@borwein1985]. Tổng theo những quả cầu lớn dần là một trong những tổng không bao giờ dừng lại.
:::

## Cho thầy cô

::: note {for=teachers}
Khó khăn chính ở đây là một khó khăn lặng lẽ. Người học coi tổng Coulomb là năng lượng mạng lưới, và vì nó chỉ lớn hơn 9 %, không có gì báo cho họ biết. Hãy để họ tự tay viết bảng cân đối bốn phần một lần, có ghi dấu. Khó khăn thứ hai là ý nghĩ về từng cặp: hãy hỏi chloride nào thuộc về sodium nào, trước khi bạn cho xem bất cứ tổng nào.

Bài thực hành trên giấy hợp nhất cho hai người, một người trượt và một người đo. Ion gần nhất và hai hàng xóm của nó gần như xoá nhau, nên đo sơ sài thì tổng cũng sơ sài. Đây là chỗ tốt để nói về những hiệu nhỏ của các số lớn. Không cần làm vỡ tinh thể nào trong lớp. Nếu có người muốn xem, một đoạn phim cho thấy đúng điều đó mà không có mảnh vụn.

Phép dẫn ra $n$ cần hai lần lấy đạo hàm. Một lớp chưa học giải tích có thể nhận @eq:hld-exponent như cho sẵn và làm bài thực hành với bảng.
:::

## Các con số lấy từ đâu

**Đo được.** Các áp suất trên muối và môđun nén khối của nó ở 25 °C [@decker1972]. Hai hàng của bài thực hành số liệu nằm trong thư mục `squeeze`; một chương trình đã chép chúng hai lần từ ảnh của trang giấy, một người đọc thứ hai, cũng là một chương trình, đã so với trang giấy, và chưa có người nào làm việc ấy. Cạnh ô mạng và môđun nén khối của sáu muối ở gần độ không tuyệt đối [@doll1997], trong đó bài báo lấy các môđun từ những công trình khác. Giá của một lần tách [@gutshall1965]. Nhiệt độ Debye của muối [@lewis1967]. Môđun nén khối của $\ce{MgO}$, theo một bài báo về sau [@drummond2002]. Các áp suất mà ở đó muối đổi kiểu [@badin2021; @rastogi2022], lấy từ phần mở đầu của hai bài báo. Cạnh ô mạng của muối lấy từ một tệp mở [@cod9003308], còn cạnh của $\ce{KCl}$ và $\ce{MgO}$ lấy từ một bảng năm 1953 [@swanson1953a].

**Tính ra.** Mọi hằng số, mọi tổng từng phần, lực hút của từng lớp, năng lượng của hai nửa và của việc trượt. Chương trình của chúng tôi dùng các hằng số cho lực đẩy và cho các đám mây của một bài báo mở [@zykova2005], và cộng chúng trên nhiều lớp với hai nửa cứng đơ. Năng lượng của mặt $(100)$ ra 0,211 J/m², còn bài báo có khoảng 0,206 cho mô hình của họ, ở đó các ion được phép dời chỗ. Chất $\ce{LiF}$ trong phần tự kiểm tra của Mục 6.4 dùng các hằng số của một bài báo khác [@devereux2026]. Các lượng nhiệt đứng sau chiếc thang được giải thích ở I1.

**Vẽ ra.** Các đường cong ở @fig:hld-slope, các hình màu vàng ở @fig:hld-road, hình của kim loại và dáng của các đám mây ở @fig:hld-ewald.

**Bịa ra.** Đường cong ở @fig:hld-squeeze-curve là một mô hình của chúng tôi. Hai kiểu ở @fig:hld-check-which-gains, các chất rắn X, Y, Z và câu sai trong phần bài tập cũng vậy.

**Chưa đọc trọn.** Trong các bài báo năm 1921, 1932 và 1956, chúng tôi chỉ đọc nhan đề, và với các bài năm 1933, 1965, 1967 và 1985 thì chỉ đọc phần tóm tắt. Công thức của Benson lấy từ một trang mở [@mathworldbenson2026] và được một chương trình thử lại ở đây. Nó không được chứng minh.

**Không tìm thấy.** Giá đo được cho các nhát cắt dọc theo $(110)$ và $(111)$ của muối, và một nghiên cứu với người học về ba ý cuối của @sec:hld-ideas.

## Chương này dẫn đến đâu

Chương 7 nói về những chất rắn mà tổng của chương này không dùng được. Ở Chương 9, một ion rời khỏi tinh thể, và bạn sẽ thấy cái giá nhỏ hơn nhiều so với 787 kJ/mol của mạng. Ở Chương 13, một ion đi xuyên qua chất rắn. Kim loại uốn cong thế nào là chuyện của M8, và một mặt mới làm gì với một chất khí là chuyện của P8. Chiếc thang làm từ nhiệt, công thức ngắn của Kapustinskii và câu hỏi muối nào có thật đều nằm ở I1.

## Hãy trò chuyện

1. Sau bốn phần, ước tính của muối còn hụt 2 %. Khi nào thì một bảng cân đối là đủ tốt? Ai quyết định điều đó?
2. Một tác giả chọn các hằng số sao cho mô hình cho ra đúng tinh thể, rồi nói rằng mô hình "giải thích" tinh thể. Bạn sẽ hỏi gì?
3. Một nhà toán học nói rằng tổng theo các quả cầu không có giá trị nào. Một nhà vật lí nói rằng muối có một năng lượng. Cả hai có thể cùng đúng trong một câu không?

Và một thứ để cho người khác xem. Hãy đặt hai tờ giấy của bài thực hành trước mặt một người, trượt một tờ đi một bước, và hỏi xem hai nửa hút hay đẩy nhau. Rồi cho xem hai hàng của kim loại và hỏi lại.

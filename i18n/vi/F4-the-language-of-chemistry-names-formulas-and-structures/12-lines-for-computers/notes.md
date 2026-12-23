---
title: Ghi chú
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/notes.md
source_hash: 38859133
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Người ta đã muốn có một dòng như thế từ trước khi có SMILES. Năm 1949, William Wiswesser nghĩ ra một cách viết mô tả được những phân tử phức tạp trong một dòng [@wikipediawln2026]. Cách ấy viết số cho các mạch và chữ cái cho các nhóm. Ethane là `2H`, methanol là `Q1`, acetone là `1V1`, và diethyl ether là `2O2`. Nó ngắn hơn mọi dòng trong chương này. Bù lại phải có cả một cuốn sách dày ghi quy tắc, vì mỗi chữ cái là của một nhóm mà bạn phải học thuộc. Hãy so `1V1` với `CC(=O)C`: trong hai dòng ấy, dòng nào bạn đọc được ngay từ ngày đầu?
:::

::: note {for=history}
Trong những năm 1980, David Weininger đi theo hướng ngược lại. Ông không tìm dòng ngắn nhất nữa, mà giữ những kí tự nhà hoá học nào cũng biết: kí hiệu của các nguyên tố [@weininger1988; @wikipediasmiles2026]. (Về bài báo của ông, chúng tôi chỉ biết nhan đề.) Các quy tắc còn lại viết vừa một trang giấy. Người ta học chúng trong một buổi chiều, và bạn vừa làm xong việc ấy.
:::

::: note {for=history}
InChI bắt đầu vào năm 2000, là một dự án chung của IUPAC và viện tiêu chuẩn NIST [@heller2015]. Những người làm ra nó không cần một dòng cho người đọc. Họ cần một dòng mà chương trình nào cũng viết giống nhau và ai cũng được dùng. InChIKey ra đời sau đó, vào năm 2007, khi người ta thấy các công cụ tìm kiếm trên mạng cắt rời những dòng dài [@inchifaq2026].
:::

## Ngày nay dùng ở đâu

Hãy mở trang của một chất bất kì trong PubChem, và dưới *Names and Identifiers* bạn thấy cả bốn mã ở cùng một chỗ [@pubchem2026]. Trong Wikipedia, chúng nằm trong ô thông tin ở bên phải trang. Nếu bạn chép khoá từ đó vào ô tìm kiếm, bạn sẽ gặp những trang khác về cùng hình vẽ ấy bằng nhiều thứ tiếng, vì khoá không thuộc về tiếng nào.

Tên cũng đổi thành dòng được. Chương trình miễn phí OPSIN đọc một tên hệ thống rồi dựng cấu tạo từ đó. Những người làm ra nó cho biết trong các phép thử của họ, nó đọc được khoảng 99 phần trăm số tên, và hơn 99,8 phần trăm số cấu tạo thu được là đúng [@lowe2011]. (Chúng tôi chỉ đọc phần tóm tắt.) Vậy các tên của Chương 8 đến Chương 11 và các dòng của chương này mang cùng một lời nhắn.

## Từ đây đi tiếp

Chương 13 đưa các mã này ra ngoài, đến những cái nhãn, bao gói và chai lọ cũ. Ở Tập F5, bạn dùng một chương trình đọc và viết những dòng này thay cho bạn. Tập F9 mở chương trình ấy ra: nó tìm các vòng thế nào, nó đánh số các nguyên tử thế nào mà không phải thử hàng tỉ cách, và nó tìm một mảnh phân tử trong một trăm triệu hợp chất thế nào.

## Những cuốn sách khác

Bản mô tả mở của SMILES có trên mạng và đọc miễn phí [@opensmiles2016]. Nó viết cho những người làm chương trình, và phần nói về tay có những hình vẽ tốt. Bài báo về InChI của Heller và các đồng tác giả cũng miễn phí [@heller2015]. Bài ấy kể trên đường đi người ta đã phải quyết định những gì, chẳng hạn làm gì với một hydrogen cứ đổi chỗ mãi.

## Cùng trao đổi

1. Một công ty lưu các phân tử của mình bằng SMILES chính tắc của một chương trình. Mười năm sau, chương trình ấy không còn nữa. Đáng lẽ công ty nên lưu thêm gì?
2. Sổ đăng kí CAS là của một hội bán quyền tra cứu, còn InChI thì miễn phí. Nhà hoá học được gì từ mỗi bên, và ai nên trả tiền cho một thứ như thế?
3. Với một phân tử chưa ai làm ra, bạn sẽ cho nó một SMILES, một khoá hay một số CAS? Câu trả lời của bạn nói gì về chỗ khác nhau giữa một hình vẽ và một chất?

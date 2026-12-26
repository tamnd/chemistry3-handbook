---
title: Ghi chú
source: content/Q1-quantum-chemistry/05-the-hydrogen-atom/notes.md
source_hash: 5570dc0b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Bài báo đầu tiên của Schrödinger về phương trình sóng ra năm 1926, và nó bàn ngay đến nguyên tử hydrogen [@schrodinger1926]. Chúng tôi biết nhan đề của bài và những gì các sách sau này viết về nó, chứ không biết nội dung. Lúc ấy, công thức cho các mức đã mười ba tuổi. Bohr có nó từ năm 1913, từ các vòng tròn.
:::

::: note {for=history}
Độ dịch của Bohr cho một hydrogen có khối lượng 3 thì có thể tính lại được. Các khối lượng góp vào đó $\frac23 \times 1/1836$, tức là 3,6 phần trong 10 000, đúng con số ông tìm ra [@kragh2023]. Hiệu ứng của khối lượng 2 nhỏ hơn, $\frac12 \times 1/1836$, hay 2,7 phần trong 10 000. Khối lượng mà ông tìm đáng lẽ cho bước lớn hơn, nhưng trong hydrogen thường có ít hạt nhân ấy hơn rất nhiều.
:::

## Các con số của chúng tôi

Các hằng số $a_0$ và $E_\mathrm{h}$, khối lượng của các hạt nhân và bán kính của proton là các giá trị của năm 2022 [@codata2022]. Một chương trình đã tính mọi mức, nút, ngọn đồi, trung bình và tỉ lệ từ các công thức của chương này, và tính lại các tỉ lệ và trung bình lần thứ hai bằng cách cộng những bước nhỏ. Các đường cong của bút chì dùng @eq:hat-line-numbers với bước 10 pm. Các bước sóng đo được lấy từ cơ sở dữ liệu của NIST [@kramida2024]. Mỗi bước sóng là trung bình của các phần nhỏ của một vạch, và cơ sở dữ liệu tính nó từ các mức năng lượng đo được. Trung bình của hai nguyên tử không lấy theo cùng một cách. Chúng tôi lấy trung bình đơn giản của các mức nhỏ có $n = 2$, mỗi mức tính với số trạng thái của nó. Với deuterium, đó đúng là mức mà cơ sở dữ liệu cho, 10,201605 eV. Với hydrogen, cơ sở dữ liệu cho 10,198836 eV, còn trung bình đơn giản là 10,198830 eV. Vì sao hai số khác nhau thì chúng tôi không biết. Khối lượng trong @lab:hat-the-heavy-line chịu ảnh hưởng của điều này, và phần lớn sai số 0,9 % của nó đến từ đây. Vậy có người sẽ nói: các bạn so một phép tính với một phép tính. Các mức ở phía sau là số đo, và với bảy trong tám vạch, cơ sở dữ liệu còn ghi cả bước sóng đọc trực tiếp từ ánh sáng. Các bước sóng ấy khớp với các trung bình trong vòng vài phần triệu.

Trong năng lượng của một mức còn có một phần nhỏ do kích thước của hạt nhân và do trường ánh sáng xung quanh nó. Cả hai nhỏ hơn nhiều so với phần sót 10 phần triệu mà bạn đã thấy trong @fig:hat-rest-that-is-left.

## Một câu hỏi còn bỏ ngỏ

Một proton lớn bao nhiêu? Trong @exr:hat-inside-the-proton, bạn thấy rằng muon cảm thấy kích thước của proton nhiều hơn electron rất nhiều. Năm 2010, một nhóm đo kích thước ấy bằng cách này và tìm được 0,8418 fm. Giá trị khuyên dùng năm ấy, đo bằng electron, là 0,8775 fm, và hai giá trị cách nhau bảy lần độ không chắc chắn [@gao2021]. Giá trị của năm 2022 là 0,841 fm [@codata2022], nên có vẻ các muon đã đúng. Chính xác thì cái gì đã sai trong các phép đo cũ bằng electron, người ta không biết hết trong từng trường hợp, và đã có kế hoạch cho những phép đo mới để tìm ra.

## Chương này dẫn đến đâu

Chương 6 đặt hai electron vào một hàm và cho mỗi electron một spin. Chương 7 hỏi một hàm sai có thể tốt đến mức nào, và nguyên tử của chương này làm trọng tài, vì ở đây ta biết câu trả lời đúng. Chương 8 cần các con số của chương này với $Z = 2$. Ở Chương 10, hai hàm 1s gặp nhau. Những năng lượng nhỏ mà ta để sót lại là đề tài của Q6. Các phần nhỏ của một vạch thuộc về P5.

## Các sách khác

Bài báo về những cái vòng đo được dài bốn trang, trang thứ hai có hình vẽ của thiết bị [@stodolna2013]. Bài lịch sử các hydrogen nặng của Kragh thì dài và dễ đọc, và đầy những phát hiện hoá ra không phải là phát hiện [@kragh2023]. Các cuộc phỏng vấn của Stefani và Tsaparlis cho thấy sinh viên giải thích orbital thế nào, ở trình độ của cuốn sách này [@stefani2009]. Chúng tôi chỉ biết phần tóm tắt.

## Hãy trò chuyện

1. "Phương trình chính xác, mà câu trả lời lại sai 1 phần trong 1900." Làm sao cả hai điều cùng đúng được?
2. Bốn hằng số cho ra màu của một ngọn đèn. Đây có phải là một lời giải thích cho các màu ấy không, hay chỉ là một cách ngắn hơn để viết chúng ra?
3. Một tờ báo viết: "Bức ảnh đầu tiên chụp một orbital." Bạn sẽ hỏi tác giả điều gì?

Và một thứ để cho mọi người xem. Hãy cùng một người bạn bóc một củ hành và xếp các lớp vỏ thành một hàng, từ nhỏ nhất đến lớn nhất. Hỏi xem phần lớn củ hành nằm ở đâu. Rồi hỏi electron của hydrogen ở đâu, và vì sao hai câu trả lời có điểm chung.

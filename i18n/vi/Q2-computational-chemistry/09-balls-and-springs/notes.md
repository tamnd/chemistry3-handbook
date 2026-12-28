---
title: Ghi chú
source: content/Q2-computational-chemistry/09-balls-and-springs/notes.md
source_hash: "700a0e0f"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1964, A. Rahman cho 864 quả cầu chuyển động trên một máy tính tên là CDC 3600, với một đường cong của cặp cho argon ở 94,4 K [@rahman1964]. Ông so các lớp và sự lang thang của các quả cầu với thí nghiệm. Chúng tôi chỉ đọc bản tóm tắt bài báo của ông. Năm 1967, Loup Verlet làm những lần chạy với 864 quả cầu ở nhiều nhiệt độ và khối lượng riêng [@verlet1967]. Quy tắc cho bước mang tên ông, và quy tắc của chúng ta là một dạng của nó cho ra cả vận tốc.
:::

::: note {for=history}
Các trường lực cho những mạch dài được khớp với thứ mà người ta đo hoặc tính được vào thời ấy. Năm 1995, các điện tích của một trường lực nổi tiếng đến từ phương pháp Hartree-Fock với một bộ hàm nhỏ, vì khi đó những phép tính như thế làm được cho các mảnh của một protein [@cornell1995]. Một hằng số có thể sống lâu hơn nhiều so với lí do của nó. Khi dùng một trường lực, hãy tra xem nó đã được khớp với cái gì.
:::

## Các con số của chúng tôi

*Cái hộp.* Mọi lần chạy với 108 quả cầu là của chúng tôi. Các vị trí, các năng lượng và các số đếm nằm trong `data/Q2/argon-108`, cùng với chương trình đã tạo ra chúng. Chương trình Go của chương này được viết riêng, không dựa vào chương trình ấy. Nó cho cùng lần chạy đầu tiên, đến mọi chữ số được in ra.

*Đường cong của cặp.* Nó là đường cong của P6, Chương 10, và nó đã được khớp với một chất khí. Chúng tôi cắt nó ở 0,8 nm và thêm một số hạng thẳng nhỏ. Một cái hộp thấy được toàn bộ lực hút sẽ được giữ chặt hơn.

*Hai hạt giống thì chưa đủ.* Hai lần chạy yên khác nhau 1,4 K và 0,07 kJ/mol cho mỗi quả cầu. Như thế nhiều hơn phần ngẫu nhiên trong một lần chạy có thể cho. Năng lượng có trong hộp lúc chúng tôi thả nó ra phụ thuộc vào bước làm nguội cuối cùng.

*Các phân tử nhỏ.* Các lò xo và các phép xoắn được khớp với những điểm mà chúng tôi tính bằng GFN2-xTB và MMFF94. Chúng nằm trong `data/Q2/small-field`. Chọn các điểm khác thì các chữ số cuối sẽ khác.

*Các thời gian ở Mục 1.* Chúng đến từ một máy chủ cùng lúc đang làm việc khác. Đừng coi chúng là một phép thử các chương trình. Chúng tôi chỉ nhìn vào các luỹ thừa của mười.

*Điều chưa ai làm.* Chưa có người nào làm hết hai bài thực hành. Các con số trong đó đến từ một chương trình.

## Một câu hỏi còn bỏ ngỏ

Đỉnh thứ nhất của cái hộp của ta nằm xa quá 3 %, và P6 thấy rằng cái hộp lớn hơn của nó được giữ quá chặt. Cũng hai con số ấy, cỡ và độ sâu, đã đúng cho chất khí. Có phải tại dạng của đường cong, với các luỹ thừa 12 và 6? Hay tại nguyên tử thứ ba, thứ làm thay đổi lực hút của một cặp khi các nguyên tử ở gần nhau? Với các lần chạy của chương này, chúng tôi không nói được. Cần một đường cong của cặp tinh hơn, và một lần chạy có và một lần chạy không có nguyên tử thứ ba.

## Chương này dẫn đến đâu

Q5 giữ nhiệt độ và áp suất của một cái hộp, cho nó chạy lâu hơn, và lấy ra các năng lượng tự do. Q7 giải thích lực hút có luỹ thừa sáu. Q10 có những trường lực biết học. Chương 13 lấy một hộp nước. P6, Chương 13 có lối đi khác qua một chất lỏng, với sự ngẫu nhiên thay cho thời gian.

## Các sách khác

F1, Chương 7 trình bày bước theo thời gian như một phần của toán học, và F5, Chương 8 có nó cho các phản ứng. O1, Chương 5 giải thích vì sao butane nghỉ ở chỗ nó nghỉ. Hãy lấy chương trình của chương này và đổi độ sâu của cặp còn một nửa. Nhìn các lớp, và nhìn nhiệt độ sau lần chạy đầu tiên.

## Hãy trò chuyện

1. Một đoạn phim cho thấy một protein gập lại, màu sắc rực rỡ. Những phần nào của phim đã được tính ra, và những phần nào do ai đó chọn?
2. Một trường lực cho khối lượng riêng của một chất lỏng đúng đến 1 %. Những người làm ra nó đã dùng chính khối lượng riêng này để khớp. Sự khớp nhau ấy cho thấy điều gì?
3. Bạn có một tuần trên một máy tính. Bạn làm một lần chạy dài, hay mười lần chạy ngắn với những hạt giống khác nhau? Với câu hỏi nào thì bạn sẽ chọn cách kia?

Và một việc để làm. Hãy tìm một đoạn phim về một phân tử đang chuyển động, trên mạng hoặc trong một buổi nói chuyện. Tìm ba thứ: thời gian từ đầu đến cuối, trường lực, và một con số đã được so với một phép đo. Hãy kể cho ai đó biết bạn đã không tìm thấy thứ nào.

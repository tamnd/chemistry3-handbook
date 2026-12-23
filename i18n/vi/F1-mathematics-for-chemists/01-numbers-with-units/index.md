---
title: Con số đi kèm đơn vị
source: content/F1-mathematics-for-chemists/01-numbers-with-units/index.md
source_hash: 6be1b918
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:uni-one-row {fig=f1-01-one-row width=1}
Một hàng trong bảng và hai người đọc. Ai đọc đúng?
:::

Trên bàn có một cốc nước, và trong cốc dường như không có gì chuyển động. Nhưng các phân tử nước không bao giờ đứng yên. Hãy tưởng tượng bạn chọn ra một phân tử. Các phân tử bên cạnh xô nó bên này, đẩy nó bên kia, và dần dần nó rời xa chỗ cũ. Nó đi nhanh đến mức nào thì đo được. Kết quả đo gọi là hệ số khuếch tán $D$ của nước. Lúc này bạn chỉ cần biết một điều về nó: $D$ lớn thì các phân tử rời đi nhanh.

Bạn đi tra bảng. Tiêu đề của bảng ghi "$D \times 10^9$, m²/s", và ở hàng 25 °C có con số 2,296 [@dietrich2018]. @fig:uni-one-row cho thấy hai bạn học sinh ghi gì vào vở:

- An viết $D = 2{,}296 \times 10^{9}$ m²/s.
- Bình viết $D = 2{,}296 \times 10^{-9}$ m²/s.

Hai bạn tra cùng một bảng, và không ai bấm máy sai. Vậy mà hai kết quả chênh nhau $10^{18}$ lần. Một mét so với quãng đường ánh sáng đi trong một trăm năm cũng chênh nhau chừng ấy. Ta hãy bỏ phiếu:

1. An đúng. Bảng ghi "nhân $10^9$", nên bạn ấy nhân.
2. Bình đúng. Bảng ghi "nhân $10^9$", và chính vì thế phải chia.
3. Không ai biết được. Tác giả của bảng phải nói rõ ý mình.

Có lẽ đơn vị sẽ giúp bạn. Đó là mét vuông trên mỗi giây. Nghe như có người đang sơn một bức tường. Diện tích thì liên quan gì đến một phân tử rời khỏi chỗ của nó?

::: figure fig:uni-still-water {fig=f1-01-still-water width=1}
Một phân tử nước được đánh dấu giữa các phân tử khác, lúc đầu và ở hai thời điểm sau. Đường đi này chỉ là một ví dụ, do máy tính tạo ra ngẫu nhiên. Phân tử cần bao lâu để đi được một xentimét?
:::

@sec:read-the-head cho thấy cách đọc tiêu đề của bảng, và phần lớn người làm hoá học dừng ở đó. @sec:the-units-check-the-equation thì chưa dừng. Ta chỉ lấy mỗi đơn vị, cái mét vuông trên giây kì lạ kia, và làm ra từ đó một khoảng thời gian. Khi ấy bạn tự thấy con số nào trong hai con số là không thể có.

Chương này nói về chuyện đó. Ở trường, đơn vị thường như cái nhãn dán vào sau kết quả để khỏi bị trừ điểm. Trong hoá học, đơn vị là một phần của phép tính. Nó cho bạn biết phải nhân với cái gì, nó chỉ ra chỗ bạn sai, và đôi khi nó tìm ra cả công thức.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một con số trong bảng hay trên trục đồ thị khi tiêu đề có luỹ thừa của mười;
- đổi một đơn vị bất kì bằng một chuỗi thừa số, và thấy ngay giữa chừng nếu có thừa số bị lộn ngược;
- tìm đơn vị của một hằng số từ phương trình chứa nó;
- dùng đơn vị để phát hiện một công thức sai, và nói được đơn vị không phát hiện được những lỗi nào;
- ghi đúng đơn vị cho độ dốc của một đồ thị;
- phân biệt một hiệu nhiệt độ với một nhiệt độ.

## Bạn đã sẵn sàng chưa?

1. $10^{9} \times 10^{-12}$ bằng bao nhiêu, và $1/10^{-9}$ bằng bao nhiêu?
2. $x$ bằng bao nhiêu nếu $x \times 10^3 = 5$?
3. Một lít bằng bao nhiêu xentimét khối?
4. Mol là gì, và một mol có bao nhiêu phân tử? Cả hai câu trả lời nằm ở @sec:a-count-made-by-a-scale.
5. Người ta làm nóng chất khí trong một cái hộp kín. Trong $pV = nRT$ có những đại lượng nào?

Đáp án là $10^{-3}$ và $10^{9}$; 0,005; 1000; lượng chất có $6{,}022 \times 10^{23}$ hạt; và áp suất, thể tích, lượng chất, nhiệt độ cùng hằng số khí $R$.

## Dự đoán

Cốc nước đứng yên thật lâu, không ai khuấy. Một phân tử cần khoảng bao lâu để rời xa chỗ cũ 1 cm: một giây, mười phút hay nửa ngày? Còn 2 cm thì bao lâu? Hãy ghi ra hai khoảng thời gian. @sec:the-units-check-the-equation sẽ trở lại với chúng.

---
title: Nhiệt và cái trần
source: content/M1-polymer-chemistry/08-heat-and-the-ceiling/index.md
source_hash: a96c9b20
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai loại rác đến một nhà máy. Một loại là những khối trong suốt, thuỷ tinh hữu cơ từ đèn và biển hiệu cũ. Loại kia là những chiếc túi mỏng bằng polyethylene (polietilen). Cả hai đều là mạch các nguyên tử carbon (cacbon), cả hai đều được làm ra bằng cách mở các liên kết đôi, và bây giờ cả hai được nung nóng trong bình kín không có không khí.

Từ các khối ấy đi ra phần lớn là một chất lỏng duy nhất. Đó là methyl methacrylate (metyl metacrylat), monomer mà ngày trước người ta đã dùng để làm ra chúng, và một nhà máy như thế lấy lại được gần như toàn bộ [@deng2023]. Từ các túi thì monomer không trở về theo cách ấy. Nó cần nhiều nhiệt hơn, nhiều phản ứng phụ chạy cùng một lúc, và chỉ lấy lại được một ít monomer [@lohmann2024]. Cái bạn nhận được là một hỗn hợp phân tử dài và ngắn. Chất dẻo nóng toả ra hơi độc và dễ cháy, nên tất cả những việc này chỉ diễn ra ở các nhà máy thu lấy hơi ấy và dùng nó.

::: figure fig:cei-opening {fig=m1-08-opening-zip-and-rope width=1}
Hai kết cục của một mạch, vẽ bằng hình ảnh. Mạch bên trái mở ra như một chiếc khoá kéo, đơn vị này sau đơn vị kia, từ đầu mạch. Mạch bên phải đứt như một sợi dây thừng cũ, lúc chỗ này lúc chỗ khác. Hình vẽ một ý tưởng, không theo tỉ lệ.
:::

Một chiếc khoá kéo và một sợi dây thừng đứt. Thật dễ nói rằng mạch này có liên kết yếu còn mạch kia có liên kết mạnh. Nhưng cả hai mạch đều được giữ bằng liên kết đơn giữa các nguyên tử carbon. Và chiếc khoá kéo có một thói quen lạ: ở nhiệt độ phòng nó tự đóng lại, còn ở nhiệt độ cao thì cũng chiếc khoá ấy tự mở ra. Ở đâu đó giữa hai nơi phải có một nhiệt độ mà nó không quyết định được.

Chương này đi tìm nhiệt độ ấy. Bạn không cần định luật mới nào. Bạn cần nhiệt mà một mạch toả ra khi lớn lên, sự tự do mà một monomer mất đi, và thế cân bằng giữa hai thứ mà bạn đã biết từ Tập P3.

## Mục tiêu

Sau chương này bạn có thể:

- ước lượng nhiệt của sự lớn lên từ hai liên kết, và so sánh ước lượng với giá trị đo được;
- nói vì sao phần entropy mất đi gần như nhau ở nhiều monomer;
- tính nhiệt độ trần cho một nồng độ đã cho, và lượng monomer còn lại ở dưới nó;
- sắp xếp các monomer theo độ chen chúc ở liên kết đôi, và đoán monomer nào có trần thấp hơn;
- nói chất dẻo nào trở về được thành monomer của nó, và ngoài một cái trần thấp thì còn phải có gì.

## Bạn đã sẵn sàng chưa?

1. Một biến đổi có $\Delta H = \qty{-70}{kJ/mol}$ và $\Delta S = \qty{-104}{}\ \text{J/(mol K)}$. $\Delta G$ ở 25 °C là bao nhiêu, và biến đổi có tự xảy ra không?
2. $\Delta G^\circ$ của một phản ứng bằng không. Hằng số cân bằng của nó là bao nhiêu?
3. Một phản ứng toả nhiệt. Khi ấm lên thì hằng số cân bằng của nó tăng hay giảm?
4. Trong sự lớn lên của một mạch, hằng số tốc độ $k_\mathrm{p}$ thuộc về cái gì?

Các câu trả lời như sau. Ở câu 1, $\Delta G = \Delta H - T\Delta S = -70 + 298 \times 0{,}104 = \qty{-39}{kJ/mol}$, và biến đổi tự xảy ra (@def:gib-gibbs-energy, Chương 6). Ở câu 2, nó bằng 1 (@der:ext-k-from-g, Chương 12). Ở câu 3, nó giảm (@der:far-van-t-hoff, Chương 5). Ở câu 4, nó thuộc về bước mà một đầu đang sống nhận thêm một monomer. Đó là phần dài nhất của Chương 7. Nếu câu 1 là khó thì hãy đọc @der:why-turning-temperature, Chương 4, trước đã. Nhiệt độ đổi chiều là ý của cả chương này.

## Dự đoán

Một nhà hoá học có một bình đựng monomer nguyên chất và các mạch đang lớn lên trong đó. Chị làm bình ấm lên cho đến khi sự lớn lên dừng lại. Rồi chị làm lại đúng thí nghiệm ấy, nhưng lần này chị thêm một dung môi không tham gia vào việc gì cả, mười lít cho một lít monomer. Sự lớn lên dừng ở cùng nhiệt độ, ở nhiệt độ thấp hơn, hay ở nhiệt độ cao hơn? Hãy viết ra điều bạn đoán và một lí do. Bạn sẽ thấy câu trả lời của chúng tôi ở @sec:the-ceiling.

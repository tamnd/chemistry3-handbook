---
title: Năng lượng trong một dòng
source: content/T1-chemical-engineering-principles/08-energy-in-a-flow/index.md
source_hash: 61ab44bc
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:enf-opening-two-pumps {fig=t1-08-opening-two-pumps width=1}
Hai cái bơm sau một phút làm việc, như một máy ảnh chụp nhiệt sẽ nhìn thấy. Đây là hình vẽ. Chưa có ai chụp hai bức ảnh ấy.
:::

Bạn bơm lốp xe đạp. Sau một phút, đầu dưới của cái bơm ấm lên, ấm đến mức đặt tay vào là thấy ngay. Trong một khu vườn, có người đang bơm nước vào can bằng một chiếc bơm tay cũ. Người ấy cũng nóng bừng, nhưng cái bơm thì vẫn mát như nước (@fig:enf-opening-two-pumps).

Cả hai đều đẩy một cái cần. Cả hai đều thực hiện công. Ở xe đạp, công ấy hiện lại thành hơi ấm, hay ít ra trông có vẻ như vậy. Còn ở bơm nước thì nó đâu? Nước nuốt mất rồi chăng?

Bạn có thể nói "không khí có phải là nước đâu" rồi đi về. Nhưng người phải chọn động cơ cho một cái bơm cần một con số, và người trả tiền điện cũng thế. Với cùng một mức tăng áp suất, một trong hai cái bơm cần nhiều công hơn cái kia hơn ba trăm lần cho mỗi kilôgam. Theo bạn, đó là cái nào? Và nhìn hình vẽ, bạn có đoán được không?

::: figure fig:enf-three-views-steam {fig=t1-08-three-views-steam width=1}
Nước đang sôi, nhìn theo ba cách: bạn thấy gì, các phân tử làm gì, và trong sổ ghi gì.
:::

Bạn đã có sẵn một công cụ cho loại câu hỏi này. Ở Chương 3 bạn vẽ một đường bao, và những gì đi vào thì hoặc đi ra, hoặc ở lại bên trong. Đó là cuốn sổ ghi kilôgam. Trong chương này bạn mở thêm cuốn sổ thứ hai bên cạnh cuốn thứ nhất. Đường bao vẫn ở chỗ cũ, các mũi tên cũng vậy. Nhưng bây giờ, với mỗi mũi tên, bạn hỏi nó mang theo bao nhiêu *kilôjun*. Nước đang sôi là ví dụ hay nhất (@fig:enf-three-views-steam): nhiệt độ của nước không đổi chút nào, còn cuốn sổ thì thay đổi nhiều hơn bao giờ hết.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết phép cân bằng năng lượng cho một cái hộp có các dòng vào ra, và gạch bỏ những số hạng bằng không;
- tìm enthalpy của nước và hơi nước trong bảng, và tự chọn mốc không;
- trộn hai dòng và nói trước nhiệt độ của hỗn hợp, khi chưa có ai đo;
- nói một cái van làm gì, một cái bơm làm gì, và vì sao chất khí nóng lên khi bị nén;
- tính lượng hơi nước mà một nồi cô đặc cần, và nói vì sao nồi thứ hai dùng lại được chính lượng nhiệt ấy.

## Bạn đã sẵn sàng chưa?

1. 2 kg nước nóng lên thêm 10 K. Nước nhận bao nhiêu kilôjun?
2. Một cái hộp có hai dòng đi vào, mỗi giây 3 kg và 5 kg, và một dòng đi ra. Bên trong không có gì thay đổi. Mỗi giây có bao nhiêu đi ra?
3. Trên núi cao, nước cũng sôi. Khi ấy nó nguội hơn hay nóng hơn nước sôi ở bờ biển?

Đây là câu trả lời. Ở câu 1 là $2 \times 4{,}18 \times 10 = 83{,}6$ kJ. Ở câu 2 là 8 kg mỗi giây, và Chương 3 của tập này cho biết lí do. Ở câu 3 là nguội hơn, vì trên ấy áp suất không khí thấp hơn. Chương 6 có bảng số cho việc này.

> **Nhiệt dung.** Một kilôgam nước cần 4,18 kJ để nóng lên một kelvin. Một kilôgam không khí cần 1,00 kJ khi áp suất không đổi, còn nước mía đặc của nhà máy đường thì cần ít hơn nước. Kí hiệu là $c_p$. Chênh nhau một kelvin cũng bằng chênh nhau một độ Celsius.

> **Enthalpy.** Khi áp suất không đổi, nhiệt mà một vật nhận vào chính là độ biến thiên *enthalpy* của nó (@def:hea-enthalpy). Bạn chỉ đo được độ biến thiên. Mốc không đặt ở đâu là do bạn tự chọn.

## Dự đoán

Trong ấm điện có một lít nước ở 15 °C. Bạn muốn biết hai khoảng thời gian: ấm cần bao lâu để nước sôi, rồi sau đó cần bao lâu nữa để *toàn bộ* nước thành hơi. Khoảng nào dài hơn, và dài gấp mấy lần? Hãy ghi ra một con số. Lời giải ở @ex:enf-kettle, và không ai phải đun cạn một cái ấm để biết điều đó.

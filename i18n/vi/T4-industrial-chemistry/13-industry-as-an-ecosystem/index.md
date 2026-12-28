---
title: Công nghiệp như một hệ sinh thái
source: content/T4-industrial-chemistry/13-industry-as-an-ecosystem/index.md
source_hash: a3acb195
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:twn-opening-pipes {fig=t4-13-opening-pipes-over-a-street width=1}
Những đường ống bắc qua con phố giữa hai nhà máy. Không tấm biển nào nói cho người đi bên dưới biết thứ gì đang đi qua, ai trả tiền cho nó, và chuyện gì sẽ xảy ra nếu nó dừng lại.
:::

Mùa hè năm 2018, các quán bia ở Anh thiếu bia có ga. Lúa mạch không sao, các nhà máy bia cũng không sao. Thứ thiếu là carbon dioxide (cacbon đioxit), chất khí mà thế giới đang có quá nhiều. Khí dùng cho đồ uống phần lớn đến từ những nhà máy làm ammonia (amoniac) cho đồng ruộng, và tháng Sáu năm ấy nhiều nhà máy trong số đó ngừng chạy [@fdfcarbondioxide2019]. Người nấu bia không quen người làm ammonia, còn người làm ammonia thì không nghĩ gì đến bia.

Bên một vịnh hẹp ở Đan Mạch, người ta đã cố ý tạo ra những mối nối cùng loại. Ở đó một nhà máy điện gửi hơi nước đã dùng sang các nhà hàng xóm, và một nhà hàng xóm làm tấm ốp tường từ thạch cao mà nhà máy điện rửa ra khỏi khói của mình [@wikipediakalundborg2026].

Cho đến nay, mỗi chương có một sản phẩm, một nhà máy và một đường ranh giới bao quanh nó. Nhưng các nhà máy đứng cạnh nhau, và giữa chúng có những đường ống (@fig:twn-opening-pipes). *Ai dùng chất thải của ai, và hơi nước của ai?*

::: figure fig:twn-three-views-steam {fig=t4-13-three-views-steam width=1}
Một trong những đường ống ấy theo ba cách nhìn: điều bạn thấy từ dưới phố, việc các phân tử làm ở đầu bên kia, và một tấn của nó đáng giá bao nhiêu. Các hạt chỉ vẽ phỏng.
:::

Hãy nhìn đường ống ở @fig:twn-three-views-steam. Thứ đi trong đó là nước. Người hàng xóm không mua nước. Ông mua lượng nhiệt mà nước cho ra khi nó trở lại thành chất lỏng.

> **Một trang để đọc, không phải để làm thử.** Chương này nói về những phép tính và những tấm bản đồ, và một bài thực hành dùng nước ấm từ vòi. Vài dòng trên các bản đồ thì nguy hiểm. *Ammonia* làm bỏng mắt và phổi [@njammonia2016], còn *chlorine* (clo) làm bỏng phổi và có thể giết người [@njchlorine2015]. *Sulfur dioxide* (lưu huỳnh đioxit) làm người ta khó thở [@epaso22026]. *Carbon dioxide* không có màu và không có mùi. Nó nặng hơn không khí, đọng lại trong hầm, bể chứa và hố, và đã có người chết vì nó ở những chỗ ấy [@hsecarbondioxide2026]. Vì vậy ai thấy khó chịu trong một căn hầm có rượu vang đang lên men hoặc có bình khí thì ra ngoài ngay, ở lại bên ngoài và gọi người giúp. Không phép tính nào của chương này là một bản thiết kế, và mọi cụm nhà máy không có tên đều là tự nghĩ ra.

## Mục tiêu

Học xong chương này, bạn có thể:

- vẽ xem trong một cụm nhà máy, ai cho ai thứ gì;
- nói vì sao nhiệt nóng đáng giá hơn nhiệt ấm, và dòng nào làm ấm được dòng nào;
- tách carbon dioxide của một sản phẩm thành phần của phương trình và phần của ngọn lửa;
- tính xem một tấn cần bao nhiêu điện khi người ta lấy đi ngọn lửa hoặc chất khí của nó;
- nói xem ở giá carbon dioxide nào thì con đường này trở nên rẻ hơn con đường kia;
- kể ra còn ai phải dừng khi một nhà máy dừng.

## Bạn đã sẵn sàng chưa?

1. Một tấn hơi nước ở 100 °C trở thành nước ở 100 °C. Nó cho nhiều nhiệt hay ít, so với một tấn nước nguội từ 100 °C xuống 90 °C?
2. Một nhà máy làm ra 2 t sản phẩm đồng hành cùng với mỗi tấn sản phẩm của nó. Không ai mua sản phẩm đồng hành nữa. Giá thành của sản phẩm sẽ ra sao?
3. Dòng điện đi qua nước muối. Điều gì quyết định bao nhiêu tấn chlorine đi ra, điện áp hay điện tích?

Đây là các câu trả lời. Ở câu 1, hơi nước cho 2257 MJ, còn nước cho khoảng 42 MJ. Ở câu 2, giá thành tăng, vì sản phẩm đồng hành đã trả một phần của nó, và bây giờ phải tốn tiền chở đi. Ở câu 3 là điện tích. Nếu hai trong ba câu đến ngay với bạn thì hãy đi tiếp. Nếu không, hãy đọc các khung.

> **Nhiệt khi chuyển thể.** Một kilôgam nước cần 2257 kJ để thành hơi nước ở 100 °C, và nó trả lại đúng 2257 kJ ấy khi ngưng tụ (@sec:enf-why-steam). Làm ấm cũng kilôgam ấy thêm một độ thì chỉ tốn 4,19 kJ.

> **Nhiệt chỉ đi một chiều.** Nhiệt tự nó đi từ nóng sang lạnh, không bao giờ đi ngược lại. Khi hai dòng đi qua nhau, ở giữa có một vách ngăn, thì dòng lạnh không thể nóng hơn dòng nóng lúc mới vào (@sec:enf-exchanger).

> **Điện tích quyết định.** Trong một bình điện phân, khối lượng sinh ra tỉ lệ với điện tích đã đi qua, còn điện áp quyết định mỗi phần điện tích ấy tốn bao nhiêu năng lượng. Vậy bình điện phân là một cái máy biến kilôoát giờ thành tấn.

> **Khung của một tấn.** Từ Chương 3, phần lớn các chương đã đếm xem một tấn sản phẩm của mình cần những gì và cái gì đi ra cùng nó: nguyên liệu thô, nhiệt và carbon dioxide. @sec:t4-boxes đặt chúng cạnh nhau. Hãy để nó trong tầm tay. Mục thứ ba và bài thực hành cuối cùng sẽ dùng đến.

## Chương này đứng ở đâu

Tập T1 vẽ một đường ranh giới quanh một nhà máy và đếm những gì đi qua đường ấy. Các chương trước chương này làm như thế cho hết sản phẩm này đến sản phẩm khác. Bây giờ đường ấy rộng ra, cho đến khi cả một thành phố nằm gọn bên trong. Đường ống và thiết bị trao đổi nhiệt được làm ra thế nào thì thuộc về Tập T2, cách tìm ra chỗ dùng nhiệt tốt nhất trong một nhà máy thuộc về Tập T8, cách bắt giữ carbon dioxide thuộc về Tập T21, còn nó làm gì trong không khí thì thuộc về Tập E5. Chương sau hỏi xem đứng gần nhau như thế nghĩa là gì khi có thứ gì đó rò ra.

## Dự đoán

Ba nhà máy, mỗi nhà máy làm một tấn sản phẩm: ammonia từ khí thiên nhiên, vôi sống từ đá vôi, và ethene (etilen) từ ethane (etan). Nhà máy nào cũng có một ngọn lửa, và carbon dioxide rời khỏi cả ba.

Hãy tưởng tượng mỗi ngọn lửa được thay bằng một bộ phận nung chạy bằng điện sạch. Ở những nhà máy nào thì *hơn một nửa* lượng carbon dioxide vẫn đi ra?

- không ở nhà máy nào, vì chẳng còn lửa
- ở một trong ba
- ở hai trong ba
- ở cả ba

Hãy viết ra một câu trả lời và một lí do. @sec:twn-two-kinds có lời giải.

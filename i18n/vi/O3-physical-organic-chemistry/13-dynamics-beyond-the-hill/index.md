---
title: Động lực học phía bên kia ngọn đồi
source: content/O3-physical-organic-chemistry/13-dynamics-beyond-the-hill/index.md
source_hash: 76f927a2
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:dyn-opening-two-camera-pictures {fig=o3-13-opening-two-camera-pictures width=1}
Hai tấm bản đồ vận tốc của ion iodide, chúng tôi vẽ phác theo ảnh của một máy ảnh. Dấu chữ thập là chỗ vận tốc bằng 0, nhìn từ khối tâm chung. Vòng tròn nét đứt là tốc độ lớn nhất mà năng lượng cho phép. Các tác giả đã tính ra nó và vẽ nó lên ảnh của họ, còn chúng tôi đọc bán kính của nó ở đó [@mikosch2010].
:::

Hãy lấy một cái buồng trống không. Bắn một ion chloride vào một phân tử iodomethane, và để một máy ảnh nhìn xem ion iodide bay đi đâu.

(Iodomethane là một chất độc: hơi của nó hại thần kinh và phổi, và dính vào da thì nó có thể gây bỏng [@epa2000methyliodide]. Ở đây nó nằm trong máy của một phòng thí nghiệm, còn chúng ta làm việc với các tấm ảnh.)

Bạn đã biết các mũi tên trong sách nói gì. Chloride đến từ phía sau, nguyên tử carbon lộn ngược như một cái ô gặp gió, và iodide đi ra ở phía trước. Vậy iodide phải bay thẳng tiếp, theo đúng hướng mà chloride đã đến. Trong ảnh bên phải của @fig:dyn-opening-two-camera-pictures, phần lớn iodide làm đúng như thế. Trong ảnh bên trái thì nó bay khắp nơi, lên và xuống, tới và lui. Vẫn phản ứng ấy với vẫn những mũi tên ấy. Chỉ có chloride là chậm hơn.

Và hãy nhìn lại ảnh bên phải. Ở giữa ảnh có vài ion chậm. Chúng đến từ khoảng một phần mười số lần gặp. Một máy tính theo dõi các nguyên tử đã tìm ra chuyện gì xảy ra. Phân tử quay tròn một vòng, đủ cả 360 độ, rồi sự trao đổi mới diễn ra [@mikosch2010].

Không mũi tên nào trong cuốn sách nào cho thấy điều đó. Các mũi tên còn không cho thấy gì nữa?

::: figure fig:dyn-three-views-collision {fig=o3-13-three-views-collision width=1}
Một phản ứng dưới ba góc nhìn. Trong phòng thí nghiệm, hai chùm hạt mảnh cắt nhau trong một buồng trống. Trong thế giới phân tử, một ion gặp một phân tử. Trên giấy, iodide là một điểm trên bản đồ vận tốc.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- đọc một bản đồ năng lượng có các đường cùng độ cao, và nói giản đồ của bạn là nhát cắt nào của nó;
- nói quỹ đạo là gì, và vì sao hai viên bi có cùng năng lượng lại có thể đến hai thung lũng khác nhau;
- tính tốc độ của một lần gặp và tốc độ lớn nhất của một sản phẩm, và đọc một cái vòng trên ảnh chụp;
- nói vì sao không có ngọn đồi thứ hai nào quyết định khi con đường rẽ nhánh ở phía sau đèo;
- nói khi nào bức tranh đơn giản với một ngọn đồi là đủ tốt, và nêu ba dấu hiệu cho thấy nó chưa đủ.

## Bạn đã sẵn sàng chưa?

1. Các đường trên bản đồ một ngọn núi có gì chung? Khi chúng nằm sát nhau thì có nghĩa là gì?
2. Trong một phản ứng SN2, chất kia đến từ phía nào?
3. Bạn cần biết gì về một phản ứng để tính tốc độ của nó bằng một ngọn đồi?
4. Một quả cầu 2 kg lăn với 3 m/s. Năng lượng chuyển động của nó lớn bao nhiêu?

Đáp án là: Câu 1: mọi điểm trên một đường có cùng độ cao, và chỗ nào các đường sát nhau thì mặt đất dốc. Một bản đồ lấy năng lượng thay cho độ cao nằm trong @sec:pas-two-distances. Câu 2: từ phía sau, đối diện với nhóm rời đi (@sec:sub-from-behind). Câu 3: độ cao của đèo, và có bao nhiêu cách đứng trên đèo (@law:pas-eyring). Câu 4: $\tfrac12 \times 2 \times 3^2 = 9$ J.

> **Các từ của chương này.** *Bề mặt* là vùng đất, mỗi cách sắp xếp các nguyên tử có một độ cao. *Đèo* là chỗ vượt qua thấp nhất của nó, nơi ở của trạng thái chuyển tiếp. *Quỹ đạo* là con đường mà một lần gặp có thật đi trên đó. Trong các hình vẽ, một viên bi thay cho cả nhóm nguyên tử.

> **Hai loại số.** Các con số của chloride với iodomethane đến từ phép đo. Hai tấm bản đồ có các viên bi là của chúng tôi. Đó là những *mô hình* với các con số bịa ra, và lần nào bên cạnh chúng cũng có chữ "mô hình". Một chương trình đã cho các viên bi lăn theo các định luật Newton.

## Dự đoán

Có một ngọn đèo. Sau đèo mặt đất thấp dần, và được một quãng thì một sống đồi nhô lên ở giữa thung lũng, nên bây giờ có hai thung lũng, một bên trái và một bên phải. Cả hai sâu như nhau, và vùng đất bên trái là ảnh gương của vùng đất bên phải. Cái gì quyết định có bao nhiêu viên bi vào mỗi thung lũng?

- Không cái gì quyết định: lúc nào cũng nửa này nửa kia.
- Độ cao của đèo.
- Cách các viên bi vượt qua đèo.
- Độ sâu của hai thung lũng.

Hãy chọn một, và viết ra bạn sẽ đo gì để chắc chắn. Câu trả lời đến trong @sec:dyn-slant.

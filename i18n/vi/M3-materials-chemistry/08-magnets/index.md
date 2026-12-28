---
title: Nam châm
source: content/M3-materials-chemistry/08-magnets/index.md
source_hash: 2b109a7d
translator: agent:vi-2026-12
reviewed_by: ""
---
::: figure fig:dom-opening-four-rivals {fig=m3-08-opening-four-rivals width=1}
Bốn đối thủ cho một công việc, mỗi loại một khối lập phương. Con số trên mỗi khối cho biết các nguyên tử của nó cùng nhau mạnh được đến đâu, tính bằng tesla. Công việc là làm nam châm cho một chiếc loa nhỏ. Ai sẽ được nhận?
:::

Một chiếc loa nhỏ cần một nam châm, và bốn ứng viên đang đứng thành hàng. Thứ nhất là sắt. Thứ hai là ferrite, loại gốm sẫm màu trong các nam châm gắn trên nhiều tủ lạnh. Thứ ba là hợp kim của samarium và cobalt, SmCo₅. Thứ tư là hợp chất của neodymium, sắt và boron, Nd₂Fe₁₄B.

Chắc bạn sẽ đánh cuộc vào sắt. Trong bốn loại, nó có các nguyên tử mạnh nhất tính cho một xentimét khối, bỏ xa các loại khác. Ferrite chưa được một phần tư của sắt. Vậy mà không chiếc loa nào dùng nam châm bằng sắt thường, còn nam châm ferrite thì mỗi năm người ta làm ra khoảng một triệu tấn [@coey2020]. Sắt không thua sít sao. Nếu phải làm một nam châm giữ được lâu, nó kém kẻ thắng cuộc khoảng một nghìn lần.

Một chiếc đinh cho bạn thấy điểm yếu ấy. Chiếc đinh đang treo dưới nam châm thì nhấc được chiếc đinh thứ hai. Tách nó khỏi nam châm, chẳng bao lâu nó không nhấc được gì nữa. Sắt không yếu. Sắt hay quên.

::: figure fig:dom-three-views-magnet {fig=m3-08-three-views-magnet width=1}
Kẻ thắng cuộc với ba cách nhìn. Bạn thấy một khối xám có lớp áo sáng bóng. Kính hiển vi thấy các hạt, và trục dễ của mọi hạt cùng chỉ một hướng. Công thức là Nd₂Fe₁₄B, và ô mạng là một chiếc hộp cao.
:::

Vậy một nam châm tốt cần hai đức tính. Các nguyên tử của nó phải đồng lòng theo một hướng, và phải nhớ hướng ấy khi mọi thứ xung quanh kéo về phía ngược lại. Đức tính thứ nhất đến từ electron, đức tính thứ hai đến từ tinh thể và các hạt của nó. Chương này ghép hai điều lại và kết thúc bằng một con số quyết định ai được nhận việc.

> **Nhà có trẻ nhỏ thì không để những nam châm nhỏ mà mạnh.** Khi hai viên bị nuốt vào bụng, chúng có thể hút nhau qua thành ruột, kẹp ruột lại và gây chết người. Nếu nghi trẻ đã nuốt nam châm, hãy đưa trẻ đến bệnh viện ngay, cả khi trẻ không đau [@poisoncontrolmagnets2026]. Người mang máy tạo nhịp tim phải giữ nam châm mạnh cách máy ít nhất 15 cm [@medtronicmagnets2026]. Trong chương này, không nam châm nào bị làm vỡ, bị nung nóng hay bị lấy ra khỏi một thiết bị, và không bài thực hành nào cần đến nam châm.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao các nguyên tử hàng xóm trong sắt chỉ cùng một hướng, và vì sao điều đó chấm dứt khi sắt nóng;
- đặt một năng lượng bên cạnh một năng lượng khác để giải thích vì sao một mẩu sắt mới không hút gì;
- đọc một vòng kín, tìm ba con số của nó và lượng nhiệt của nó;
- tính năng lượng lớn nhất mà một nam châm đưa ra được, và cỡ nam châm cần cho một công việc;
- chọn giữa nam châm biết nhớ và nam châm biết quên.

## Bạn đã sẵn sàng chưa?

1. Ion Fe³⁺ có năm electron trong lớp con d. Khi cả năm có cùng spin, nó có bao nhiêu electron độc thân?
2. Trong magnetite, có những moment chỉ lên và những moment chỉ xuống. Vì sao tinh thể vẫn có moment?
3. Có dòng điện chạy qua một cuộn dây. Kim la bàn đặt bên cạnh làm gì?
4. Ở nhiệt độ phòng, năng lượng $k_\mathrm{B}T$ là bao nhiêu jun?

Hãy so sánh các câu trả lời. Ở câu 1 là năm. Ở câu 2, hai nhóm không bằng nhau, nên còn lại một phần. Ở câu 3, kim quay, vì dòng điện tạo ra từ trường. Ở câu 4 là $1{,}38\times10^{-23} \times 294 = \qty{4.1e-21}{J}$. Nếu có câu nào làm bạn ngạc nhiên, hãy đọc khung nói về nó.

> **Spin và moment.** Mỗi electron là một nam châm nhỏ. Trong một cặp, hai nam châm ấy triệt tiêu nhau. Nguyên tử có electron độc thân thì có moment và bị kéo vào từ trường (@fig:mag-count-the-singles). Đơn vị là magneton Bohr, $\mu_\mathrm{B} = \qty{9.274e-24}{J/T}$.

> **Lên và xuống, còn dư một phần.** Trong một chất feri từ, các moment hàng xóm chỉ ngược chiều nhau và không mạnh bằng nhau, nên còn dư một phần (@def:pvk-ferrimagnet).

> **Từ trường của cuộn dây.** Từ trường mà cuộn dây tạo ra là $H$, tính bằng ampe trên mét: cường độ dòng điện nhân với số vòng dây, chia cho chiều dài cuộn dây. Trong khoảng không, nó cho mật độ từ thông $B = \mu_0H$, tính bằng tesla, với $\mu_0 = \qty{1.2566e-6}{T.m/A}$.

> **Năng lượng của hơi ấm.** Ở nhiệt độ $T$, mọi vật nhỏ bị xô đẩy với năng lượng vào cỡ $k_\mathrm{B}T$. Trật tự nào phá đi còn tốn ít hơn thế thì không bền.

## Chương này đứng ở đâu

Tập M2 đã gặp bốn kiểu trật tự giữa những nam châm nhỏ trong một tinh thể thuộc họ spinel (@fig:pvk-magnets-of-four-kinds). Chương 7 của tập này có những tinh thể giữ được một hướng điện, và nó cũng dùng từ đômen. Ở đây các nam châm đi làm. Hàng xóm là những tập khác: P1 và I2 đếm các spin của một nguyên tử, còn M5 hỏi chuyện gì xảy ra trong những hạt chỉ có vài nanômét. Neodymium trong một chiếc điện thoại cuối cùng sẽ đi đâu là câu hỏi của Chương 14.

## Dự đoán

Hai nam châm làm cùng một việc trong một chiếc loa. Một là ferrite, một là Nd₂Fe₁₄B. Chiếc thứ hai nhỏ hơn được bao nhiêu: hai lần, mười lần, hay một nghìn lần?

Hãy viết ra câu trả lời và một lí do. Rồi đoán thêm một lần. Trong một khối Nd₂Fe₁₄B, neodymium chiếm hơn một nửa khối lượng, hay ít hơn? Bạn tìm thấy câu trả lời ở @ex:dom-size và ở @ex:dom-mass-of-neodymium.

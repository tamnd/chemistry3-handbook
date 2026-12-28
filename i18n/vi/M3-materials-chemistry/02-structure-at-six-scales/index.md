---
title: Cấu trúc ở sáu thang kích thước
source: content/M3-materials-chemistry/02-structure-at-six-scales/index.md
source_hash: 2a046d00
translator: agent:vi-2026-12
reviewed_by: ""
---
::: figure fig:spo-opening-spoon {fig=m3-02-opening-spoon width=1}
Một cái thìa và mười ô cửa. Mỗi ô cửa hẹp hơn ô đứng trước mười lần. Có gì sau những ô còn đóng?
:::

Trên bàn có một cái thìa thép, dài khoảng 10 cm. Bạn biết nó làm bằng gì: bằng nguyên tử, mỗi nguyên tử rộng vài phần mười nanômét. Từ cái thìa xuống đến 0,1 nm là chín bước, mỗi bước mười lần. Vậy bạn biết bức tranh đầu tiên, và bạn biết bức tranh cuối cùng. Ở những bước nằm giữa, bạn sẽ thấy gì?

Phần lớn mọi người nói: lúc đầu là cái thìa, rồi đến một bức tường xám nhẵn, và bức tường ấy cứ kéo dài mãi cho đến khi nguyên tử hiện ra. Đoán như thế là có lí, nhưng sai. Vào khoảng một phần trăm milimét, bức tường xám vỡ thành những mảnh có mép sắc. Mỗi mảnh là một tinh thể. Cái thìa là một đám đông gồm hàng chục triệu tinh thể ép sát vào nhau, không có khe hở, và không có hai hàng xóm nào quay về cùng một hướng.

::: figure fig:spo-three-views-steel {fig=m3-02-three-views-steel width=1}
Thép, nhìn theo ba cách. Bạn thấy một cái thìa. Kính hiển vi thấy những hạt có biên giới. Mô hình có một hình lập phương sắt với thêm một nguyên tử ở chính giữa.
:::

Thế giới ở giữa này có những thứ của riêng mình: hạt, biên giới, lỗ rỗng và những vị khách nhỏ thuộc loại khác. Chúng quá lớn để viết vào một công thức, và quá nhỏ để mắt nhìn thấy. Thế mà người làm thìa, làm gạch lát hay làm tuabin lại chủ yếu làm việc ở đó. Hai cái thìa có thể có cùng nguyên tử trong cùng một ô mạng, vậy mà một cái cong dưới ngón tay cái, còn cái kia thì không. Chỗ khác nhau nằm ở khoảng giữa.

## Mục tiêu

Sau chương này bạn có thể:

- nói xem có gì ở mỗi bước giữa một vật và các nguyên tử của nó;
- tính xem một vật có bao nhiêu hạt, và biên giới của chúng rộng bao nhiêu;
- phân biệt hạt, pha và lỗ rỗng trong cùng một hình vẽ;
- tìm phần thể tích của lỗ rỗng từ một khối lượng và một kích thước;
- đếm ra tỉ lệ của một phần trên bức ảnh, và nói bạn chắc đến mức nào.

## Bạn đã sẵn sàng chưa?

1. Từ 1 cm xuống 1 µm có bao nhiêu bước mười lần?
2. Ô mạng của sắt là hình lập phương có cạnh 0,287 nm, và có hai nguyên tử thuộc về nó. Sắt nặng hơn hay nhẹ hơn nước, và khoảng bao nhiêu lần? Một nguyên tử sắt nặng $\qty{9.27e-23}{g}$.
3. Điều gì làm cho một chất rắn là tinh thể: những mặt phẳng sáng bóng, hay một thứ khác?
4. Bạn tung đồng xu 100 lần. Thường thì số mặt ngửa cách 50 bao xa?

Hãy so sánh. Câu 1: bốn bước, từ $10^{-2}$ m đến $10^{-6}$ m. Câu 2: ô mạng nặng $\qty{1.85e-22}{g}$ và có thể tích $\qty{2.36e-23}{cm^3}$, nên khối lượng riêng là 7,8 g/cm³, gần gấp tám lần nước. Câu 3: đó là trật tự bên trong, một hình mẫu lặp lại. Câu 4: khoảng 5. Nếu có câu nào làm bạn ngạc nhiên, hãy đọc khung thuộc về câu ấy.

> **Những bước mười lần.** Một milimét là $10^{-3}$ m, một micrômét là $10^{-6}$ m và một nanômét là $10^{-9}$ m. Từ mỗi đơn vị này đến đơn vị sau có ba bước mười lần.

> **Ô mạng và khối lượng riêng.** Tinh thể lặp lại một cái hộp nhỏ, gọi là ô mạng cơ sở (@def:cub-unit-cell). Khối lượng của hộp chia cho thể tích của hộp là khối lượng riêng của chất rắn (@law:dbs-density).

> **Tinh thể không có mặt phẳng.** Cái làm nên tinh thể là hình mẫu bên trong. Các mặt phẳng chỉ hiện ra khi nó được lớn lên tự do (@sec:cub-cut-turn-clear).

> **Độ xê dịch của một số đếm.** Nếu mỗi lần trong $n$ lần thử có xác suất $P$, thì số đếm xê dịch khoảng $\sqrt{nP(1-P)}$ quanh $nP$ (@eq:cha-spread).

## Chương này đứng ở đâu

Tập M2 nói về những tinh thể hoàn hảo và về từng lỗi đơn lẻ trong chúng. Chương 1 của tập này tháo rời một chiếc điện thoại và thấy rằng chi tiết nào cũng có việc. Ở đây bạn học những từ để gọi các thứ nằm giữa ô mạng và chi tiết. Các chương sau dùng chúng ở mọi trang. Chương 3 giới thiệu các dụng cụ để nhìn vào từng bước. Chương 4 hỏi một vết nứt làm gì giữa các hạt, Chương 11 hỏi làm sao đóng kín các lỗ rỗng, và Chương 13 hỏi biên giới làm gì trong một cánh tuabin nóng.

## Dự đoán

Trong một cái thìa thép có bao nhiêu tinh thể: một, một nghìn, hay hàng chục triệu?

Hãy viết ra câu trả lời và một lí do. Rồi đoán thêm điều thứ hai. Nếu trải phẳng mọi biên giới giữa các tinh thể ấy cạnh nhau, chúng sẽ phủ kín một con tem, một cái khay, hay một sân bóng? Cả hai con số có ở @ex:spo-grains.

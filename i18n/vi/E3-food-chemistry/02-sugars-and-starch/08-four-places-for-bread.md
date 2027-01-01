---
title: Bốn chỗ để
source: content/E3-food-chemistry/02-sugars-and-starch/08-four-places-for-bread.md
source_hash: b0d34988
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số do tác giả của nghiên cứu đo. Một tác nhân AI đã lấy chúng từ bài báo mở, và một chương trình so chúng với trang này. Chưa có bạn đọc nào làm bài này cho chúng tôi.

## Câu hỏi {#sec:sta-data-lab}

Năm 2021, một nhóm ở Đức hỏi các gia đình nên làm gì với bánh mì của mình. Họ lấy hai loại bánh, để chúng theo bốn cách trong mười ngày, rồi đo nước và độ cứng [@alpers2021]. *Trong hai thứ, nước mà bánh mất và nhiệt độ, thứ nào quyết định bánh cứng nhanh hay chậm?*

::: lab lab:sta-staling-numbers (Khô hay lạnh?) {kind=data data=staling}

Bạn cần bút chì và giấy kẻ ô. Bài này mất khoảng 40 phút.

| Để ở đâu | °C | Nước mất, bột mì | Cứng thêm, bột mì | Nước mất, men chua | Cứng thêm, men chua |
| ------------- | ---: | -----: | -------: | -------: | -------: |
| phòng, túi giấy | 21,3 | 10,3 | 0,51 ± 0,07 | 13,5 | 1,30 ± 0,14 |
| phòng, hộp bánh mì | 22,0 | 7,0 | 0,27 ± 0,07 | 8,9 | 1,27 ± 0,12 |
| phòng, túi nhựa | 21,9 | 3,5 | 0,29 ± 0,03 | 5,7 | 0,92 ± 0,05 |
| tủ lạnh, túi nhựa | 8,2 | 3,1 | 0,41 ± 0,08 | 5,5 | 1,38 ± 0,16 |

Table: Nước mất trong mười ngày, tính bằng gam cho mỗi 100 g bánh, và tốc độ cứng thêm, tính bằng niutơn mỗi ngày. Mỗi con số là trung bình của ba lần đo. Dấu ± chỉ một độ lệch chuẩn. Mỗi ngày các túi được mở một lần để lấy một lát.

1. **Đoán.** Che các cột tốc độ lại. Ở chỗ nào bánh mì bột mì cứng nhanh nhất?
2. **Chỉ có nước.** So ba dòng có chữ *phòng*. Ở đây nhiệt độ như nhau, và chỉ có nước là khác. Mất nhiều nước hơn có đi cùng tốc độ lớn hơn không?
3. **Chỉ có nhiệt độ.** So hai dòng cuối. Đại lượng nào gần như bằng nhau ở cả hai? Tính tỉ số giữa hai tốc độ cho mỗi loại bánh.
4. **Có thật là khác nhau không?** Độ không chắc chắn của một hiệu số là $\sqrt{s_1^2 + s_2^2}$. Với mỗi loại bánh, hai tốc độ chênh nhau bao nhiêu lần độ không chắc chắn ấy?
5. **Quyết định.** Viết một câu mà một người bạn dùng được ở nhà, và một câu về điều số liệu không nói.

:::

::: figure fig:sta-data-places {fig=e3-02-data-four-places width=1}
Tám tốc độ dưới dạng cột, với một độ lệch chuẩn về phía trên và phía dưới. Hai thang đo khác nhau. Số liệu: Alpers và cộng sự 2021 [@alpers2021], CC BY 4.0. Chúng tôi vẽ hình từ bảng trong bài báo.
:::

## Chúng tôi tìm thấy gì

*Chỉ có nước.* Với bánh mì bột mì, túi giấy là chỗ tệ nhất và khô nhất. Giữa hộp và túi nhựa không có chênh lệch nào đáng kể, 0,27 và 0,29, dù trong hộp bánh mất nước nhiều gấp đôi. Với bánh men chua, túi nhựa là tốt nhất trong ba dòng. Vậy khô đi có làm bánh cứng thêm, nhưng đó không phải nguyên nhân duy nhất.

*Chỉ có nhiệt độ.* Trong hai túi nhựa, lượng nước mất gần như nhau, 3,5 và 3,1, hoặc 5,7 và 5,5. Tốc độ thì không. Các tỉ số là $0{,}41/0{,}29 = 1{,}41$ và $1{,}38/0{,}92 = 1{,}50$. Bánh trong tủ lạnh cứng nhanh hơn 40 đến 50 phần trăm, với cùng lượng nước ở bên trong.

*Độ không chắc chắn.* Với bánh mì bột mì, nó là $\sqrt{0{,}03^2 + 0{,}08^2} = 0{,}085$, và hiệu số 0,12 bằng 1,4 lần số ấy. Nếu chỉ có dấu hiệu này thì yếu. Với bánh men chua, nó là $\sqrt{0{,}05^2 + 0{,}16^2} = 0{,}17$, và hiệu số 0,46 bằng 2,7 lần số ấy. Hai loại bánh cùng chỉ về một phía thì hơn một loại. Nhưng ba ổ bánh cho mỗi con số thì ít.

**Số liệu nói điều gì.** Trong túi kín, bánh mì cứng ở 8 °C nhanh hơn ở 22 °C. Nước không thể là lí do. Đây là sườn bên phải của quả đồi trong @fig:sta-seed.

**Những điều số liệu không nói.** Trong nghiên cứu không có ngăn đá, nên ở đây không có gì cho thấy sườn bên trái của quả đồi. Về phần ấy ta chỉ có các báo cáo trong bài tổng quan: ở −18 °C, trật tự trong tinh bột hầu như không tăng nữa sau ngày thứ ba [@loncaric2026]. Cái tủ lạnh cũng hơi ấm. Ở 4 °C, chênh lệch có thể lớn hơn.

**Một cái bẫy.** Tốc độ ở đây là độ dốc của một đường thẳng kẻ qua mười ngày. Với hộp bánh mì và bánh mì bột mì, đường thẳng ấy khớp kém: nó chỉ giải thích được 61 phần trăm độ phân tán. Các tác giả nói rằng bánh này đã rời khỏi đường thẳng sau ngày thứ năm. Vậy một con số duy nhất, 0,27, che khuất cả một đường cong.

**Thay đổi một điều.** Nấm mốc cũng có tiếng nói. Trong nghiên cứu này, bánh mì bột mì để trong túi kín ở nhiệt độ phòng thuộc loại mềm nhất, và nó cũng là bánh đầu tiên có mốc nhìn thấy được, từ ngày 4 hoặc 5. Trong tủ lạnh, suốt mười ngày không thấy mốc nào [@alpers2021]. Bạn sẽ chọn chỗ nào cho một gia đình ăn hết ổ bánh trong hai ngày, và chỗ nào cho một người cần đến mười ngày?

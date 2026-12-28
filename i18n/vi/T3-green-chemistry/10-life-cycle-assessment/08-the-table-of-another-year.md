---
title: Cái bảng của một năm khác
source: content/T3-green-chemistry/10-life-cycle-assessment/08-the-table-of-another-year.md
source_hash: 0425f7eb
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Bài này cần giấy, bút chì và một máy tính bỏ túi. Các hệ số lấy từ hai cái bảng mở cho mọi người, phần còn lại bạn tính.

Một kết luận là tốt khi nó vẫn đứng vững trước một cái bảng khác. Ở đây bạn đem ba kết luận của chương này ra thử.

::: lab lab:lca-other-factors (Câu nào của bạn sống sót?) {kind=data data=T3/uk-factors-2025,T3/grid-factors}

Bạn cần chừng 40 phút. Dưới đây là các hệ số của một cơ quan trong hai năm khác nhau, tính bằng kg CO₂e, và điện của ba vùng ở Hoa Kỳ năm 2023.

| Một đơn vị của | 2020 | 2025 |
| ------------------------------- | ---: | ---: |
| nhựa mới, 1 kg | 3,116 | 3,173 |
| thuỷ tinh mới, 1 kg | 0,843 | 1,403 |
| giấy mới, 1 kg | 0,919 | 1,345 |
| quần áo mới, 1 kg | 22,31 | 22,31 |
| điện từ các nhà máy điện, 1 kWh | 0,233 | 0,177 |

: Từ các bảng của chính phủ Vương quốc Anh [@ukfactors2025]. Các tệp trong thư mục dữ liệu có cả bản năm 2024 và 2026.

| Vùng | Điện, 1 kWh |
| ------------------------------- | ---: |
| Bang New York, vùng phía bắc | 0,110 |
| Hoa Kỳ, trung bình | 0,350 |
| Puerto Rico | 0,702 |

: Từ bảng eGRID cho năm 2023 [@egrid2023].

*Câu 1, bao bì.* "Trong tuần của chúng tôi, thuỷ tinh được tính nhiều nhất." (120 g nhựa, 300 g thuỷ tinh, 200 g giấy)

*Câu 2, chiếc áo.* "Vải được tính nhiều hơn tất cả việc giặt và sấy cộng lại." (0,15 kg vải; 0,90 kWh cho năm mươi lần giặt; 3,75 kWh cho năm mươi lượt máy sấy)

*Câu 3, hai con đường làm thuốc.* "Con đường năm 1992 cần ít hơn con đường cũ, và dung môi là phần lớn nhất của cả hai." (@ex:lca-milestone. 9,4; 26,4 và 6,3 kg cho con đường cũ; 3,5; 10,6 và 3,2 kg cho con đường mới)

1. *Trước hết hãy đoán.* Câu nào trong ba câu sẽ đổ?
2. Tính câu 1 với hai cột của bảng thứ nhất. Hãy làm một cái bảng nhỏ: đống nào thứ nhất, thứ hai, thứ ba?
3. Tính câu 2 cho cả ba vùng của bảng thứ hai. Hệ số của lưới điện phải lớn đến đâu để vải và điện hoà nhau? Trong danh sách của bạn có vùng nào như thế không?
4. Với câu 3, chúng ta không có cái bảng nào khác, vì các hệ số là số tròn của chúng tôi. Vậy hãy lật ngược nó. Hệ số của dung môi là 4,4. Hãy tìm giá trị mà ở đó dung môi và chất phản ứng của con đường cũ hoà nhau. Rồi tìm xem có giá trị nào của hệ số này, từ số 0 trở lên, cho con đường cũ thắng không.
5. Sau mỗi câu, hãy viết một trong ba lời: *đứng vững*, *đổ*, hoặc *đứng vững kèm điều kiện*. Nếu có một điều kiện, hãy viết nó vào trong câu.
6. Bây giờ hãy đổi cái bảng và giữ nguyên các sản phẩm. Nơi bạn sống, hoặc một quốc gia láng giềng, có in những hệ số như thế. Hãy tìm hệ số của điện, và viết bên cạnh nó năm, ranh giới hệ thống và tên của cơ quan. Làm lại câu 2.

:::

## Ba câu ấy đáng giá bao nhiêu {#sec:lca-three-sentences}

*Câu 1 đổ.* Với năm 2025, thứ tự là thuỷ tinh 0,42; nhựa 0,38; giấy 0,27. Với năm 2020 là nhựa 0,37; thuỷ tinh 0,25; giấy 0,18. Bao bì vẫn thế, và cái cân vẫn thế. Trong cả hai năm, chỉ điều này đứng vững: nhựa được tính nhiều hơn giấy, dù nó nhẹ hơn.

*Câu 2 đứng vững kèm điều kiện.* Tất cả phần điện là 4,65 kWh, và vải có 3,35 kg. Hai bên hoà nhau ở $3{,}35/4{,}65 = 0{,}72$ kg cho một kilôoát giờ. Vùng bắc bang New York có 0,51 kg điện cho cả đời chiếc áo, và mức trung bình của Hoa Kỳ là 1,63. Puerto Rico có 3,27, và đó là hoà, trong phạm vi sai số của bất cứ bảng cân đối nào loại này. Ở đó, chỉ thêm vài lần giặt là câu ấy đổ. Vậy hãy viết: "trên phần lớn các lưới điện ngày nay, cho một trăm ngày".

*Câu 3 đứng vững, và có thể thấy vì sao.* Dung môi của con đường cũ hoà với chất phản ứng của nó ở $9{,}4/6{,}0 = 1{,}6$ kg cho mỗi kilôgam, thấp hơn 4,4 rất xa. Và không hệ số nào cho dung môi giúp con đường cũ thắng. Nó mất nhiều dung môi hơn, nó dùng nhiều chất phản ứng hơn, và nó cần nhiều nhiệt hơn. Khi một bên tệ hơn ở *từng* hàng, không hệ số nào lật ngược được tổng. Chỉ các lượng mới làm được, và phần dung môi quay lại là một lượng như thế.

Điều này đáng nhớ. Một phép so sánh mà trong đó một bên thua ở mọi hàng thì chẳng cần hệ số nào. Một phép so sánh mà các hàng chỉ về những hướng khác nhau thì *sống* nhờ các hệ số của nó. Vậy hãy nhìn các hàng trước, và nhìn tổng sau.

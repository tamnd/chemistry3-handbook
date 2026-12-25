---
title: Nhiều phản ứng
source: content/F5-programming-and-data-for-chemists/08-many-reactions/index.md
source_hash: 4ed65cc7
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:mny-opening {fig=f5-08-opening-storm-and-calm width=1}
Một phản ứng, tính hai lần. Cả hai chương trình có cùng ba phương trình tốc độ. Các chất là bịa ra, và lúc nào B cũng chỉ có một chút xíu.
:::

Máy tính đi dọc theo một phản ứng, mỗi bước dài một phần nghìn giây. Suốt chín giây chẳng có gì đáng ngờ. Rồi một lượng thành âm, lượng kế tiếp là một triệu, và ngay sau đó chương trình chỉ còn in ra `NaN`, "không phải là số". Trong cốc thì không có gì xảy ra cả. Vậy cái gì đã xảy ra trong chương trình?

@fig:mny-opening cho thấy vết B do hai chương trình tính. Đường cong bên trái là một dải sẫm, vì B nhảy theo từng bước, mỗi giây một nghìn lần. Đến 9,4 giây thì nó rời khỏi hình. Đường cong bên phải thì êm. Nó đi đến 400 000 giây, tức là hơn bốn ngày, mà số bước lại ít hơn bên trái.

Có thể bạn nghĩ chương trình bên trái có lỗi. Không có lỗi nào. Nó làm đúng điều được giao, không sai một dòng. Cái sai nằm ở kế hoạch, và bằng bút chì bạn tính được khi nào cái sai ấy lộ ra.

::: figure fig:mny-three-views {fig=f5-08-three-views-network width=1}
Một cái cốc yên lặng, hai phân tử gặp nhau, và một dòng của danh sách. Chương trình chỉ cần thứ ba.
:::

Trong chương này, bạn đưa cho máy tính một danh sách, như phần thứ ba của @fig:mny-three-views, và nó tự viết các phương trình tốc độ. Rồi nó theo chúng đi qua thời gian. Với ba dòng, bạn sẽ thấy một phản ứng êm ả bị vỡ. Với một kiểu bước tốt hơn, bạn sẽ chữa được. Và ở cuối chương, danh sách có hai mươi bốn dòng, và đó là một ngày hè trong không khí.

## Mục tiêu

Sau chương này bạn có thể:

- biến một danh sách các giai đoạn thành phương trình tốc độ mà không phải viết tay phương trình nào;
- tìm bước dài nhất mà vẫn an toàn;
- đi một bước biết nhìn vào chính điểm cuối của nó;
- để chương trình tự chọn độ dài của bước, và nói được dung sai hứa điều gì;
- kiểm thử kết quả bằng những tổng phải giữ nguyên, và nói được điều mà không bài kiểm thử nào kiểu này nhìn thấy.

## Bạn đã sẵn sàng chưa?

1. Một chất có lượng 1 và phân huỷ với hằng số 0,5 mỗi giây. Sau một bước Euler dài 0,4 s, nó ở đâu?
2. Vẫn chất ấy, nhưng bước dài 5 s. Điều gì hỏng?
3. Tốc độ của giai đoạn $\ce{B + C -> D}$ là gì, nếu nó xảy ra đúng như được viết?
4. Trong Go, dòng này làm gì: `c[1] = c[1] + 0.1`?

Đây là đáp án. Câu 1: độ dốc là −0,5, và bước dừng ở $1 - 0{,}4 \times 0{,}5 = 0{,}8$ (@sec:num-one-step). Câu 2: nó dừng ở −1,5. Bước dài quá mức mà sự phân huỷ này chịu được (@der:num-stable). Câu 3: tốc độ là $k\,[\ce{B}][\ce{C}]$. Điều này đúng cho một giai đoạn đơn lẻ, trong đó hai phân tử gặp nhau, chứ không đúng cho cả một phản ứng (@sec:fas-gate). Câu 4: lượng thứ hai trong danh sách `c` tăng thêm 0,1, vì các vị trí được đếm từ 0 (@sec:hlo-round).

## Dự đoán

Một cơ chế có ba giai đoạn. Có giai đoạn nhanh gấp một trăm nghìn lần giai đoạn chậm, và chất B trong đó gần như không có: không bao giờ quá bốn phần trong một trăm nghìn. Một người bạn nói: "Vậy thì bỏ B ra khỏi chương trình đi. Chẳng ai thấy thiếu đâu." Bạn ấy có đúng không? Hãy viết ra có hay không, và một lí do. Ta sẽ trở lại câu này ở @sec:mny-two-speeds.

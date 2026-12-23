---
title: Cân bằng phương trình bằng đại số
source: content/F1-mathematics-for-chemists/03-balancing-as-algebra/index.md
source_hash: 351cc8d6
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:bal-four-equations {fig=f1-03-four-equations width=1}
Bốn phương trình cho cùng một phản ứng. Bên phải là số nguyên tử ở mỗi phía của mũi tên, và ở dòng nào hai phía cũng bằng nhau. Một chương trình máy tính đã đếm.
:::

Trong phòng thí nghiệm, một nhà hoá học nhỏ từng giọt hydrogen peroxide (nước oxi già) vào một dung dịch màu tím. Chất màu tím là potassium permanganate (thuốc tím), và trong bình còn có sulfuric acid (axit sunfuric). Giọt rơi vào đâu, chỗ ấy sủi bọt. Khí bay lên là oxygen. Một lúc sau màu tím biến mất, và chất lỏng trong như nước (@fig:bal-oxygen-foam).

::: figure fig:bal-oxygen-foam {fig=f1-03-oxygen-foam width=0.95}
Những gì nhà hoá học thấy trong phòng thí nghiệm. (a) Permanganate màu tím trong acid. (b) Hydrogen peroxide nhỏ vào, và oxygen bay lên. (c) Màu tím đã hết.
:::

Cô muốn ghi lại điều vừa xảy ra. Cô biết đã cho những gì vào bình và cuối cùng trong bình có những gì. Cô hỏi bốn đồng nghiệp về các con số, và nhận được bốn phương trình của @fig:bal-four-equations. Phương trình nào cũng cân bằng. Bạn cứ lấy bút chì mà kiểm tra, bao lâu cũng được. Vậy phương trình nào xảy ra trong bình? Hãy chọn một câu:

1. Phương trình thứ nhất. Nó có các số nhỏ nhất, mà người ta viết phương trình với bộ số nguyên nhỏ nhất.
2. Một trong các phương trình kia. Ở những phương trình còn lại, ai đó đã nhầm.
3. Cả bốn đều cân bằng, và trên giấy không thể biết phương trình nào xảy ra.

Đây không phải là trò đánh đố với một lỗi viết giấu ở đâu đó. Ở dòng nào mọi nguyên tử cũng có đủ, cả hai phía. Vậy một phương trình đã cân bằng vẫn có thể là phương trình sai. Chương này hỏi vì sao có chuyện đó, chuyện đó hay gặp đến mức nào, và ai là người quyết định.

Có lẽ bạn đã học cân bằng bằng cách thử: đổi một số, đếm, đổi số tiếp theo, đếm lại. Với ngọn lửa bếp ga, cách ấy rất ổn. Nhưng nó không cho bạn biết còn đáp án thứ hai hay không. Muốn biết, ta cần một cách tìm ra mọi đáp án cùng một lúc. Nó tên là đại số tuyến tính, một cái tên to cho việc nhân, cộng và giữ một cái bảng cho ngăn nắp. Nếu bạn tính được $3 \cdot 2 - 6$ thì bạn làm được mọi bước của chương này.

## Mục tiêu

Sau chương này bạn có thể:

- viết các nguyên tử của một phản ứng thành một bảng, có thêm một hàng cho điện tích;
- tìm các số của một phương trình bằng những bước biến đổi hàng, không phải thử lần nào;
- nhìn bảng mà nói được có bao nhiêu đáp án khác nhau, trước khi đi tìm đáp án;
- nói được thí nghiệm phải thêm điều gì khi cái bảng còn để ngỏ;
- tìm những tổng mà một phản ứng không thể làm thay đổi, dù các bước của nó nhanh hay chậm.

## Bạn đã sẵn sàng chưa?

1. Ba phân tử $\ce{H2SO4}$ có bao nhiêu nguyên tử oxygen? Tập P1 nói về các công thức.
2. $2 \cdot (-4) + 2 \cdot 3 + 1 \cdot 4$ bằng bao nhiêu?
3. $2 - 8 \cdot \tfrac{1}{3}$ bằng bao nhiêu, viết dưới dạng phân số?
4. Giải $3x + 6 = 0$.
5. Hydrogen cháy với oxygen thành nước. Để có hai phân tử $\ce{H2O}$ thì cần bao nhiêu phân tử mỗi chất?

Đáp án là $12$; $2$; $-\tfrac{2}{3}$; $x = -2$; hai $\ce{H2}$ và một $\ce{O2}$.

## Dự đoán

Phản ứng của cái bình tím có bảy chất tham gia, và năm nguyên tố: potassium, manganese, lưu huỳnh, hydrogen và oxygen. Giả sử khi bạn nhân đôi một phương trình thì vẫn coi đó là cùng một phương trình. Có thể viết được bao nhiêu phương trình cân bằng khác nhau: một, hai, hay nhiều đến mức không đếm nổi? Hãy nêu một lí do, dù lí do còn yếu. @sec:how-many-answers sẽ cho lời giải.

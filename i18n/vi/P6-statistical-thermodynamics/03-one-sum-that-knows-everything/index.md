---
title: Một cái tổng biết hết mọi điều
source: content/P6-statistical-thermodynamics/03-one-sum-that-knows-everything/index.md
source_hash: dc52ada4
translator: agent:vi-2026-12
reviewed_by: ""
---

Cửa hàng đưa cho bạn một tờ hoá đơn. Tên các món hàng đã bị xé mất, chỉ còn dòng cuối cùng: 18,40. Người ta đã mua gì? Không ai nói được. Một cái tổng quên các phần của mình, và vì thế cửa hàng mới in cả danh sách dài.

::: figure fig:prt-opening {fig=p6-03-opening-receipt width=1}
Hai cái tổng. Trái: một tờ hoá đơn bị xé, không ai tìm được từ đó đã mua những gì. Phải: một dải giấy ghi một cái tổng của một phân tử ở ba nhiệt độ.
:::

Bên phải của @fig:prt-opening là một dải giấy khác, cũng ghi những cái tổng. Một phân tử có hai trạng thái, trạng thái trên nằm cao hơn trạng thái dưới 1 kJ/mol. Với ba nhiệt độ, ai đó đã cộng hai con số lại. Kết quả là 1,0902 ở 50 K, 1,3004 ở 100 K và 1,6697 ở 300 K. Ta chỉ biết có thế.

Từ dải giấy này, bạn sẽ tìm ra năng lượng của một mol phân tử ấy ở mỗi nhiệt độ. Bạn sẽ tìm ra cần bao nhiêu nhiệt để làm chúng ấm lên, rồi entropy, rồi chúng sinh được bao nhiêu công. Bạn không cần danh sách các món hàng. Làm sao một cái tổng lại biết nhiều hơn các phần của mình?

::: figure fig:prt-three-views {fig=p6-03-three-views-two-states width=1}
Một mẫu có hai trạng thái nhìn theo ba cách. Trái: mẫu được làm ấm, và nhiệt kế chỉ nhiệt độ. Giữa: một trăm phân tử nằm trên hai mức. Phải: lượng nhiệt cần cho thêm một kelvin, với một cái bướu ở vùng lạnh.
:::

@fig:prt-three-views cho thấy mẫu ấy trên nhiệt kế, trên cái thang của nó và trên đồ thị. Đồ thị có một cái bướu. Ở 10 K mẫu hầu như không nhận nhiệt, ở 50 K nó nhận nhiều nhất, và ở 300 K nó gần như thôi hẳn. Nhiệt dung của các tinh thể trong P3 cứ ấm lên là tăng. Nhiệt dung này tăng rồi lại giảm. Đến cuối mục thứ ba, bạn vẽ được nó bằng tay.

Câu trả lời thì ngắn. Cái tổng này không phải là một con số. Nó là một con số *cho mỗi nhiệt độ*, và những gì nó biết nằm ở cách nó thay đổi.

## Mục tiêu

Sau chương này, bạn có thể:

- nói bằng lời cái tổng $q$ đếm gì, và tính nó cho hai trạng thái, cho ba trạng thái và cho một cái thang;
- tìm tỉ lệ của mỗi mức, kể cả khi vài trạng thái có cùng một năng lượng;
- tìm năng lượng trung bình từ các tỉ lệ, rồi tìm lại lần nữa từ độ dốc của $\ln q$;
- nói vì sao nhiệt dung của hai trạng thái có một cái bướu, và tìm khoảng cách từ đỉnh của nó;
- tìm entropy và năng lượng Helmholtz, và nói mỗi đại lượng liên quan gì đến số cách;
- nói khi nào một mẫu có $q^N$, và điều gì thay đổi khi nhiệt đi vào, điều gì khi một vách di chuyển.

## Bạn đã sẵn sàng chưa?

1. Hai trạng thái cách nhau một $kT$. Cứ một trăm phân tử ở trạng thái dưới thì có bao nhiêu phân tử ở trạng thái trên?
2. Khi một phân tử đi lên, ai mất số cách?
3. $\mathrm{d}(\ln y)/\mathrm{d}T$ là gì, khi $y$ phụ thuộc vào $T$?
4. $C_V$ là độ dốc của cái gì?
5. Một bình thép đặt trong căn phòng có nhiệt độ không đổi. Đại lượng nào giảm khi có điều gì tự xảy ra trong bình?

Các câu trả lời là: 37 (@eq:bol-ratio). Kho mất số cách (@law:bol-store). Ở câu 3, đó là $\frac1y\frac{\mathrm{d}y}{\mathrm{d}T}$, sự thay đổi tính theo phần của toàn bộ. Ở câu 4, đó là độ dốc của $U$ theo $T$ (@eq:acc-capacities). Ở câu 5, đó là $A = U - TS$ (@def:gib-helmholtz-energy).

## Dự đoán

Một phân tử có hai trạng thái. Bạn làm nó nóng lên mãi, không giới hạn. Khi ấy tỉ lệ phân tử ở trạng thái trên là bao nhiêu: tất cả, một nửa, hay muốn bao nhiêu cũng được? Hãy viết ra cùng với lí do. Mục đầu tiên có câu trả lời.

---
title: Cánh tay thứ ba
source: content/M1-polymer-chemistry/06-networks-and-gels/01-the-third-arm.md
source_hash: e9ce715e
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong Chương 4 và 5, mỗi đơn vị có hai đầu. Một thay đổi nhỏ làm ra cả một loại vật chất mới: một đơn vị có ba.

## Một đường thẳng hay một cái cây {#sec:gel-line-or-tree}

Lấy một đơn vị có hai cánh tay và nối những đơn vị khác vào nó. Bạn được gì? Một mạch thẳng, dù bạn làm thế nào. Nó có hai đầu tự do, và dù dài đến đâu nó vẫn giữ hai đầu tự do.

Bây giờ lấy một đơn vị có ba cánh tay. Nối đơn vị thứ hai vào nó rồi đếm các cánh tay tự do: có bốn. Nối đơn vị thứ ba, và có năm. Mỗi đơn vị mới dùng hết hai cánh tay, mỗi phía của liên kết nối một cánh tay, và nó mang đến ba. Vậy sau mỗi bước phân tử có thêm một cánh tay tự do. Nó càng lớn thì càng có nhiều chỗ để lớn tiếp (@fig:gel-line-or-tree).

::: figure fig:gel-line-or-tree {fig=m1-06-line-or-tree width=1}
Bảy đơn vị có hai cánh tay và bảy đơn vị có ba cánh tay, mỗi bên nối bằng sáu liên kết nối. Các cánh tay tự do được vẽ thành những đầu để ngỏ. Mạch thẳng có hai, còn cái cây có chín.
:::

Hãy đếm một lần cho trường hợp chung. Một phân tử gồm $x$ đơn vị, mỗi đơn vị $f$ cánh tay, có $x\,f$ cánh tay. Nó cần $x - 1$ liên kết nối để giữ lại với nhau, và chúng dùng hết $2(x-1)$ cánh tay. Số cánh tay tự do là
$$ x\,f - 2(x-1) = x(f-2) + 2. $$ {#eq:gel-free-arms}

Với $f = 2$, phần thứ nhất bằng không và còn lại 2. Với $f = 3$ có $x + 2$. Tất cả sự khác nhau là do cánh tay thứ ba.

## Đếm các cánh tay của một phân tử {#sec:gel-counting-arms}

::: definition def:gel-functionality (Độ chức)
**Độ chức** $f$ của một phân tử là số liên kết nối mà nó có thể tạo với các phân tử khác *trong một phản ứng cho trước*. Trong chương này ta cũng gọi đó là số *cánh tay* của nó.
:::

Mấy chữ "trong một phản ứng cho trước" không đứng đó để trang trí. Số cánh tay không thuộc về phân tử. Nó thuộc về phân tử *và* bạn của nó. Hãy nhìn sáu trường hợp trong @fig:gel-count-the-arms.

::: figure fig:gel-count-the-arms {fig=m1-06-count-the-arms width=1}
Sáu phân tử với các cánh tay được đánh dấu bằng chấm. Dòng chữ dưới mỗi phân tử nêu phản ứng được nói đến.
:::

- [Ethane-1,2-diol]{.idx} (etylen glicol) có hai nhóm $\ce{OH}$. Với các acid (axit) nó tạo hai liên kết nối ester (este), vậy $f = 2$.
- [Glycerol]{.idx} (glixerol) có ba nhóm $\ce{OH}$, và $f = 3$ trong cùng phản ứng ấy.
- Citric acid (axit xitric) có ba nhóm acid. Với các alcohol (ancol) thì $f = 3$. Nhóm $\ce{OH}$ của chính nó cũng có thể phản ứng, và khi ấy bạn phải nói rõ.
- Methanol (metanol) có một, $f = 1$. Nó là một chất chặn mạch (@sec:stg-stopper).
- [Ethane-1,2-diamine]{.idx} (etan-1,2-điamin) có hai nguyên tử nitơ. Với một acid, mỗi nhóm $\ce{NH2}$ tạo một liên kết nối amide (amit), và $f = 2$. Với một *epoxide* thì cả hai nguyên tử hydrogen (hiđro) ở mỗi nitơ đều có thể bị thay thế. Khi ấy cũng phân tử này có $f = 4$.
- Styrene (stiren) không có $\ce{OH}$ và không có $\ce{NH2}$. Nhưng liên kết đôi của nó mở ra, và khi ấy mỗi nguyên tử trong hai nguyên tử carbon (cacbon) có một bàn tay rảnh. Trong một mạch như thế $f = 2$. Chương 7 nói về phản ứng này.

::: example ex:gel-diamine-twice (Một phân tử, hai con số)
Bạn trộn hexane-1,6-diamine (hexan-1,6-điamin) với hexanedioic acid (axit hexanđioic), và trong một cốc khác thì trộn nó với một phân tử có hai vòng epoxide. Trong cốc nào có thể hình thành một tấm lưới?

*Với acid.* Diamine có hai cánh tay, và acid có hai. Mọi mạch đều là mạch thẳng. Đó là nylon, và nó nóng chảy được.

*Với epoxide.* Diamine có bốn nguyên tử hydrogen ở hai nguyên tử nitơ, vậy $f = 4$. Bạn của nó có hai cánh tay. Bây giờ một tấm lưới có thể hình thành.

*Kiểm tra.* Hãy đếm liên kết nối chứ đừng đếm nguyên tử. Trong cốc thứ hai, một diamine giữ được bốn phân tử bạn, và mỗi phân tử bạn giữ thêm một diamine ở phía bên kia.
:::

## Số cánh tay trung bình {#sec:gel-mean-arms}

Một hỗn hợp thường có nhiều loại đơn vị. Khi ấy người ta tính một trung bình:
$$ f_\mathrm{av} = \frac{\text{tất cả cánh tay}}{\text{tất cả phân tử}}. $$ {#eq:gel-mean-arms}

| Hỗn hợp | Phân tử | Cánh tay | $f_\mathrm{av}$ |
| ---------------------------------------- | ------ | ------ | ------ |
| một diacid và một diamine, 1 với 1 | 2 | 4 | 2 |
| glycerol và một diacid, 2 với 3 | 5 | 12 | 2,4 |
| một diamine có bốn N−H và một bạn có hai vòng, 1 với 2 | 3 | 8 | 2,667 |
| một đơn vị có ba cánh tay như nhau, đứng một mình | 1 | 3 | 3 |

Table: Những hỗn hợp có số cánh tay của loại này bằng số cánh tay của loại kia. Trung bình nằm giữa số cánh tay nhỏ nhất và lớn nhất.

Ở mỗi dòng, hai loại cánh tay có số lượng bằng nhau, như trong @sec:stg-left-over với $s = 1$. Trung bình đúng bằng 2 cho những mạch thẳng. Trung bình trên 2 có đủ để thành tấm lưới không? Gần đủ, và mục sau sẽ nói cho chính xác.

## Một từ cho kết quả {#sec:gel-word-network}

::: definition def:gel-network (Mạng lưới polymer)
Một **mạng lưới polymer** là một phân tử trong đó nhiều mạch bị buộc vào nhau ở nhiều chỗ, đến mức nó đi từ thành này sang thành kia của bình. Chỗ có ba mạch trở lên gặp nhau là một *nút*. Một cầu nối ngắn giữa hai mạch là một [liên kết ngang]{.idx}. Ta cũng gọi mạng lưới ngắn gọn là *tấm lưới*.
:::

Bạn thấy từ này theo ba cách nhìn trong @fig:gel-three-views-of-a-net. Khối trong suốt trên mặt bàn giữ được hình dạng. Trong bức tranh ở giữa, các mạch của nó gặp nhau ở những cái nút, và có một con đường từ thành bên trái sang thành bên phải. Ở bên phải bạn thấy một cái nút nhìn gần: một phân tử nhỏ có bốn cánh tay, cả bốn đều đã dùng.

::: figure fig:gel-three-views-of-a-net {fig=m1-06-three-views-of-a-net width=1}
Một tấm lưới theo ba cách nhìn: một khối giữ được hình dạng, những mạch gặp nhau ở các nút, và một cái nút. Con đường xuyên qua tấm lưới từ thành này sang thành kia được đánh dấu. Các kích thước không đúng tỉ lệ.
:::

Một mạch thẳng gồm 1000 đơn vị thì dài, nhưng nó chỉ là một trong vô số phân tử trong cốc, và chúng trượt qua nhau. Một tấm lưới thì khác. Bạn không thể kéo một phần ra mà không kéo theo phần còn lại. Vì thế nó không chảy.

::: figure fig:gel-check-how-many-arms {fig=m1-06-check-how-many-arms width=1}
Bốn phân tử, từ A đến D. A và B gặp một acid. C gặp một epoxide. D gặp một alcohol.
:::

::: check chk:gel-the-third-arm
1. Mỗi phân tử trong @fig:gel-check-how-many-arms có bao nhiêu cánh tay trong phản ứng ghi ở đó?
2. Một cái cây có 100 đơn vị, mỗi đơn vị ba cánh tay. Nó có bao nhiêu cánh tay tự do?
3. Glycerol và hexanedioic acid được trộn, một phân tử với một phân tử. $f_\mathrm{av}$ là bao nhiêu? Hai loại cánh tay có cân đối không?
4. Một người bạn nói: "Ethane-1,2-diamine có độ chức bằng 2." Bạn hỏi lại câu gì?
:::

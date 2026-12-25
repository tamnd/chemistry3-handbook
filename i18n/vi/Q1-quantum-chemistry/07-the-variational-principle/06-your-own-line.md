---
title: Nét vẽ của riêng bạn
source: content/Q1-quantum-chemistry/07-the-variational-principle/06-your-own-line.md
source_hash: beeefd1a
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần trang này, giấy kẻ ô vuông, một cây bút chì, một máy tính bỏ túi và chừng nửa giờ. Chưa có người nào làm thử. Các con số trong phần "So sánh" là do tính ra.

Ở đầu chương bạn đã vẽ một đường cong. Bây giờ bạn xem nó đáng giá bao nhiêu. Bạn không cần tích phân nào. Mười một độ cao và một phép cộng làm hết mọi việc.

## Câu hỏi

Một đường cong mà người ta vẽ theo cảm giác đến gần mức thấp nhất được bao nhiêu? Và có đúng là không ai xuống được dưới vạch không?

::: lab lab:gue-your-own-line (Nét vẽ của riêng bạn) {kind=activity materials=none}

1. *Vẽ.* Cái hộp rộng 10 ô. Hãy vẽ một nét bất kì từ bức tường trái sang bức tường phải. Nó bằng 0 ở cả hai bức tường, không có chỗ nhảy, và không dựng đứng ngay từ chỗ bắt đầu. Bạn có thể dùng @fig:gue-lab-grid.
2. *Đọc.* Ghi độ cao $y$ ở mỗi vạch trong 11 vạch, từ vạch 0 đến vạch 10. Độ cao đầu tiên và cuối cùng là 0. Dùng đơn vị nào cũng được.
3. *Các bậc.* Viết hiệu $d$ từ mỗi độ cao đến độ cao tiếp theo. Có 10 bậc. Hãy thử lại: cộng cả dấu thì tổng của chúng bằng 0.
4. *Hai tổng.* Cộng bình phương của mười bậc, $\sum d^2$. Cộng bình phương của các độ cao, $\sum y^2$.
5. *Năng lượng nhanh.* Tính theo đơn vị là mức thấp nhất, nó bằng
$$ \frac{E}{E_1} \approx \frac{100\,\sum d^2}{\pi^2\,\sum y^2}. $$ {#eq:gue-lab-quick}
6. *Năng lượng chặt.* Nối các điểm của bạn bằng những đoạn thẳng. Với *nét gãy khúc này*, năng lượng không có sai số nào, nếu bạn lấy
$$ \frac{E}{E_1} = \frac{100\,\sum d^2}{\pi^2\left(\sum y^2 - \tfrac16\sum d^2\right)}. $$ {#eq:gue-lab-strict}
7. *Thử thắng.* Thay đổi một hoặc hai độ cao rồi tính lại. Nếu các bạn là một lớp, hãy ghi mọi kết quả lên một trục số trên bảng. Ai đến gần số 1 nhất?

:::

::: figure fig:gue-lab-grid {fig=q1-07-lab-eleven-points width=1}
Lưới có 11 vạch và một nét vẽ tay. Các độ cao được đọc ở các vạch và nối bằng những đoạn thẳng.
:::

@fig:gue-lab-table có các tổng cho đường này.

::: figure fig:gue-lab-table {fig=q1-07-lab-energy-table width=1}
Bảng của bài thực hành cho đường trong @fig:gue-lab-grid. Mười bậc có tổng bằng 0, tổng các bình phương của chúng là 28, và tổng bình phương của các độ cao là 253.
:::

## Vì sao có hai công thức

Giữa hai vạch, đường của bạn là một đoạn thẳng, nên độ dốc của nó bằng mười lần bậc. Mười đoạn, mỗi đoạn rộng một phần mười cái hộp, cho $\int\phi'^2\,\mathrm{d}x = 10\sum d^2$. Phần này đúng trong cả hai công thức.

Diện tích dưới bình phương của độ cao mới là phần khó. Công thức nhanh lấy mười dải với độ cao ở các vạch, $\tfrac1{10}\sum y^2$. Nhưng bình phương của một đoạn thẳng võng xuống thấp hơn những dải ấy một chút. Diện tích chính xác của một đoạn từ $y_1$ đến $y_2$ bằng một phần mười của $\tfrac13(y_1^2 + y_1y_2 + y_2^2)$, và biểu thức này bằng $\tfrac12(y_1^2 + y_2^2) - \tfrac16d^2$. Cộng lại, ta được @eq:gue-lab-strict.

## So sánh

| Đường | Các độ cao | Nhanh | Chặt |
| --- | --- | --- | --- |
| cái lều | 0 1 2 3 4 5 4 3 2 1 0 | 1,192 | 1,216 |
| parabol | 0 9 16 21 24 25 24 21 16 9 0 | 1,003 | 1,020 |
| nét vẽ tay ở @fig:gue-lab-grid | 0 1 3 5 7 8 7 6 4 2 0 | 1,121 | 1,142 |
| hai ngọn đồi | 0 4 7 7 5 4 5 7 7 4 0 | 2,068 | 2,141 |
| các điểm trên đường cong đúng | $\sin(\pi x/L)$ | 0,992 | 1,008 |

- *Cái lều* cho kết quả đúng với công thức chặt, 1,216 như ở @sec:gue-cost-of-a-curve. Cái lều làm bằng những đoạn thẳng, nên không mất gì cả.
- *Hãy nhìn hàng cuối.* Công thức nhanh cho 0,992. Có người đã thắng nguyên lí! Không phải. Năng lượng nhanh không thuộc về đường cong nào cả, vì hai diện tích của nó lấy từ hai đường khác nhau. Với công thức chặt, cũng những điểm ấy cho 1,008, và với 11 điểm thì không ai xuống thấp hơn thế.
- *Nếu kết quả của bạn nhỏ hơn 0,99* với công thức nhanh, hoặc nhỏ hơn 1 với công thức chặt, thì có chỗ nhầm trong một tổng nào đó. Bạn biết chắc điều này, dù chưa hề đi tìm chỗ nhầm.
- *Nếu đường của bạn có chỗ dốc,* hãy tìm bậc tốn nhất. Đó là $d^2$ lớn nhất trong danh sách của bạn. Làm bậc này nhỏ đi thì năng lượng giảm.

## Thay đổi một thứ

- *Một công thức nấu ăn không cần đến mắt.* Hãy thay mỗi độ cao ở bên trong bằng một phần tư độ cao bên trái, cộng một nửa chính nó, cộng một phần tư độ cao bên phải. Với đường trong hình, năng lượng chặt đi 1,142; 1,082; 1,059; 1,043. Hãy làm ba lượt với đường của bạn. Vì sao năng lượng chỉ có thể giảm? (Khi lấy trung bình, những sóng nhanh mất đi sớm hơn những sóng chậm, nên phần góp của chúng nhỏ dần.)
- *Một trạng thái khác.* Hãy vẽ một nét đổi dấu ở giữa, với nửa phải đúng là nửa trái lấy ngược dấu. Bây giờ giá trị thấp nhất bạn đến được là bao nhiêu? (Bốn, theo @sec:gue-higher-levels.)
- *Cái bậc trên sàn.* Nâng sàn của nửa phải lên $2E_1$, như ở @sec:gue-mixture. Hãy cộng thêm hai lần phần của $\sum y^2$ nằm ở bên phải, và tính vạch giữa một nửa. Bạn phải dời đường của mình về phía nào?

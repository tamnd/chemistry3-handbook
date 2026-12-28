---
title: Những công thức không tròn số
source: content/M2-solid-state-chemistry/10-formulas-that-are-not-whole/index.md
source_hash: a0ff0cf4
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một viện bảo tàng có một hòn đá đen, và nhãn của nó ghi "wüstite, FeO". Vậy cứ một nguyên tử sắt thì phải có một nguyên tử oxygen (oxi). Một nhà hoá học cân sắt và oxygen trong nhiều mảnh của chất rắn này, và không lần nào tìm được một đối một. Lúc nào cũng thiếu sắt. *Cái nhãn sai, hay định luật về các số nguyên sai?*

::: figure fig:fex-opening {fig=m2-10-opening-label-in-a-museum width=1}
Một cái nhãn, và điều mà cái cân nói về nó. Con số bên phải là của mẫu nhiều sắt nhất trong sáu mẫu được đo năm 1933.
:::

Có lẽ các mảnh đá bị bẩn, hay có người đo kém? Đó là một phỏng đoán đầu tiên rất hợp lí, và hai trăm năm trước các nhà hoá học đã cãi nhau về những trường hợp như thế. Nhưng chất rắn này sạch. Tia X cho thấy một tinh thể duy nhất với hình mẫu của muối, và không có vạch nào của một chất rắn thứ hai bên cạnh. Sắt thiếu ở *bên trong* tinh thể ấy, cứ khoảng hai mươi ion thì thiếu một.

Bạn đã gặp những chỗ trống như thế ở Chương 9. Ở đó chúng hiếm, và công thức của muối vẫn là $\ce{NaCl}$ đến tận chữ số thứ tư. Ở đây chúng nhiều đến mức bạn cân được chúng. Khi ấy công thức của chất rắn giống như $\mathrm{Fe_{0.95}O}$.

::: figure fig:fex-three-views {fig=m2-10-three-views-wustite width=1}
Wüstite trong ba cách nhìn. Với mắt, đó là một chất rắn đen. Với các ion, đó là một tinh thể có chỗ trống. Trên giấy, đó là một công thức có chữ $x$.
:::

Một khuyết tật mà bạn đếm được bằng cái cân thì cũng là một khuyết tật mà bạn dùng được. Chỗ trống của một oxide để cho oxygen đi xuyên qua một chất rắn, còn chỗ trống của một oxide khác cất oxygen trong khí thải của xe hơi. Vì vậy chương này hỏi ba điều: làm sao biết cái gì đang thiếu, cái gì quyết định nó thiếu bao nhiêu, và làm sao để có chỗ trống theo ý mình.

Chương này kể những chất rắn ấy là gì và người ta đã hiểu chúng ra sao. Nó không kể cách làm ra chúng.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một công thức có chữ $x$, và tính nó từ phần trăm khối lượng;
- tìm những điện tích bù cho các ion bị thiếu;
- dùng khối lượng riêng để quyết định tinh thể có loại khuyết tật nào;
- suy ra tỉ lệ chỗ trống đi theo áp suất oxygen như thế nào;
- đọc thành phần của một tinh thể hỗn hợp từ cạnh ô mạng của nó, và nói khi nào không nên tin cách đọc này;
- nói khi nào một chữ $x$ thuộc về một tinh thể, và khi nào nó che đi hai tinh thể.

## Bạn đã sẵn sàng chưa?

1. Trong tinh thể $\ce{FeO}$, một chỗ trống của $\ce{Fe^2+}$ có kí hiệu gì?
2. Một khối lập phương có cạnh 430 pm chứa bốn đơn vị $\ce{FeO}$. Bạn cần gì để tính khối lượng riêng của nó?
3. Để kiểm tra một phương trình có khuyết tật, bạn đếm ba thứ nào?
4. Với $\ce{N2O4(g) <=> 2NO2(g)}$, hằng số là $K$. Khi áp suất của $\ce{N2O4}$ lớn lên 100 lần thì $p(\ce{NO2})$ thay đổi bao nhiêu lần?

Đây là các câu trả lời. Câu 1: kí hiệu là $\mathrm{V_{Fe}^{\prime\prime}}$, vì ở đó không có gì, mà chỗ ấy vốn dành cho $+2$ (@sec:vac-signs). Câu 2: bạn cần khối lượng của một mol $\ce{FeO}$ và hằng số Avogadro @eq:cub-density. Câu 3: bạn đếm chỗ, khối lượng và điện tích (@law:vac-three-balances). Câu 4: 10 lần, vì trong $K$ áp suất của $\ce{NO2}$ được bình phương (@law:far-mass-action).

Nếu câu 4 khó, hãy đọc lại @sec:far-power. Phần giữa của chương này là một câu hỏi cùng loại.

## Dự đoán

Trong một tinh thể sắt oxide (oxit), cứ hai mươi ion sắt thì thiếu một. Các ion *khác* làm gì để tinh thể không mang điện?

1. Không làm gì. Một phần hai mươi thì không đáng kể.
2. Một số ion oxide cũng bỏ đi.
3. Một số ion sắt nhận điện tích cao hơn.

Hãy viết dự đoán của bạn ra, kèm một lí do. Câu trả lời ở @sec:fex-charges.

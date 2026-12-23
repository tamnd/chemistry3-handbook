---
title: Một phương trình có số 1399
source: content/F1-mathematics-for-chemists/03-balancing-as-algebra/06-an-equation-with-1399-in-it.md
source_hash: 93ec4388
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần trang này, một cây bút chì và nửa giờ. Chưa có người nào làm thử bài này.

## Câu hỏi

Có một câu đố cũ mà các nhà hoá học vẫn đem ra đố nhau. Phải cân bằng chín chất, và chất đầu tiên là một con quái vật:

$$ \ce{[Cr(N2H4CO)6]4[Cr(CN)6]3}, \quad \ce{KMnO4}, \quad \ce{H2SO4} \quad \text{đi vào,} $$
$$ \ce{K2Cr2O7}, \quad \ce{MnSO4}, \quad \ce{CO2}, \quad \ce{KNO3}, \quad \ce{K2SO4}, \quad \ce{H2O} \quad \text{đi ra.} $$

Không ai nói rằng phản ứng này xảy ra trong một cái bình nào. Đây là câu đố về phép đếm. Số lớn nhất trong đáp án có bốn chữ số, và thử từng số thì cả đời cũng không tới. Có bảng thì chỉ cần mười dòng.

Trước khi bắt đầu, hãy viết ra hai điều bạn đoán. Có bao nhiêu số tự do? Và số đứng trước $\ce{H2SO4}$ lớn đến đâu?

::: lab lab:bal-long (Một phương trình có số 1399) {kind=activity materials=none}

1. **Đọc con quái vật.** Gọi nó là G. Đếm số nguyên tử Cr, N, H, C và O của nó. Số 6 ngoài ngoặc tròn nhân với mọi thứ trong ngoặc, và số 4 ngoài ngoặc vuông cũng thế.
2. **Viết cái bảng.** Mỗi nguyên tố một hàng, mỗi chất một cột. Có bao nhiêu hàng? Có cần hàng điện tích không?
3. **Có bao nhiêu đáp án?** Giả sử hàng nào cũng nói được điều mới. Có bao nhiêu số tự do?
4. **Đi theo các nguyên tố.** Cho $g$ phân tử G và $m$ phân tử $\ce{KMnO4}$ đi vào. Chromium, carbon và nitơ mỗi thứ chỉ có trong một sản phẩm. Hãy viết số $\ce{K2Cr2O7}$, số $\ce{CO2}$ và số $\ce{KNO3}$ theo $g$. Rồi làm tiếp manganese, potassium, lưu huỳnh và hydrogen, theo thứ tự này.
5. **Khép lại.** Còn một hàng chưa dùng, hàng của oxygen. Nó cho $m$ theo $g$.
6. **Làm cho chúng nguyên.** $g$ nhỏ nhất nào cho cả chín số đều nguyên?
7. **Thử lại.** Đếm oxygen ở hai phía mũi tên, đếm từ các công thức chứ không từ các dòng bạn đã viết.

Nếu bốn bạn cùng làm, hãy để hai bạn làm các dòng và hai bạn làm phép thử, và đừng nói chuyện với nhau cho đến khi cả hai nhóm đều xong.

:::

::: figure fig:bal-long-table {fig=f1-03-long-table width=1}
Cả câu đố dưới dạng một cái bảng. Đỏ: hàng chỉ gặp một sản phẩm. Hãy bắt đầu từ đó.
:::

## So sánh

**Con quái vật.** Bốn nhân sáu nhóm $\ce{N2H4CO}$ là 24 nhóm, có 48 N, 96 H, 24 C và 24 O. Ba nhân sáu $\ce{CN}$ là 18 C và 18 N. Có $4 + 3 = 7$ Cr. Vậy G là $\ce{Cr7N66H96C42O24}$, một công thức có 235 nguyên tử.

**Các số tự do.** Có tám nguyên tố, không có điện tích nào, và chín chất. Trong @fig:bal-long-table, hàng nào trong tám hàng cũng nói được điều mới, nên hạng là 8, và $9 - 8 = 1$. Chỉ có một đáp án, nếu không kể các bội của nó.

**Các dòng.** Chúng vẫn là các bước của @sec:row-by-row, chỉ khác là nói bằng lời:

| Nguyên tố | Nó nói gì | Số |
| --- | --- | --- |
| Cr | một nửa số nguyên tử chromium | $\ce{K2Cr2O7}$: $3{,}5g$ |
| C | toàn bộ carbon | $\ce{CO2}$: $42g$ |
| N | toàn bộ nitơ | $\ce{KNO3}$: $66g$ |
| Mn | toàn bộ manganese | $\ce{MnSO4}$: $m$ |
| K | $m = 2 \times 3{,}5g + 66g + 2k$ | $\ce{K2SO4}$: $k = \tfrac12(m - 73g)$ |
| S | $m + k$ | $\ce{H2SO4}$: $s = \tfrac12(3m - 73g)$ |
| H | $\tfrac12(96g + 2s)$ | $\ce{H2O}$: $48g + s$ |

::: derivation der:bal-long (Hàng cuối cùng)
Oxygen đi vào là $24g + 4m + 4s$. Oxygen đi ra là $7 \times 3{,}5g + 4m + 2 \times 42g + 3 \times 66g + 4k + (48g + s)$. Hai bên đều có $4m$, nên nó giản ước. Các bội của $g$ ở bên phải là $24{,}5 + 84 + 198 + 48 = 354{,}5$, vậy
$$ 24g + 4s = \qty{354.5}{}g + 4k + s. $$
Hàng của lưu huỳnh nói $k = s - m$. Đưa vào rồi gom lại: $4m = 330{,}5g + s$. Bây giờ dùng $s = 1{,}5m - 36{,}5g$:
$$ \qty{2.5}{}m = 294g, \qquad m = \qty{117.6}{}g. $$
:::

**Các số nguyên.** $117{,}6$ là $588/5$, nên $g$ phải là bội của 5. $3{,}5g$ thì cần $g$ chẵn. Số nhỏ nhất thoả cả hai điều là 10. Số 10 từ đó mà ra. Với nó,

$$ \nu = (-10,\ -1176,\ -1399,\ 35,\ 1176,\ 420,\ 660,\ 223,\ 1879). $$ {#eq:bal-long}

**Phép thử.** @fig:bal-long-check cộng oxygen lại. Cả hai phía đều có 10 540 nguyên tử.

::: figure fig:bal-long-check {fig=f1-03-long-check width=1}
Các nguyên tử oxygen của phương trình dài, từng chất một. Hai thanh dài bằng nhau.
:::

Chúng tôi đã giải câu đố lần thứ hai bằng một chương trình làm các bước biến đổi hàng với phân số. Nó cho đúng chín số ấy.

::: lean der:bal-long
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng chín số nguyên cân bằng được cái bảng trong @fig:bal-long-table đúng khi chúng là một bội nguyên của chín số trong @eq:bal-long. Vậy không có bộ số nguyên nào nhỏ hơn làm được. Cái bảng được đưa vào nguyên như đã có. Việc ai đó đã đếm đúng các nguyên tử của G, và việc một phản ứng như thế có xảy ra, không thuộc phần chứng minh.
:::

Số bạn đoán cho $\ce{H2SO4}$ gần đúng đến đâu? Phần đông người ta nghĩ rằng các số trong một phương trình luôn nhỏ. Đúng là thế, chừng nào các công thức còn nhỏ.

## Đổi một thứ

- Giả sử bạn đếm nhầm con quái vật và được 95 H thay vì 96. Hãy làm lại các dòng với $47{,}5g$ cho hydrogen. Bạn được $m = 117{,}4g$, và với $g = 10$ các số lại nguyên: 1174 $\ce{KMnO4}$ và 1396 $\ce{H2SO4}$. Phép thử oxygen của bạn sẽ khớp hoàn toàn. Điều đó nói gì về một phép thử như thế?
- Bỏ $\ce{CO2}$ ra khỏi danh sách. Bây giờ có bao nhiêu số tự do? Hàng của carbon nói gì?
- Thêm $\ce{NO2}$ vào danh sách làm chất thứ mười. Có bao nhiêu số tự do, và ai phải lựa chọn?

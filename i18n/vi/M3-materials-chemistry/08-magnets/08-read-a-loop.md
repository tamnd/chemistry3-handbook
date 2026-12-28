---
title: "Bài thực hành với số liệu: đọc một vòng kín"
source: content/M3-materials-chemistry/08-magnets/08-read-a-loop.md
source_hash: d8ede1ca
translator: agent:vi-2026-12
reviewed_by: ""
---
Ba vòng kín đã mất tên. Mỗi vòng thuộc về một trong ba chi tiết: nam châm của một chiếc loa, dải nam châm ở cửa tủ lạnh, lõi của một máy biến áp. Bạn đếm ô vuông và trả lại tên cho chúng.

::: lab lab:dom-read-a-loop (Ba vòng kín không có tên) {kind=data data=M3/loops-model}
**Câu hỏi.** Ba con số của mỗi vòng là bao nhiêu, và nó thuộc về chi tiết nào?

**Số liệu.** Các vòng trong @fig:dom-lab-loop-p, @fig:dom-lab-loop-q và @fig:dom-lab-loop-r là mô hình. Chúng tôi chọn các con số và vẽ cả ba bằng một công thức, chưa ai đo chúng. Chiều cao là $\mu_0M$, tính bằng tesla. Hãy nhìn các thang chia trước khi bắt đầu.

::: figure fig:dom-lab-loop-p {fig=m3-08-lab-loop-p width=1}
Vòng P. Thang chia tính bằng ampe trên mét. Các con số tự nghĩ ra.
:::

::: figure fig:dom-lab-loop-q {fig=m3-08-lab-loop-q width=1}
Vòng Q. Thang chia tính bằng kilôampe trên mét. Các con số tự nghĩ ra.
:::

::: figure fig:dom-lab-loop-r {fig=m3-08-lab-loop-r width=1}
Vòng R. Trên giấy, nó có cùng cỡ với P và Q, nhưng một ô vuông thì có giá trị khác. Các con số tự nghĩ ra.
:::

**Hãy đoán trước.** Vòng nào tốn nhiều nhiệt nhất cho một vòng đi? Vòng nào tốn ít nhất? Hãy ghi ra chúng hơn kém nhau bao nhiêu lần.

1. Đọc độ từ dư của mỗi vòng: chiều cao ở chỗ nhánh trên cắt vạch $H=0$.
2. Đọc lực kháng từ: bề rộng ở chỗ đường cong cắt vạch $\mu_0M=0$.
3. Một ô vuông bằng bao nhiêu J/m³? Nhân bề rộng của nó, tính bằng A/m, với chiều cao tính bằng tesla.
4. Đếm số ô vuông bên trong mỗi vòng. Đếm nửa trên rồi nhân đôi. Ô nào bị cắt thì tính là nửa ô. Tính nhiệt của một vòng đi.
5. Dùng @eq:dom-limit để tính tích năng lượng lớn nhất mà mỗi độ từ dư cho phép. Những vòng nào đủ rộng để đạt tới nó?
6. Giao cho mỗi vòng chi tiết của nó. Với mỗi lựa chọn, hãy nói con số nào đã quyết định.

| Vòng | $B_\mathrm{r}$, T | $H_\mathrm{c}$, kA/m | một ô vuông, J/m³ | số ô | nhiệt của một vòng, J/m³ | chi tiết |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| P | | | | | | |
| Q | | | | | | |
| R | | | | | | |
:::

## So sánh {#sec:dom-loops-compare}

| Vòng | $B_\mathrm{r}$, T | $H_\mathrm{c}$, kA/m | một ô vuông, J/m³ | số ô | nhiệt của một vòng, J/m³ | chi tiết |
| :-- | --: | --: | --: | --: | --: | :-- |
| P | 0,79 | 0,015 | 5 | 20 | 102 | lõi máy biến áp |
| Q | 1,25 | 900 | 100 000 | 45 | 4 500 000 | nam châm của loa |
| R | 0,42 | 240 | 20 000 | 20 | 403 000 | dải ở cửa tủ lạnh |

*Cái bẫy.* Trên giấy, P và R có diện tích gần như nhau, mỗi vòng 20 ô. Thật ra một vòng của R tốn gấp bốn nghìn lần một vòng của P. Một vòng kín không có thang chia thì không nói gì cả.

*Cách đếm.* Đếm bằng tay thì sai một hoặc hai ô, tức là năm đến mười phần trăm. Với những vòng này còn có một cách chính xác. Công thức của chúng cho diện tích đúng bằng $4J_\mathrm{s}H_\mathrm{c}$, với $J_\mathrm{s}$ là chiều cao mà đường cong tiến gần tới. Với Q, đó là $4 \times 1{,}25 \times 900\,000 = 4{,}5$ MJ/m³. Chương trình của chúng tôi cũng cộng các dải mỏng lại và được cùng kết quả đến ba chữ số.

*Chiếc hộp.* Q cho phép 311 kJ/m³, muốn thế cần 497 kA/m, và nó có 900. R cho phép 35 kJ/m³, cần 167 kA/m, và nó có 240. Cả hai đạt được chiếc hộp của mình. P thì cần hơn 300 kA/m mà chỉ có 0,015.

*Các chi tiết.* Nhiệt quyết định với P: đó là vòng duy nhất mà một cái lõi đi quanh được năm mươi lần trong một giây. Tích năng lượng quyết định với Q, vì trong loa có ít chỗ. Với cửa tủ lạnh thì không có gì phải nhỏ. Ở đó giá tiền quyết định, và không vòng kín nào cho thấy giá tiền. R cũng dùng được cho một chiếc loa lớn.

*Điều mà một vòng kín không nói được.* Nó được vẽ ở một nhiệt độ. Nam châm có chịu được một ngày nóng hay một ngày ẩm hay không thì tờ giấy không ghi.

---
title: Tóm tắt
source: content/F3-measurement-and-statistics-for-chemists/11-many-laboratories/summary.md
source_hash: 12a3d26e
translator: agent:vi-2026-12
reviewed_by: ""
---

Mười một phòng tốt đã cho mười một câu trả lời về một loại bột. @fig:man-summary-map có ba điều bạn làm được trước chuyện đó.

::: figure fig:man-summary-map {fig=f3-11-summary-map width=1}
Cả chương trong ba hình. (a) Tách độ phân tán của một thí nghiệm liên phòng thành phần trong từng phòng và phần giữa các phòng. (b) Từ lượng chất, đoán trước các phòng sẽ lệch nhau bao xa. (c) Thử một phòng bằng một mẫu có giá trị đã biết từ nơi khác. Hình (a) và (b): dữ liệu của [@phillips2016] và [@barber2020].
:::

- *Hai phần.* Trong một thí nghiệm liên phòng, mỗi kết quả có sai số của nhà và sai số của lần lặp lại, và bình phương của chúng cộng lại (@def:man-trial, @der:man-two-parts). Với iodine, phần giữa các phòng lớn hơn hẳn.
- *Các lần lặp lại không thấy được nhà.* Một $s$ nhỏ trong một phòng nói rằng các bước đã được lặp lại rất đều. Sai số của nhà có trong mọi lần lặp lại.
- *Hai báo cáo.* Kết quả từ hai phòng có thể cách nhau $2{,}8\,s_\mathrm{R}$ mà chưa có gì sai cả (@der:man-limit). Với hai kết quả từ cùng một phòng thì đó là $2{,}8\,s_\mathrm{r}$.
- *Ít hơn thì khó hơn.* Theo quy tắc Horwitz, độ phân tán tăng gấp đôi mỗi lần lượng chất giảm 100 lần, bắt đầu từ 2 phần trăm cho một chất tinh khiết (@mod:man-horwitz). Đó là một phỏng đoán đầu tiên, và thí nghiệm sô cô la tốt hơn nó ba lần.
- *Một giá trị chung.* Trung vị không chạy theo một phòng nằm xa. Lá phiếu $1/u^2$ chỉ tốt nhất khi mỗi $u$ đều trung thực (@def:man-weighted-mean). Tỉ số Birge cho bạn biết khi nào các thanh sai số quá ngắn (@def:man-birge). Khi ấy hãy thêm một độ phân tán vào mọi thanh.
- *Một mẫu đã biết.* Mẫu chuẩn cho bạn thấy sai số của chính mình, điều mà không lần lặp lại nào cho thấy. Với giá trị của nó, bạn biết mình có giữ lời hứa không, còn điểm số thì nói lời hứa ấy có đủ tốt không.
- *Nhà hay phương pháp.* Trung bình của nhiều phòng làm nhỏ đi sai số của từng nhà. Sai số của phương pháp thì ở lại trong đó.

Còn câu hỏi ở đầu chương: bạn tin ai, L118 với ba kết quả rất hợp nhau, hay không tin ai, hay các phòng ở giữa? Với các lần lặp lại, bạn không quyết định được. Giá trị chứng nhận đã quyết định, và nó đến từ hai phương pháp có ít điểm chung.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó giữ được khi |
| ------------------------ | ------------ | ------------------------------ |
| $s_\mathrm{L}^2 = s_\mathrm{means}^2 - \frac{s_\mathrm{r}^2}{N}$ | @eq:man-between | mọi phòng lặp lại tốt gần như nhau, mỗi phòng $N$ kết quả |
| $s_\mathrm{R}^2 = s_\mathrm{L}^2 + s_\mathrm{r}^2$ | @eq:man-both | hai sai số không phụ thuộc vào nhau |
| $2{,}8\,s$ | @eq:man-limit | hai kết quả, sai số theo hình chuông, 95 trên 100 trường hợp |
| $u = \sqrt{s_\mathrm{L}^2 + \frac{s_\mathrm{r}^2}{N}}$ | @eq:man-one-report | phòng này làm việc như các phòng của thí nghiệm |
| $2^{\,1-0{,}5\log_{10} C}$ phần trăm | @eq:man-horwitz | một phỏng đoán đầu tiên cho thí nghiệm mà mọi phòng theo cùng một phương pháp |
| $\bar{x} = \frac{\sum w_ix_i}{\sum w_i},\ w_i = \frac{1}{u_i^2}$ | @eq:man-weighted-mean | mỗi $u_i$ đều trung thực, và không có sai số nào chung |
| $R_\mathrm{B} = \sqrt{\frac{\chi^2}{N-1}}$ | @eq:man-birge | luôn luôn; nó vào khoảng 1 khi các $u_i$ trung thực |
| $\lvert x-x_0\rvert \le 2\sqrt{u^2+u_0^2}$ | @eq:man-known-bottle | $u$ trung thực; ai hứa ít thì dễ đạt |
| $z = \frac{x-x_0}{\sigma}$ | @eq:man-score | $\sigma$ đã được định trước thí nghiệm |

Không công thức nào trong bảng thấy được một sai số mà mọi phòng cùng mắc.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $s_\mathrm{r}$ | độ lệch chuẩn lặp lại, độ phân tán trong một phòng; đơn vị của kết quả | @sec:inside-and-between |
| $s_\mathrm{L}$ | độ phân tán giữa các phòng, không kể phần của các lần lặp lại | @sec:inside-and-between |
| $s_\mathrm{R}$ | độ lệch chuẩn tái lập, cả hai phần gộp lại | @sec:inside-and-between |
| $s_\mathrm{means}$ | độ lệch chuẩn của các trung bình của các phòng | @sec:inside-and-between |
| $N$ | số kết quả của một phòng, hoặc số giá trị | @sec:inside-and-between |
| $C$ | phần khối lượng viết thành một số không có đơn vị | @sec:the-trumpet |
| $w_i$ | trọng số của giá trị $i$ | @sec:one-value-from-many |
| $\bar{x}$ | giá trị chung | @sec:one-value-from-many |
| $\chi^2$, $R_\mathrm{B}$ | khi bình phương và tỉ số Birge, không có đơn vị | @sec:one-value-from-many |
| $x_0$, $u_0$ | giá trị đã biết và độ không đảm bảo đo chuẩn của nó | @sec:a-sample-that-knows-itself |
| $z$, $\sigma$ | điểm số, không có đơn vị, và bề rộng được phép | @sec:a-sample-that-knows-itself |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày sau mới trả lời. Mục cần xem lại ghi trong ngoặc.

1. Vì sao độ phân tán của các trung bình chưa phải là độ phân tán giữa các phòng? (@sec:inside-and-between)
2. Hai báo cáo về cùng các viên thuốc cách nhau 18 mg/kg. Bạn cần con số nào trước khi nói rằng chúng trái nhau? (@sec:two-numbers-for-a-method)
3. Làm sao có được quy tắc Horwitz từ một con số và một câu? (@sec:the-trumpet)
4. Khi nào lá phiếu không bằng nhau là tốt nhất, và khi nào chúng là điều tệ nhất bạn có thể làm? (@sec:one-value-from-many)
5. Sáu giá trị có tỉ số Birge là 3,7. Bạn làm gì? (@sec:one-value-from-many)
6. Làm sao bạn biết một sai số là tại nhà hay tại phương pháp? (@sec:a-sample-that-knows-itself)

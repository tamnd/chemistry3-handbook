---
title: Tóm tắt
source: content/P3-chemical-thermodynamics/01-what-a-thermometer-tells/summary.md
source_hash: 912391f0
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba đồ vật nằm trên bàn suốt một đêm, và bàn tay đặt cho chúng ba cái tên: lạnh, bình thường, ấm. Nhiệt kế cho chúng một con số. Cả hai đều nói thật. Bàn tay nói về dòng nhiệt đi ra khỏi chính nó, còn nhiệt kế nói về cái bằng nhau khi không còn nhiệt nào chảy nữa. @fig:zer-summary vẽ con đường đi từ chiếc bàn ấy đến phép thử ở cuối chương.

::: figure fig:zer-summary {fig=p3-01-summary-what-stays-equal width=1}
Các ý của chương, và ý này dẫn đến ý kia như thế nào.
:::

Những điều bạn nên mang theo:

- **Nhiệt độ bằng nhau chính là nghĩa của câu "không có gì chảy".** Hai vật tiếp xúc với nhau thôi thay đổi khi nhiệt độ của chúng bằng nhau. Lúc ấy năng lượng của chúng không bằng nhau.
- **Bàn tay đo một dòng nhiệt.** Ở cùng nhiệt độ, thép cho cảm giác lạnh hơn gỗ, vì nó lấy nhiệt khỏi da nhanh gấp 4,5 lần.
- **Vật thứ ba được phép nói thay cho hai vật.** Đó là định luật thứ không. Nó là điều ta biết từ kinh nghiệm chứ không phải từ logic, và nhiệt kế nào cũng đứng trên nó.
- **Mọi khí loãng đều đồng ý với nhau.** Các chất lỏng cho những thang khác nhau. Tỉ số của hai áp suất trong một bình kín, đi theo đường thẳng xuống đến mật độ bằng không, thì không phụ thuộc vào chất khí.
- **Trước hết hãy vẽ ranh giới.** Chất, nhiệt và công có thể đi qua nó. Không có ranh giới thì chữ "năng lượng" không có sổ để ghi.
- **Hai con số xác định trạng thái của một hệ đơn giản.** Ở đây ta nói về một hệ kín, chứa một chất khí hoặc một chất lỏng tinh khiết, ở trạng thái cân bằng. Phần còn lại đi theo.
- **Hàm trạng thái quên đường đi.** Thể tích, nhiệt độ và năng lượng có một giá trị ở mỗi trạng thái. Nhiệt và công thì không: chúng là những gì đã đi qua ranh giới trên một đường.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $T_\mathrm{touch} = (\beta_1T_1 + \beta_2T_2)/(\beta_1 + \beta_2)$ | @eq:zer-touch | cả hai vật đều dày, và nhiệt chưa đi đến mặt bên kia |
| $T = \qty{273.16}{K} \times \lim_{\rho \to 0}(p/p_3)$ | @eq:zer-gas-thermometer | thể tích không đổi, và mật độ tiến về không |
| $t/\mathrm{°C} = T/\mathrm{K} - 273{,}15$ | @eq:zer-celsius | luôn luôn, vì đó là một định nghĩa |
| $\Delta X = X_\text{cuối} - X_\text{đầu}$ | @eq:zer-delta | $X$ là hàm trạng thái; không bao giờ dùng cho nhiệt hay công |

Định luật thứ không là một định luật của tự nhiên. Thang kelvin là một lựa chọn của con người, sao cho các khí loãng tuân theo nó. Công thức cho chỗ chạm là một mô hình.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $T$, $t$ | nhiệt độ, K; cũng nhiệt độ ấy tính bằng °C | @sec:zer-three-scales |
| $\beta$ | hệ số chạm (hệ số thấm nhiệt), J/(m² s$^{1/2}$ K) | @sec:zer-hand |
| $p_3$ | áp suất trong bình ở điểm ba của nước, bar | @sec:zer-bulb |
| $\rho$ | mật độ của khí trong bình, mol/L | @sec:zer-bulb |
| $V_\mathrm{m}$ | thể tích của một mol, L/mol | @sec:zer-cut-in-half |
| $U$ | nội năng, J | @sec:the-path-forgets |
| $q$, $w$ | nhiệt đi vào hệ, công nhận vào hệ, J | @sec:the-path-forgets |

## Sáu câu hỏi cho ngày mai

1. Một chiếc chìa khoá và một cái nút bần nằm trong cùng một ngăn kéo suốt một tuần. Thứ nào lạnh hơn, và tay bạn nói gì? (@sec:when-two-bodies-stop)
2. Nếu định luật thứ không không đúng thì câu nào sẽ sai: "Chén trà này ở 60 °C" hay "Chén trà này màu nâu"? (@sec:when-two-bodies-stop)
3. Vì sao một thang làm bằng chất khí không cần nói tên chất khí, còn một thang làm bằng chất lỏng thì cần? (@sec:a-number-for-hot)
4. Bạn cần bao nhiêu con số cho trạng thái của 1 mol helium? Bạn sẽ đo hai đại lượng nào? (@sec:a-state-in-few-numbers)
5. Hãy kể hai đại lượng của một chén trà mà, dù đã vẽ ranh giới quanh nó, bạn vẫn không tìm ra được nếu không biết quá khứ của nó. (@sec:the-path-forgets)
6. Một chất khí đi một chuyến vòng. Lúc cuối, những đại lượng nào sau đây bằng không: $\Delta T$, $\Delta U$, $q$, $w$, $q + w$? (@sec:the-path-forgets)

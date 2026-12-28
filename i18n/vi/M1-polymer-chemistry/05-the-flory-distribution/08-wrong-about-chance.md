---
title: Nghĩ sai về ngẫu nhiên
source: content/M1-polymer-chemistry/05-the-flory-distribution/08-wrong-about-chance.md
source_hash: b27b461c
translator: agent:vi-2026-12
reviewed_by: ""
---

Về sự ngẫu nhiên nói chung thì có những nghiên cứu với người học, và Tập F3, Chương 4 nêu tên chúng. Về các mạch của một polymer, chúng tôi đã tìm và không thấy nghiên cứu nào. Các ý dưới đây đến từ lập luận của chương này.

## Hai ý nghĩ sai {#sec:flr-two-wrong-ideas}

::: misconception mis:flr-most-are-average (Phần lớn các mạch dài gần bằng trung bình)
*"Trung bình là 50 đơn vị. Vậy phần lớn các mạch có khoảng 50, vài mạch ngắn hơn và vài mạch dài hơn."*

Điều này đúng với một đám đông như chiều cao của học sinh trong một lớp. Ở đó có một ngọn đồi đứng quanh trung bình. Một đám đông Flory không có ngọn đồi nào như thế trong số mạch (@fig:flr-error-most-are-average). Ở 98 phần trăm, chỉ 8 trong 100 mạch có từ 45 đến 55 đơn vị. Mười tám trong 100 mạch có mười đơn vị trở xuống. Trung bình là chỗ mà đám đông ngắn và vài mạch dài giữ thăng bằng với nhau (@sec:flr-every-length).

*Nói đúng hơn:* một trung bình cho bạn biết tổng chia cho số lượng. Nó không cho bạn biết cái gì là thường gặp.
:::

::: figure fig:flr-error-most-are-average {fig=m1-05-error-most-are-average width=1}
Hai đám đông có cùng trung bình 50 đơn vị. Bên trái: bức tranh sai, một ngọn đồi quanh trung bình. Bên phải: phân bố Flory với 98 phần trăm. Kết quả tính.
:::

::: misconception mis:flr-chance-means-anything (Đã là ngẫu nhiên thì không nói trước được gì)
*"Các mạch hình thành ngẫu nhiên. Vậy mỗi mẻ ra một kiểu, và không ai nói được ra kiểu nào."*

Với *một* mạch thì đúng. Với một đám đông thì ngược lại. Càng có nhiều mạch thì các phần càng ít xê dịch (@fig:flr-error-chance-means-any). Độ phân tán của một phép đếm $n$ mạch là khoảng $\sqrt n$, và đặt bên cạnh $n$ thì nó trở nên nhỏ (@sec:flr-many-are-calm). Một mẻ ra khác đi là mẻ đã có một $p$ khác, và đó không phải là chuyện ngẫu nhiên.

*Nói đúng hơn:* ngẫu nhiên quyết định về từng mạch, còn định luật quyết định về đám đông.
:::

::: figure fig:flr-error-chance-means-any {fig=m1-05-error-chance-means-any width=1}
Phần các mạch có từ một đến hai mươi đơn vị khi bốc thăm 30, 1000 và 100 000 mạch, với định luật là đường cong. Mô phỏng cho 90 phần trăm.
:::

## Ba cái bẫy nhỏ hơn {#sec:flr-smaller-traps}

- **Hai đỉnh.** Trên một trục đơn vị, khối lượng có đỉnh ở $X_\mathrm{n}$. Trên trục logarit của một cột gel, đỉnh ở $2X_\mathrm{n}$. Hãy nhìn cái trục trước.
- **Đ là một tỉ số.** Độ đa phân tán bằng 2 không nói gì về độ dài. Một đám đông có trung bình 10 đơn vị và một đám đông có 1000 đều có nó.
- **Số 1 không phải là số không.** Một mẫu có mọi mạch bằng nhau thì có $\text{Đ} = 1$ chứ không phải 0.

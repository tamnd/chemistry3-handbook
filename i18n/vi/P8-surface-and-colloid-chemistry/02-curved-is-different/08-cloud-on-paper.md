---
title: Một đám mây trên giấy
source: content/P8-surface-and-colloid-chemistry/02-curved-is-different/08-cloud-on-paper.md
source_hash: 9673ca31
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi đã tự tính hết cái bảng, nhưng chưa có bạn đọc nào làm bài thực hành này giúp chúng tôi.

## Câu hỏi {#sec:crv-cloud-on-paper}

Ngọn đồi ở @fig:crv-hill-of-a-drop do một chương trình vẽ. Bây giờ bạn tự vẽ nó, hai lần. Ngọn đồi thay đổi bao nhiêu khi hơi đi từ $x = 2$ đến $x = 4$? Hãy ghi một lời đoán trước khi bắt đầu: ngọn đồi ở $x = 2$ cao gấp ______ lần ngọn đồi ở $x = 4$.

::: lab lab:crv-cloud-on-paper (Một đám mây trên giấy) {kind=activity materials=none}

Bạn cần bút chì, thước kẻ và giấy kẻ ô. Bài này mất khoảng 40 phút, và không có gì trong đó làm bạn bị thương.

Bảng này dành cho hơi ở @ex:crv-cloud, ở 20 °C. Cột thứ hai là cái giá của bề mặt, $4\pi r^2\gamma$, tính bằng $kT$. Cột thứ ba là số phân tử $N$ trong giọt.

| $r$, nm | bề mặt, $kT$ | $N$ | $\Delta G$ ở $x = 2$ | $\Delta G$ ở $x = 4$ |
| -------- | -------- | -------- | -------- | -------- |
| 0,25 | 14,1 | 2,2 | | |
| 0,50 | 56,5 | 17,5 | | |
| 0,75 | 127,0 | 59,0 | | |
| 1,00 | 225,8 | 139,8 | | |
| 1,25 | 352,9 | 273,0 | | |
| 1,50 | 508,1 | 471,7 | | |
| 1,75 | 691,6 | 749,1 | | |
| 2,00 | 903,3 | 1118,1 | | |
| 2,50 | 1411,5 | 2183,8 | | |

1. Mỗi phân tử được $kT\ln x$. Vậy $\Delta G/kT = \text{bề mặt} - N\ln x$, với $\ln2 = 0{,}693$ và $\ln4 = 1{,}386$. Hãy điền hai cột trống.
2. Vẽ cả hai đồ thị trên một tờ giấy, từ $r = 0$ đến 2,5 nm và từ −300 đến +200 $kT$. Bỏ những điểm rơi ra ngoài tờ giấy.
3. Đọc đỉnh của mỗi đồ thị: bán kính và độ cao của nó.
4. Đọc bán kính mà ở đó mỗi đồ thị trở về 0. Chia số ấy cho bán kính của đỉnh.
5. So sánh hai đỉnh của bạn với @eq:crv-critical-radius và @eq:crv-barrier.

:::

## So sánh

Bạn phải tìm được các giá trị này.

| $r$, nm | $x = 2$ | $x = 4$ |
| -------- | -------- | -------- |
| 0,25 | 12,6 | 11,1 |
| 0,50 | 44,3 | 32,2 |
| 0,75 | 86,2 | 45,3 |
| 1,00 | 129 | 32,1 |
| 1,25 | 164 | −25,6 |
| 1,50 | 181 | −146 |
| 1,75 | 172 | −347 |
| 2,00 | 128 | −647 |
| 2,50 | −102 | −1616 |

Table: Các phép tính của bài thực hành, tính bằng $kT$.

Hai đỉnh nằm ở 1,55 nm với $182\,kT$ và ở 0,78 nm với $45\,kT$. Ngọn đồi ở $x = 2$ cao gấp bốn lần, vì $\ln4$ gấp đôi $\ln2$ và chiều cao tỉ lệ với $1/(\ln x)^2$.

Còn câu hỏi ở bước 4? Cả hai đường trở về 0 ở bán kính bằng 1,5 lần bán kính của đỉnh. Điều này đúng với mọi $x$. Bạn có thể chứng tỏ nó từ @eq:crv-hill: tổng bằng 0 khi $4\pi r^2\gamma = \tfrac43\pi r^3\,RT\ln x/V_\mathrm{m}$, và từ đó $r = 3\gamma V_\mathrm{m}/(RT\ln x)$, tức là $\tfrac32 r^*$.

Hãy nhìn tờ giấy của bạn lần cuối. Giữa đỉnh và chỗ bằng 0, giọt vẫn còn tốn nhiều hơn là không có gì, thế mà nó lớn lên. Nó đã để đoạn tệ nhất lại phía sau. Nó không hỏi mình từ đâu đến, chỉ hỏi phía nào là xuống dốc.

---
title: Tóm tắt
source: content/M1-polymer-chemistry/05-the-flory-distribution/summary.md
source_hash: 2fe759e8
translator: agent:vi-2026-12
reviewed_by: ""
---

Một câu hỏi ở mỗi đơn vị, *đi tiếp hay dừng*, và cả đám đông từ đó mà ra. @fig:flr-summary-one-probability đặt đám đông ấy vào một bức tranh.

::: figure fig:flr-summary-one-probability {fig=m1-05-summary-one-probability width=1}
Từ một khả năng đến một đám đông: câu hỏi ở mỗi đơn vị, hai đường cong và hai trung bình. Tính cho 95 phần trăm.
:::

1. Một hàng chữ số được cắt sau mỗi số 9 là một mẫu các mạch có $p = 0{,}9$ (@sec:flr-chain-from-digits).
2. Một mạch $x$ đơn vị cần $x - 1$ liên kết nối và một điểm kết thúc. Nhân các khả năng của chúng, và bạn có phần của nó (@der:flr-chance-of-x).
3. Phần của các mạch giảm ngay từ đơn vị đầu tiên. Độ dài hay gặp nhất là một đơn vị, ở mọi độ chuyển hoá.
4. Trên một thang logarit, các phần nằm trên một đường thẳng, và độ dốc của nó cho $p$, @eq:flr-log-line.
5. Phần của khối lượng là phần của các mạch nhân với độ dài, chia cho trung bình (@der:flr-mass-share).
6. Nhiều khối lượng nhất nằm ở các mạch gần trung bình số (@law:flr-top-of-the-mass).
7. Một phần ba số mạch dài hơn trung bình, và chúng giữ ba phần tư khối lượng.
8. Trung bình khối là độ dài trung bình của mạch chứa một đơn vị được đánh dấu (@der:flr-dispersity).
9. Độ đa phân tán là $1 + p$, và với mọi mẫu dài thì đó gần bằng 2.
10. Đ lớn hơn 2 nói rằng không có một khả năng chung cho mọi mạch. Nó không nói vì sao.
11. Đ nhỏ hơn 2 nói rằng có gì đó đã lấy đi một phần của sự ngẫu nhiên.
12. Việc trao đổi các mẩu dẫn trở về định luật. Trung bình số ở nguyên, và trung bình khối đi về khoảng hai lần trung bình số.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $N_x = p^{x-1}(1-p)$ | @eq:flr-number | một khả năng $p$ cho mọi đầu, không có vòng, mỗi đơn vị có hai đầu |
| $N_{>x} = p^x$ | @eq:flr-longer | như trên |
| $w_x = x\,p^{x-1}(1-p)^2$ | @eq:flr-mass | mọi đơn vị có cùng khối lượng |
| $X_\mathrm{n} = 1/(1-p)$ | @eq:flr-side | như trên |
| $X_\mathrm{w} = (1+p)/(1-p)$ | @eq:flr-mass-average | như trên |
| $\text{Đ} = 1 + p$ | @eq:flr-dispersity | như trên |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị đo | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $p$ | khả năng để một đơn vị có liên kết nối sang đơn vị tiếp theo; độ chuyển hoá | @sec:flr-chain-from-digits |
| $x$ | số đơn vị trong một mạch | @sec:flr-links-and-one-end |
| $N_x$ | phần các mạch có $x$ đơn vị | @der:flr-chance-of-x |
| $N_{>x}$ | phần các mạch có hơn $x$ đơn vị | @sec:flr-links-and-one-end |
| $w_x$ | phần khối lượng nằm trong các mạch $x$ đơn vị | @der:flr-mass-share |
| $X_\mathrm{n}$, $X_\mathrm{w}$ | trung bình số và trung bình khối của số đơn vị trong một mạch | @sec:flr-stand-on-a-unit |
| $\text{Đ}$ | độ đa phân tán, $X_\mathrm{w}/X_\mathrm{n}$ | @der:flr-dispersity |
| $S$ | cạnh của ô vuông các tổng | @der:flr-sum-as-a-square |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| 98 phần trăm: các mạch dài hơn trung bình 50 đơn vị | 36 phần trăm |
| 98 phần trăm: phần khối lượng của chúng | 73 phần trăm |
| 98 phần trăm: monomer còn lại | 2 trong 100 phân tử, 0,04 phần trăm khối lượng |
| Đ của một đám đông Flory dài | 2 |
| Đ của polyethylene SRM 1475 | 2,90 |
| một trang 1000 chữ số | khoảng 100 mạch, trung bình 10 và 19 đơn vị |

## Gấp sách lại

1. Hãy dùng những đồng xu để giải thích cho một người bạn vì sao một mạch có độ dài của nó.
2. Vẽ phần của các mạch và phần của khối lượng, cái này trên cái kia. Chúng bắt đầu ở đâu, và đỉnh của chúng ở đâu?
3. Vì sao bạn rơi vào một mạch dài khi đánh dấu một đơn vị?
4. Một mẫu có Đ = 1,2. Hãy nêu hai cách có thể đã làm ra nó, và một cách thì không thể.
5. Giả thiết nào đứng sau cả chương này, và một phép đo sẽ cho thấy nó sai bằng cách nào?

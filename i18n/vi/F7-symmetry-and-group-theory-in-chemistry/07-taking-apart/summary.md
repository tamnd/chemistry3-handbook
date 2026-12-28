---
title: Tóm tắt
source: content/F7-symmetry-and-group-theory-in-chemistry/07-taking-apart/summary.md
source_hash: 3a0a1bd8
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên một mẩu giấy có mười con số và không một chữ nào. Bây giờ nó nói rằng một phân tử dao động theo sáu cách, và các cách ấy thuộc những hàng nào. Dụng cụ là cái bóng của một mũi tên. @fig:apt-summary thu cả con đường vào một trang.

::: figure fig:apt-summary {fig=f7-07-summary-take-apart width=1}
Từ một dãy đặc biểu đến các phần của nó, cùng hai phép thử đi kèm.
:::

1. *Trung bình của các đặc biểu đếm những hình mẫu mà không phép nào làm thay đổi* (@der:apt-count-of-ones). Điều này đã được chứng minh cho mọi nhóm có số phép hữu hạn.
2. *Công thức khai triển biểu diễn đo cái bóng của một bộ trên một hàng* (@prop:apt-reduction). Nó làm riêng được cho từng hàng, vì các hàng vuông góc với nhau.
3. *Kết quả là số nguyên và không bao giờ âm* (@prop:apt-whole-numbers). Một phân số chứng minh rằng có chỗ nhầm, và độ lớn của nó chỉ ra lớp bị nhầm (@eq:apt-shift). Số nguyên thì không chứng minh rằng dãy số đã đúng (@pit:apt-whole-and-wrong).
4. *Các đặc biểu của một tích là tích của các đặc biểu* (@def:apt-row-times-row). Hàng thứ nhất chỉ có mặt trong tích của hai hàng khi hai hàng ấy là một (@prop:apt-only-with-itself). Cả Chương 9 dựa vào câu này.
5. *Bảng lớn lập được từ bảng nhỏ.* Hai ô có cùng một bảng các phép thì dùng chung các số (@sec:apt-same-numbers), và thêm một dấu nữa thì số hàng tăng gấp đôi (@sec:apt-double).
6. *Số thứ khác nhau bằng trung bình số hình vẽ mà một phép quay để yên* (@der:apt-count-the-forms). Nhờ nó, bạn đã đếm được các dạng của một phức chất bát diện.

Bây giờ, có một dãy đặc biểu trong tay thì bạn làm gì? Bạn tách nó ra. Nhưng dãy số cho các dao động từ đâu mà có, và việc cả phân tử bay đi hay lộn vòng đã đi đâu mất? Chương 8 đếm những thứ ấy.

## Các công thức

| Công thức | Dùng để làm gì | Khi nào không dùng được |
| ---------------- | ------------------------ | ------------------------ |
| $n = \frac1h\sum_R \chi(R)$ | có bao nhiêu hình mẫu giữ nguyên | luôn dùng được, với nhóm có số phép hữu hạn |
| $n_i = \frac1h\sum_R \chi(R)\,\chi_i(R)$ | trong một bộ có mấy lần một hàng | khi một lớp chỉ được đếm một lần; với hàng có số phức, một thừa số phải thay bằng số phức liên hợp của nó |
| $k\,\delta\,\chi_i/h$ | dấu vết của một con số sai trong các kết quả | khi hai con số cùng sai một lúc |
| $\chi(R)\,\chi'(R)$ | đặc biểu của mọi tích của hai thứ | với các tích của một thứ với *chính nó*: có những tích trùng nhau |
| số thứ $= \frac1h\sum_R$ (số hình vẽ mà $R$ để yên) | đếm các hình đã tô màu và các đồng phân | khi một màu được phép đổi thành màu khác |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $n_i$ | số lần hàng $i$ có mặt trong một bộ | @sec:apt-shadow |
| $\delta$ | chỗ lệch của một con số trong dãy | @sec:apt-which-class |
| $k$ | một lớp có bao nhiêu phép | @sec:apt-which-class |
| $\mathrm{E}\times\mathrm{E}$ | các tích của hai thứ thuộc $\mathrm{E}$ | @sec:apt-two-things |
| $\mathrm{O}$, $\mathrm{O_h}$ | 24 phép quay của hình bát diện, và toàn bộ 48 phép của nó | @sec:apt-octahedron |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và trả lời các câu này sau một ngày. Trong ngoặc là mục để xem lại.

1. Trung bình của các đặc biểu đếm cái gì, và vì sao nó phải là số nguyên? (@sec:apt-ones)
2. Vì sao tổng cho một hàng không cần để ý đến các hàng khác? (@sec:apt-shadow)
3. Bạn tìm được 2,33. Có lẽ bạn đã quên điều gì? (@sec:apt-three-errors)
4. Khi nào hàng thứ nhất có mặt trong tích của hai hàng? (@sec:apt-first-row)
5. Làm sao có mười hàng từ năm hàng? (@sec:apt-square)
6. Làm sao đếm các dạng của một phức chất mà không vẽ hết chúng? (@sec:apt-counting)

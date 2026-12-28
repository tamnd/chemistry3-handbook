---
title: Một trang số đếm
source: content/B3-molecular-biology-for-chemists/01-the-transforming-principle/07-a-page-of-counts.md
source_hash: fb644500
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một cây bút chì và một máy tính bỏ túi có phím luỹ thừa.

## Câu hỏi {#sec:tfp-counts-question}

Trên một trang sổ có sáu số đếm phóng xạ, ghi vào những ngày khác nhau. Nếu đọc vội, trang ấy nói rằng gần như toàn bộ DNA đã mất. Có đúng thế không? Tôi đoán rằng ______ phần trăm phosphorus đã rời khỏi tế bào.

::: lab lab:tfp-two-labels (Một trang số đếm) {kind=data data=B3/two-labels}

**Các số đếm này do chúng tôi đặt ra.** Chúng theo hai tỉ lệ mà phần tóm tắt năm 1952 đưa ra, cộng với sự phân rã của nhãn và độ phân tán của máy đếm. Chúng tôi chưa đọc các bảng của bài báo.

Những phage mang một trong hai nhãn đã đậu trên tế bào, và một cái máy xay đã kéo ra những gì kéo được. "Tất cả" là số đếm của mọi thứ vào ngày 0. Phần nước và phần tế bào được đếm sau, vì máy đếm đang bận.

| Nhãn | Cốc | Ngày | Số đếm trong một phút |
| ----- | ----- | ---: | ---: |
| ³⁵S | tất cả | 0 | 39 960 |
| ³⁵S | nước | 28 | 23 880 |
| ³⁵S | tế bào | 42 | 7150 |
| ³²P | tất cả | 0 | 39 990 |
| ³²P | nước | 28 | 1520 |
| ³²P | tế bào | 42 | 4530 |

Chu kì bán rã là 87,37 ngày với ³⁵S và 14,27 ngày với ³²P.

**Việc của bạn.**

1. **Tổng ngây thơ.** Với phosphorus, hãy cộng nước và tế bào mà không hiệu chỉnh gì. So với "tất cả", có vẻ thiếu bao nhiêu phần?
2. **Các hệ số.** Hãy tính $2^{t/T}$ cho mỗi nhãn sau 28 ngày và sau 42 ngày. Đó là bốn hệ số đưa một số đếm trở về ngày 0.
3. **Trở về ngày 0.** Hãy hiệu chỉnh bốn số đếm muộn.
4. **Sổ sách có khớp không?** Với mỗi nhãn, hãy cộng lại nước và tế bào, rồi so với "tất cả".
5. **Các tỉ lệ.** Bao nhiêu phần của mỗi nhãn đã rời khỏi tế bào?
6. **Độ phân tán.** Một số đếm $N$ có độ phân tán khoảng $\sqrt{N}$. Với số đếm 1520, đó là bao nhiêu phần trăm? Trong sáu số đếm, số nào kém chắc chắn nhất?
:::

## Hãy so sánh {#sec:tfp-counts-compare}

::: figure fig:tfp-data-label-table {fig=b3-01-data-label-table width=1}
Sáu số đếm. Phần nhạt của mỗi cột là phần mà sự phân rã đã lấy đi, và tính cả phần ấy thì cột là số đếm của ngày 0.
:::

*Bước 1.* Tìm thấy 6050 trên 39 990, và có vẻ thiếu 85 phần trăm.

*Bước 2.* Với lưu huỳnh là 1,249 và 1,395. Với phosphorus là 3,896 và 7,691.

*Bước 3.* Lưu huỳnh: 29 820 trong nước và 9980 ở tế bào. Phosphorus: 5920 trong nước và 34 840 ở tế bào.

*Bước 4.* Lưu huỳnh: 39 800 so với 39 960. Phosphorus: 40 760 so với 39 990. Cả hai khớp nhau, lệch không quá 2 phần trăm. Sổ sách khớp, và chẳng có gì bị mất.

*Bước 5.* Với lưu huỳnh là 75 phần trăm, với phosphorus là 15 phần trăm. Đó là hai con số của phần tóm tắt. Trang này được làm ra từ chúng, và bạn vừa tìm lại được chúng.

*Bước 6.* $\sqrt{1520} = 39$, tức là 2,6 phần trăm. Đó là số kém chắc chắn nhất trong sáu số đếm.

Giữa "DNA đã mất" và "DNA ở trong tế bào" chỉ có một hệ số 7,7. Không nguyên tử nào của DNA đã rời khỏi cốc.

## Các con số này không làm được gì {#sec:tfp-counts-limits}

Chúng không cho bạn biết thêm điều gì mới về phage, vì chúng tôi đã đặt ra chúng. Chúng luyện cho bạn một bước: *không so sánh nhãn nào khi chưa đưa nó về cùng một ngày.* Một trang thật còn có số đếm của một cái cốc rỗng, vì máy đếm nào cũng nghe thấy chút gì đó từ căn phòng. Và sổ sách thật thì khớp kém hơn.

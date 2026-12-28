---
title: Ai đứng ở đâu?
source: content/B2-metabolism-and-bioenergetics/10-the-respiratory-chain/07-who-stands-where.md
source_hash: 8aa3ad81
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn làm việc mà người ta đã làm với chuỗi thật. Bạn nhận một cái bảng có sáu chất mang. Chúng không có tên, chỉ có chữ cái, và ai đó đã xáo chúng lên. Bạn có tìm ra cái dãy không?

::: lab lab:rsp-who-stands-where (Ai đứng ở đâu?) {kind=data data=half-reactions,B2/invented-pulse}

Cái bảng này *do chúng tôi đặt ra cho trang này*. Một chương trình nhỏ làm ra nó, và phần ghi chú mô tả chương trình ấy. Nó có sáu chất mang trong một dãy, và mỗi con số có sai số khoảng một phần trăm, như ở một dụng cụ đo cẩn thận. Các con số là phần *đã đầy*, tính bằng phần trăm.

| Chất mang | Không có oxygen | Ngay sau khi có một ít oxygen | Muộn hơn một chút | Chạy đều với nhiều oxygen |
| :-: | ---: | ---: | ---: | ---: |
| A | 98 | 97 | 84 | 56 |
| B | 98 | 70 | 50 | 36 |
| C | 98 | 95 | 74 | 47 |
| D | 98 | 99 | 91 | 70 |
| E | 99 | 30 | 21 | 14 |
| F | 99 | 94 | 76 | 46 |

1. *Đoán.* Chất mang nào đứng cạnh oxygen? Cột nào cho bạn biết điều đó chỉ bằng một cái liếc mắt?
2. *Cột thứ nhất.* Vì sao tất cả đều ở 98 hoặc 99? Các chỗ khác nhau trong cột này có đáng giá gì không?
3. *Từ xung.* Dùng cột 2 và 3. Chất nào giảm trước, chất nào kế tiếp? Viết ra một dãy.
4. *Từ lúc chạy đều.* Chỉ dùng cột 4. Viết ra một dãy thứ hai.
5. *Chất nào không xếp được thứ tự?* Có một cặp đổi chỗ cho nhau khi bạn đi từ cột này sang cột kế tiếp. Cặp nào? Với cặp ấy, sai số một phần trăm có nghĩa là gì?
6. *Tính bằng vôn.* Trong lúc chạy đều, thế thực của E cách $E^{\circ\prime}$ của chính nó bao xa, và của D thì bao xa? Dùng @eq:rsp-share, lấy một electron và 37 °C.
7. *Tên.* Từ bảng này, bạn có nói được chữ cái nào là cytochrome *c* không? Bạn còn cần gì nữa? Bộ dữ liệu `half-reactions` có các thế. Chúng có giúp được không?

:::

::: figure fig:rsp-lab-shares {fig=b2-10-lab-shares width=1}
Một đồ thị trống cho cái bảng. Hãy vẽ cho mỗi chất mang một đường qua bốn trạng thái.
:::

## So sánh {#sec:rsp-who-compare}

**Lời đoán.** E tụt ngay từ 99 xuống 30, khi các chất khác hầu như chưa nhận ra điều gì. Nó đứng cạnh oxygen.

**Cột thứ nhất.** Không có oxygen thì không electron nào ra được, nên tất cả đều đầy. Các chỗ khác nhau là sai số của dụng cụ. Ai đọc ra một thứ tự từ 98 và 99 là đang đọc tiếng ồn.

**Xung.** Ngay sau khi có oxygen, E đã mất 69 điểm và B mất 28. C và F mất 3 và 5, A mất một, và D không mất gì. Muộn hơn một chút thì dãy là E, B, rồi C và F, rồi A, rồi D. Tính từ nhiên liệu đến oxygen: D, A, (F và C), B, E.

**Lúc chạy đều.** 70, 56, 47 và 46, 36, 14. Vẫn là dãy ấy: D, A, (C và F), B, E. Hai cách, một câu trả lời!

**Cái cặp ấy.** Ở cột 2, C có 95 và F có 94. Ở cột 3 là 74 và 76, và ở cột 4 là 47 và 46. Chất đứng trước cứ đổi hoài, và khoảng cách không bao giờ lớn hơn hai lần sai số. *Cái bảng này không xếp thứ tự cho chúng được.* Trong chương trình, hai chất này trao electron qua lại cho nhau nhanh hơn nhiều so với lúc chúng nhận electron mới. Vì vậy phần đã đầy của chúng luôn gần như nhau. Để xếp thứ tự cho chúng, bạn cần thứ khác: thế của chúng, hoặc một cái nhìn vào bên trong cỗ máy.

**Tính bằng vôn.** Với E, $14/86 = 0{,}163$, và $-61{,}5 \times \log_{10} 0{,}163 = +48$ mV. Với D, $70/30 = 2{,}33$ cho −23 mV. Vậy xét con số thì E đứng *cao hơn* $E^{\circ\prime}$ của chính nó 48 mV, và D thấp hơn 23 mV. Điều này chưa nói ai đứng cao hơn trên cái thang. Muốn biết, ta phải biết từng $E^{\circ\prime}$.

**Tên.** Không. Một chữ cái trong bảng không có màu. Nếu có phổ của từng chất mang, bạn sẽ nói được ai là cytochrome *c*. Nếu có thêm thế của nó, bạn sẽ đặt được nó lên cái thang. Bộ dữ liệu có một thế cho cytochrome *c*, nhưng bảng này không có thế nào để so sánh. *Biết thứ tự chưa phải là biết danh tính.*

**Bài này cho thấy gì và không cho thấy gì.** Bạn đã đọc được một dãy từ các phần đã đầy, bằng hai cách không phụ thuộc vào nhau. Nhưng cái dãy là do chúng tôi đặt vào, và đó là một dãy đơn giản, mỗi chất mang một electron và mỗi loại một bản. Trong một chuỗi thật, Q có mặt với số lượng lớn, và bốn bản của một chất mang có thể đứng cạnh một bản của chất khác. Khi ấy, chất mang có nhiều bản thay đổi chậm, dù nó đứng gần oxygen. Bạn sẽ phải đếm electron chứ không đếm phần trăm.

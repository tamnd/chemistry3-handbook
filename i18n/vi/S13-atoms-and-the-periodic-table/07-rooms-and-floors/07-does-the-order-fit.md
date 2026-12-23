---
title: Thứ tự có khớp với các giá không?
source: content/S13-atoms-and-the-periodic-table/07-rooms-and-floors/07-does-the-order-fit.md
source_hash: d5ebcee9
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây, giấy kẻ ô vuông và một cây bút chì. Chưa có người nào làm thử.

## Câu hỏi

Danh sách của @mod:roo-order đến từ ánh sáng đo được. Các giá thứ nhất của Chương 6 đến từ những phép đo khác. Nếu cả hai đều đúng, chúng phải khớp nhau. Mỗi khi một phân lớp mới bắt đầu, electron mới được giữ kém chặt hơn, nên nó phải rẻ hơn electron đứng trước. Lần nào cũng vậy chăng?

Hãy viết một lời đoán: ở bao nhiêu phân lớp mới thì giá tụt xuống?

::: lab lab:roo-order-check (Bảy phân lớp mới, bảy cú tụt?) {kind=data data=P1/moore-1958}

**Bảng số.** Các giá thứ nhất lấy từ một bảng năm 1958 [@moore1958]. Chúng tôi đổi chúng sang eV bằng hệ số ngày nay, lớn hơn hệ số năm 1958 là 0,03 phần trăm, và làm tròn đến hai chữ số sau dấu phẩy.

| Hàng | Các giá thứ nhất, hết nguyên tố này đến nguyên tố khác |
| --- | ---------------------- |
| 1 | H 13,60; He 24,59 |
| 2 | Li 5,39; Be 9,32; B 8,30; C 11,26; N 14,53; O 13,62; F 17,42; Ne 21,56 |
| 3 | Na 5,14; Mg 7,65; Al 5,99; Si 8,15; P 10,49; S 10,36; Cl 13,01; Ar 15,76 |
| 4, đến kẽm | K 4,34; Ca 6,11; Sc 6,54; Ti 6,82; V 6,74; Cr 6,77; Mn 7,43; Fe 7,87; Co 7,86; Ni 7,64; Cu 7,73; Zn 9,39 |
| 4, từ gallium (gali) | Ga 6,00; Ge 7,88; As 9,81; Se 9,75; Br 11,84; Kr 14,00 |

**Việc của bạn.**

1. Đi dọc theo danh sách 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p. Với mỗi phân lớp, tìm nguyên tố nhận electron *đầu tiên* của nó. Hydrogen mở đầu 1s. Còn lại bảy phân lớp nữa.
2. Với mỗi phân lớp trong bảy phân lớp ấy, so sánh giá này với giá của nguyên tố đứng trước. Giá tụt xuống hay đi lên? Bao nhiêu?
3. Ghi kết quả vào bảng này.

| Phân lớp mới | Nguyên tố đầu tiên | Giá đứng trước | Giá của nó | Tụt xuống hay đi lên |
| --- | --- | --- | --- | --- |
| 2s | | | | |
| 2p | | | | |
| 3s | | | | |
| 3p | | | | |
| 4s | | | | |
| 3d | | | | |
| 4p | | | | |

4. Một trong bảy phân lớp không làm như bạn đoán. Phân lớp nào? Hãy viết cấu hình của nguyên tố ấy và cấu hình của nguyên tố đứng trước nó.
5. Trong mỗi nguyên tử của hai nguyên tử này, electron nào ra đi *trước*? Hãy xem @sec:roo-which-leaves-first.
6. Bây giờ hãy đảo câu hỏi lại. Tìm tất cả các chỗ trong bảng mà giá tụt xuống. Ở chỗ nào trong đó không có phân lớp mới bắt đầu?

:::

## So sánh

Hãy làm xong bảng của bạn rồi mới đọc tiếp. @fig:roo-lab-prices-and-subshells có cả 36 giá, với các phân lớp mới được đánh dấu.

::: figure fig:roo-lab-prices-and-subshells {fig=s13-07-lab-prices-and-subshells width=1}
36 giá thứ nhất của bảng. Các chữ cho biết phân lớp nào nhận electron mới. Mỗi vòng tròn dày đánh dấu nguyên tố đầu tiên của một phân lớp mới.
:::

| Phân lớp mới | Nguyên tố đầu tiên | Giá đứng trước | Giá của nó | Tụt xuống hay đi lên |
| --- | --- | ---: | ---: | --- |
| 2s | Li | 24,59 | 5,39 | tụt 19,20 |
| 2p | B | 9,32 | 8,30 | tụt 1,02 |
| 3s | Na | 21,56 | 5,14 | tụt 16,42 |
| 3p | Al | 7,65 | 5,99 | tụt 1,66 |
| 4s | K | 15,76 | 4,34 | tụt 11,42 |
| 3d | Sc | 6,11 | 6,54 | *lên* 0,43 |
| 4p | Ga | 9,39 | 6,00 | tụt 3,39 |

- **Sáu trong bảy.** Giá tụt xuống ở mọi phân lớp mới, trừ 3d.
- **Cú tụt lớn và cú tụt nhỏ.** Ba cú tụt lớn ở 2s, 3s và 4s. Ở đó electron mở đầu một *lớp* mới. Ở 2p, 3p và 4p, nó mở đầu một căn hộ mới trên cùng một tầng, và cú tụt nhỏ.
- **Vì sao không tụt ở scandium?** Calcium là $[\ce{Ar}]\,4\mathrm{s}^2$ và scandium là $[\ce{Ar}]\,3\mathrm{d}^1\,4\mathrm{s}^2$. Electron mới ở 3d. Nhưng electron ra đi trước là một electron 4s, ở cả hai nguyên tử. Vậy giá thứ nhất hoàn toàn không hỏi electron mới. Nó hỏi cùng một loại electron như lần trước, mà hạt nhân bây giờ có thêm một điện tích dương. Vì thế giá đi lên một chút.
- **Bài thực hành cho thấy điều gì.** Các giá khớp với danh sách ở sáu chỗ. Ở chỗ thứ bảy, chúng không kiểm tra được danh sách, vì chúng hỏi một electron khác. Đó không phải là lỗi của danh sách, và cũng không phải là bằng chứng cho nó.

Giá còn tụt xuống ở sáu chỗ không có phân lớp mới nào bắt đầu. Ở O, S và Se, electron p thứ tư lần đầu tiên phải ở chung phòng (@sec:roo-one-in-each-room). Chương 10 sẽ quay lại với ba chỗ này. Ở V, Co và Ni, các cú tụt nhỏ, không quá 0,23 eV, và sách này không có lí do đơn giản nào cho chúng. Vậy chỉ riêng một cú tụt thì chưa chứng tỏ rằng có thứ gì mới bắt đầu.

## Thay đổi một điều

- Bảng trong @lab:tea-nine-strangers có các giá thứ hai. Hãy so sánh natri với magnesium, và kali với calcium. Bây giờ, khi một electron đã đi mất, các cú tụt lớn nằm giữa những nguyên tố nào? Vì sao ở đó?
- Dùng một dải giấy che các giá của hàng 3. Chỉ dùng danh sách, hãy đoán xem ở những nguyên tố nào trong hàng thì giá tụt xuống. Rồi mới nhìn.

---
title: Điện tích trên giấy
source: content/B1-biochemistry/03-amino-acids/06-charge-on-paper.md
source_hash: c12c1607
translator: agent:vi-2026-12
reviewed_by: ""
---

Một trình tự là một danh sách chữ cái. Khi trong tay chỉ có danh sách ấy, bạn tìm được gì về một protein? Bạn tìm được điện tích của nó ở từng pH, rồi so với một phép đo. Bạn cần bút chì và máy tính bỏ túi, và không chạm vào chất nào.

::: lab lab:ami-charge-on-paper (Điện tích của lysozyme từ các chữ cái) {kind=data data=lysozyme-letters}

Đây là lysozyme trong lòng trắng trứng gà, mỗi amino acid một chữ cái, xếp thành từng hàng ba mươi chữ [@uniprotlysozyme2026]. Danh sách bắt đầu từ đầu amino.

| Từ | Các chữ cái |
| ---- | ---------------------------------------- |
| 1 | KVFGRCELAA AMKRHGLDNY RGYSLGNWVC |
| 31 | AAKFESNFNT QATNRNTDGS TDYGILQINS |
| 61 | RWWCNDGRTP GSRNLCNIPC SALLSSDITA |
| 91 | SVNCAKKIVS DGNGMNAWVA WRNRCKGTDV |
| 121 | QAWIRGCRL |

1. *Đếm.* Có bao nhiêu K, R, H, D, E, Y và C? Với mỗi chữ cái, hãy đi qua danh sách một lượt. Rồi đếm lần thứ hai, từ cuối lên, vì ai cũng bỏ sót một chữ.
2. *Số nguyên.* Ở pH 7, tính mỗi K và R là $+1$, mỗi D và E là $-1$. Điện tích là bao nhiêu? Vì sao bạn được phép bỏ qua hai đầu?
3. *Các phần.* Cả tám C nối với nhau từng đôi bằng liên kết S-S, nên chúng không có proton nào để mất. Dùng các giá trị cho chuỗi ở @sec:ami-add-shares và @eq:ami-mean-charge. Tính $z$ ở pH 7, 9, 10 và 11.
4. *Số không.* Nó nằm giữa hai pH nào? Thử 10,5 và 10,8, rồi tìm pI đến một chữ số sau dấu phẩy.
5. *So sánh.* Điểm đẳng điện đo được là 11,35 [@wikipedialysozyme2026]. Bạn lệch bao nhiêu, và lệch về phía nào?
6. *Tìm chỗ sai.* Thử hai thay đổi, mỗi lần một cái. Thứ nhất, đặt 13,8 cho arginine, một giá trị mới hơn 12,3. Thứ hai, giả sử ba chữ Y bị giữ bên trong protein nên không bao giờ mất proton. Thay đổi nào đưa bạn lại gần hơn?

:::

::: figure fig:ami-lysozyme-curve {fig=b1-03-lab-lysozyme-charge width=0.95}
Điện tích của lysozyme theo pH, tính từ các chữ cái của nó theo ba cách. Chỉ nhìn hình này khi bạn đã có các con số của mình.
:::

## Hãy so sánh {#sec:ami-data-compare}

*Bước 1.* K 6, R 11, H 1, D 7, E 2, Y 3, C 8.

*Bước 2.* $17 - 9 = +8$. Đầu amino là khoảng $+1$ và đầu acid là $-1$, và chúng triệt tiêu nhau.

*Bước 3.* $+8{,}2$ ở pH 7, $+6{,}5$ ở pH 9, $+3{,}5$ ở pH 10 và $-1{,}1$ ở pH 11. Các phép chuẩn độ cho $+8$ ở pH 7,8 [@lysozymecharge2009], còn công thức của chúng ta cho $+7{,}6$ ở đó.

*Bước 4.* Số không ở 10,7. Quanh đó, lysine và tyrosine làm phần việc chính, vì các giá trị của chúng, 10,40 và 9,84, ở gần.

*Bước 5.* Giá trị tính ra thấp hơn 0,6. Đây không phải là lỗi tính toán của bạn. Trong công thức, mọi nhóm đều đứng trong nước, nhóm nào riêng nhóm nấy. Trong một protein đã cuộn gấp thì không phải vậy.

*Bước 6.* Giá trị mới của arginine chỉ đưa số không từ 10,7 lên 10,8. Ở pH này arginine mới mất một proton trong bốn mươi, nên giá trị của nó hầu như không quan trọng. Bỏ các tyrosine đi thì số không lên đến 11,5, *vượt qua* giá trị đo được một chút. Vậy "tyrosine giữ proton lâu hơn so với khi ở trong chuỗi ngắn" là một nghi phạm đáng tin. Nó không phải là một chứng minh. Một lysine có láng giềng âm cũng giữ proton lâu hơn, và cũng nâng số không lên.

Người ta dùng thật một mô hình như thế này theo đúng cách ấy. Nó cho một con số *tin được đến khoảng nửa đơn vị*. Phần còn lại là câu hỏi dành cho cấu trúc.

Với phần lớn protein, thế là đủ để nói số không nằm ở phía nào của pH 7, và protein di chuyển về hướng nào giữa hai bản điện cực.

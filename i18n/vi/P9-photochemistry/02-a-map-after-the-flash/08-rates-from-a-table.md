---
title: Các tốc độ từ một cái bảng
source: content/P9-photochemistry/02-a-map-after-the-flash/08-rates-from-a-table.md
source_hash: ec5de3cd
translator: agent:vi-2026-12
reviewed_by: ""
---

Có những cơ sở dữ liệu mở, nơi người ta thu thập các con số của những protein phát sáng. Phần lớn chúng in một hiệu suất và một thời gian sống. Chúng không in hai hằng số tốc độ, dù những số này nói nhiều hơn với một nhà hoá học. Trong bài thực hành này, bạn thêm vào các cột còn thiếu.

::: lab lab:jab-rates-from-a-table (Hai cột còn thiếu) {kind=data data=glowing-proteins}

Bạn cần giấy, bút chì và máy tính bỏ túi. Các con số do người khác đo. Không cần đèn.

| Phân tử | $\Phi_\mathrm{f}$ | $\tau$, ns | $k_\mathrm{f}$, s⁻¹ | $k_\mathrm{nr}$, s⁻¹ | $\tau_\mathrm{n}$, ns |
| --- | --- | --- | --- | --- | --- |
| quinine trong acid | 0,546 | 19,2 | ______ | ______ | ______ |
| EGFP | 0,60 | 2,6 | ______ | ______ | ______ |
| mTurquoise2 | 0,93 | 4,0 | ______ | ______ | ______ |
| mVenus | 0,64 | 2,7 | ______ | ______ | ______ |
| [Ru(bpy)₃]²⁺ trong nước | 0,028 | 650 | ______ | ______ | ______ |

1. *Che* cái bảng của @sec:jab-five-molecules bằng một tờ giấy. Tính ba cột còn thiếu bằng @eq:jab-natural và @eq:jab-dark.
2. *Thử từng hàng.* Tổng $k_\mathrm{f} + k_\mathrm{nr}$ phải là $1/\tau$.
3. *Vẽ mặt phẳng.* Đặt $\log_{10}k_\mathrm{f}$ sang phải, từ 4 đến 9, và $\log_{10}k_\mathrm{nr}$ lên trên, từ 6 đến 9. Đánh dấu năm điểm.
4. *Vẽ đường thẳng* mà trên đó một nửa số photon trở lại. Những phân tử nào nằm dưới nó?
5. *Cho lời khuyên.* Với mỗi phân tử: bạn sẽ thay đổi điều gì để có nhiều ánh sáng hơn từ 100 photon? Phát sáng nhanh hơn thì có ích hơn, hay mất chậm hơn?
6. *Nghi ngờ.* Hiệu suất của mTurquoise2 được ghi là 0,93. Giả sử nó là 0,92 hoặc 0,94. $k_\mathrm{nr}$ nằm trong khoảng nào? Còn $k_\mathrm{f}$?

:::

## Bạn sẽ tìm thấy gì {#sec:jab-what-you-should-find}

Ba thời gian sống tự nhiên của các protein nằm sát nhau: 4,3 ns cho EGFP và mTurquoise2, và 4,2 ns cho mVenus. Đây là một phát hiện, và cái bảng đã không nói ra. *Ở cả ba, ánh sáng nhanh như nhau.* Cái làm hiệu suất của protein này cao hơn của protein kia là sự mất. Với quinine, $\tau_\mathrm{n}$ là 35 ns, và với phức chất ruthenium, nó là 23 000 ns.

Đường thẳng của một nửa là $k_\mathrm{f} = k_\mathrm{nr}$, và trên mặt phẳng có hai thang luỹ thừa của mười, nó đi lên theo góc 45 độ. Quinine, EGFP và mVenus nằm ngay dưới nó một chút, mTurquoise2 ở xa phía dưới, và phức chất ruthenium ở xa phía trên.

Lời khuyên cho mỗi chất một khác. Với mTurquoise2, hầu như không còn gì để giành thêm, bảy photon trong một trăm. Với phức chất ruthenium, ánh sáng chậm đến mức một nhà hoá học sẽ thử làm *chính nó* nhanh hơn. Giảm sự mất còn một nửa chỉ đưa hiệu suất từ 2,8 lên 5,4 phần trăm. Phát sáng nhanh gấp mười lần sẽ đưa nó lên 22 phần trăm.

Còn sự nghi ngờ: với 0,92, sự mất là 2,0 × 10⁷, với 0,94, nó là 1,5 × 10⁷ s⁻¹. Một phần trăm đơn vị trong hiệu suất làm $k_\mathrm{nr}$ dời đi một phần bảy, và $k_\mathrm{f}$ chỉ một phần trăm. *Khi hiệu suất gần bằng 1, sự mất là con số ta biết kém nhất.*

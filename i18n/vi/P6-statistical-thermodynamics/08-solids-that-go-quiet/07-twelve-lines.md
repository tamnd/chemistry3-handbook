---
title: Mười hai dòng năm 1907
source: content/P6-statistical-thermodynamics/08-solids-that-go-quiet/07-twelve-lines.md
source_hash: c1ce1111
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn làm điều mà tác giả đã làm. Tất cả công việc là làm với các con số, và không có gì nóng lên hay lạnh đi.

::: lab lab:qui-webers-diamond (Mười hai dòng về kim cương) {kind=data data=P6/diamond-weber-1907}

Bạn cần giấy kẻ ô, bút chì và máy tính bỏ túi. Các nhiệt dung là do Weber *đo được*. Chúng tôi đã đổi các calo của trang ấy ra jun [@einstein1907]. Cột cuối là cột in trong bài, không sửa gì.

| $T$, K | $C$, J/(K mol) | $T/\theta$, như bản in | $T$, K | $C$, J/(K mol) | $T/\theta$, như bản in |
| -----: | -----: | -----: | -----: | -----: | -----: |
| 222,4 | 3,19 | 0,1679 | 413,0 | 11,13 | 0,3117 |
| 262,4 | 4,79 | 0,1980 | 479,2 | 13,72 | 0,3615 |
| 283,7 | 5,67 | 0,2141 | 520,0 | 15,19 | 0,3924 |
| 306,4 | 6,62 | 0,2312 | 879,7 | 22,13 | 9,6638 |
| 331,3 | 7,69 | 0,2500 | 1079,7 | 22,54 | 0,8147 |
| 358,5 | 8,86 | 0,2705 | 1258,0 | 23,04 | 0,9493 |

1. *Tìm lỗi in.* Chia mỗi nhiệt độ cho con số cuối dòng của nó. Mười một dòng khớp nhau. Ở dòng thứ mười hai, đáng lẽ phải là số nào?
2. *Vẽ.* Đánh dấu mười hai nhiệt dung lên giấy kẻ ô, từ 0 đến 1300 K và từ 0 đến 26 J/(K mol).
3. *Ba đường cong.* Tính nhiệt dung cho các bậc 900, 1300 và 1800 K ở 200, 400, 600, 900 và 1200 K bằng bảng ở @sec:qui-all-tones hoặc bằng @eq:qui-einstein. Vẽ ba đường cong. Đường nào tốt nhất? Hãy ước lượng bằng mắt một con số tốt hơn.
4. *Một màu.* Đổi con số của bạn thành bước sóng: $\lambda = 14\,388/\theta_\mathrm{E}$ tính bằng µm, với $\theta_\mathrm{E}$ tính bằng K.
5. *Từng điểm một.* Hãy hỏi mỗi điểm về cái bậc của riêng nó. Lấy dòng thứ nhất, thứ năm, thứ chín và thứ mười. Chia $C$ cho 24,94, tìm số này trong hàng "một bậc" của bảng, rồi đọc $T/\theta$ ở giữa hai cột.
6. Làm như thế với hàng "tất cả các nốt" cho dòng thứ nhất, thứ ba và thứ năm.

:::

Hãy làm xong phần của mình trước khi đọc tiếp. @fig:qui-two-models có các điểm và các đường cong.

## Chương trình đã tìm thấy gì {#sec:qui-data-found}

Chưa có người nào làm thử bài này. Một chương trình đã làm các bước với những đường cong chính xác, nên các con số bạn đọc từ bảng sẽ khác một chút.

**Lỗi in.** Thương là 1325 K ở mười một dòng, và 91 K ở dòng 879,7 K. Với 1325 K, con số cuối phải là 0,6638. Ai đó đã xếp số 9 vào chỗ số 0. Trang ấy đã hơn một trăm tuổi, mà một người đọc với cây bút chì vẫn sửa được nó. Bộ dữ liệu giữ nguyên số 9, vì nó phải cho thấy đúng những gì đã in.

**Con số.** Trong ba đường, đường 1300 K là tốt nhất. Bậc tốt nhất trong tất cả là 1296 K, tức 11,1 µm.

**Từng điểm một.**

| $T$, K | một bậc nói $\theta_\mathrm{E}$ | tất cả các nốt nói $\theta_\mathrm{D}$ |
| -----: | -----: | -----: |
| 222,4 | 1215 | 1834 |
| 262,4 | 1261 | 1831 |
| 283,7 | 1283 | 1836 |
| 306,4 | 1302 | 1839 |
| 331,3 | 1317 | 1838 |
| 358,5 | 1328 | 1833 |
| 413,0 | 1336 | 1815 |
| 479,2 | 1321 | 1769 |
| 520,0 | 1300 | 1729 |
| 879,7 | 1060 | 1378 |
| 1079,7 | 1197 | 1554 |
| 1258,0 | 1232 | 1598 |

Table: Con số mà mỗi nhiệt dung đòi hỏi, tính bằng K.

Hãy nhìn sáu dòng đầu. Với một bậc, con số leo từ 1215 lên 1328 K. Nếu mô hình đúng thì nó phải đứng yên. Với tất cả các nốt, nó ở giữa 1831 và 1839 K. Vậy các điểm của Weber *đã* biết mô hình nào tốt hơn, năm năm trước khi có người viết nó ra. Điều ấy bị che đi, vì ai cũng nhìn cả các điểm nóng.

Bây giờ đến các dòng nóng. Ở đó cả hai con số tụt xuống. Mô hình sai ở 880 K chăng? Hãy nhìn đường cong trước đã. Ở đó nó phẳng. Nếu bạn thay đổi nhiệt dung này 5 %, con số cho một bậc dịch đi 210 K. Ở 222 K, cũng 5 % ấy chỉ làm nó dịch 18 K. *Một điểm trên đoạn cong phẳng không có tiếng nói nào về cái bậc.* Vậy hãy tin các dòng lạnh khi tìm con số, còn các dòng nóng thì chỉ tin khi xét giới hạn $3R$.

::: check chk:qui-hot-points
Có người đo nhiệt dung của kim cương ở 1500 K, chính xác đến 1 %, và muốn cải thiện $\theta_\mathrm{D}$. Bạn nói gì với người ấy? Người ấy nên đo ở đâu?
:::

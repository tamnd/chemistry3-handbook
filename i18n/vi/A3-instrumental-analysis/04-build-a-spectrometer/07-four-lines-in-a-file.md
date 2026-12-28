---
title: Bốn vạch trong một tệp
source: content/A3-instrumental-analysis/04-build-a-spectrometer/07-four-lines-in-a-file.md
source_hash: 1157874c
translator: agent:vi-2026-12
reviewed_by: ""
---

Thang đo của một cái máy tốt sai bao nhiêu? Lần này bạn không cần đèn và không cần nước. Có người đã đo rồi và đưa tệp số liệu lên mạng cho mọi người. Bạn đọc nó bằng một cây thước, và tìm ra điều mà những người dựng máy không thấy được trong lúc dựng.

::: lab lab:grt-four-mercury-lines (Thang đo của một máy đo phổ thật sai bao nhiêu?) {kind=data data=mercury-lamp-open}
Bạn cần một cây thước, một cây bút chì và máy tính bỏ túi. Các tệp nằm trong thư mục `data/A3/mercury-lamp-open` và `data/A3/mercury-lines` của sách này. Nếu có một chương trình bảng tính, bạn có thể mở cả 11 441 điểm. Nếu không, bảng dưới @fig:grt-by-eye là đủ cho các bước 1 đến 3.

1. **Đọc cặp vạch vàng bằng mắt.** Lấy @fig:grt-by-eye. Với mỗi vạch, hãy vẽ độ cao của phần chân ngay bên cạnh nó và độ cao của đỉnh. Vẽ một đường nằm ngang ở chính giữa hai độ cao ấy. Nó cắt đường cong hai lần. Chỗ giữa của hai điểm cắt là vị trí của vạch, và khoảng cách giữa chúng là bề rộng.
2. **Làm như thế bằng các con số.** Lấy bảng dưới đây. Giữa hai điểm cạnh nhau, coi đường cong là thẳng.
3. **So với giá trị đúng.** Bảng các vạch đã biết có 576,960 và 579,066 nm. Viết ra hai sai lệch, mỗi số kèm dấu của nó. Rồi tính xem hai vạch cách nhau bao xa, trong tệp và theo giá trị đúng.
4. **Dùng một quy tắc khác.** Bây giờ lấy điểm cao nhất làm vị trí của vạch. Đọc cả bốn vạch trong tệp theo cách này. Nếu không có chương trình, hãy dùng các con số ở mục ngay sau đây.
5. **Nhìn hình dạng.** Vẽ vạch lục từ 544 đến 548 nm. Bên trái và bên phải của nó có giống nhau không?
6. **Thử sửa thang đo.** Bạn sẽ dời mọi bước sóng đi một số chung bao nhiêu, để bốn sai lệch nhỏ nhất có thể? Sau đó chúng còn bao nhiêu?
7. **Viết cho những người dựng máy.** Trong ba câu: thang đo chắc chắn đến đâu, họ nên tin vạch nào nhất, và bạn sẽ làm gì tiếp theo?
:::

::: figure fig:grt-by-eye {fig=a3-04-data-lab-line-by-eye width=1}
Cặp vạch vàng trong tệp mở, phóng to. Mỗi chấm là một điểm của tệp. Số liệu của [@nguyenlamp2025], vẽ lại.
:::

| nm | Độ sáng | nm | Độ sáng | nm | Độ sáng |
| --: | --: | --: | --: | --: | --: |
| 576,0 | 31 793 | 577,4 | 34 095 | 578,8 | 39 203 |
| 576,2 | 33 060 | 577,6 | 32 974 | 579,0 | 56 166 |
| 576,4 | 35 031 | 577,8 | 32 543 | 579,2 | 56 710 |
| 576,6 | 41 786 | 578,0 | 32 763 | 579,4 | 38 553 |
| 576,8 | 55 881 | 578,2 | 33 022 | 579,6 | 33 532 |
| 577,0 | 53 503 | 578,4 | 33 613 | 579,8 | 31 955 |
| 577,2 | 37 376 | 578,6 | 35 043 | 580,0 | 31 072 |

Mỗi số là trung bình của tệp trong một bước 0,2 nm quanh bước sóng ấy.

## So sánh {#sec:grt-data-compare}

*Cặp vạch vàng từ bảng.* Với vạch thứ nhất, chân ở 31 793 và đỉnh ở 55 881, nên nửa chiều cao nằm ở 43 837. Đường cong đi qua đó tại 576,63 và 577,12 nm. Chỗ giữa là 576,87 nm. Với vạch thứ hai, các điểm cắt ở 578,86 và 579,34 nm, và chỗ giữa là 579,10 nm. Các sai lệch là −0,09 và +0,03 nm. Hai vạch cách nhau 2,23 nm trong tệp, còn giá trị đúng là 2,106 nm, vậy cái tệp kéo chúng xa nhau thêm 0,12 nm.

*Hai quy tắc.* Đây là kết quả của cả hai quy tắc cho cả bốn vạch, từ tệp đầy đủ:

| Vạch, nm | Chỗ giữa ở nửa chiều cao, sai lệch | Điểm cao nhất, sai lệch |
| --: | --: | --: |
| 435,83 | −0,04 | +0,03 |
| 546,07 | −0,13 | +0,09 |
| 576,96 | −0,09 | −0,10 |
| 579,07 | +0,03 | +0,02 |

Với hai vạch vàng, dùng quy tắc nào cũng thế. Với vạch lục, nó làm sai lệch thay đổi 0,22 nm, và đổi cả dấu. Vạch lục lên chậm ở bên trái và xuống nhanh ở bên phải. Tấm ảnh của nó có gì đó không ổn. Có thể ánh sáng đã đi một con đường thứ hai qua các thấu kính, hoặc có một vạch bên cạnh nấp dưới sườn trái của nó. Cái tệp không nói.

*Một phép dời.* Với các chỗ giữa, phép dời tốt nhất là trung bình của bốn sai lệch, −0,06 nm. Sau đó chúng là +0,02; −0,07; −0,03 và +0,09 nm. Tốt hơn một chút, nhưng đó không phải là sửa được. Một thang đo giãn ra ở chỗ này và co lại ở chỗ kia cần thêm mốc, chứ không cần một phép dời.

*Một phần mười chắc chắn đến đâu?* Điểm cao nhất được lấy từ trung bình của mười một điểm cạnh nhau. Lấy một số điểm khác thì nó xê dịch vài phần trăm nanômét. Vậy không ai nên in chữ số thập phân thứ ba của những vị trí này.

*Một lá thư cho những người dựng máy* có thể viết: "Thang đo của các bạn đúng đến 0,1 nm trong khoảng từ 435 đến 580 nm. Cặp vạch vàng là phép thử tốt nhất, vì cả hai vạch đều hẹp và cân. Xin hãy thêm hai vạch này làm mốc." Thư cũng nên cảm ơn họ. Không có tệp mở thì chẳng ai học được điều này, cả họ lẫn chúng ta.

Ai đã làm bài này? Một chương trình đã đọc các vạch, và một lần đọc thứ hai, tính bằng tay từ bảng ở trên, cho kết quả khớp với nó. Chưa có lớp học nào làm thử.

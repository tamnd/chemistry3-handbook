---
title: Sáu dòng, một năng lượng tự do
source: content/P6-statistical-thermodynamics/12-ups-and-downs/07-six-rows-one-free-energy.md
source_hash: 2c8c7806
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã có bảng của các lần kéo. Bây giờ hãy tìm năng lượng tự do từ riêng từng dòng. Tất cả công việc là làm với các con số.

::: lab lab:ups-six-rows (Sáu dòng, một năng lượng tự do) {kind=data data=P6/rna-pulls-2005}

Bạn cần một cây bút chì và một máy tính bỏ túi. Các con số là kết quả *đo* trên một cái kẹp tóc RNA duy nhất giữa hai hạt cườm [@collin2005]. Mọi năng lượng tính bằng $kT$ ở 298 K. Khi đóng, bảng cho phần công mà máy lấy lại được. Công làm *lên* sợi khi ấy là cũng con số đó với dấu trừ.

| Dòng | Chiều | Lực tăng | Số lần kéo | Công trung bình | Độ phân tán |
| --: | --------- | -------------: | ----: | --------: | -----: |
| 1 | mở | 1,5 pN/s | 130 | 110,9 | 2,35 |
| 2 | mở | 7,5 pN/s | 380 | 113,8 | 2,63 |
| 3 | mở | 20 pN/s | 700 | 115,7 | 3,2 |
| 4 | đóng | 1,5 pN/s | 130 | 108,7 | 2,21 |
| 5 | đóng | 7,5 pN/s | 380 | 106,6 | 2,84 |
| 6 | đóng | 20 pN/s | 700 | 104,1 | 3,5 |

1. *Nhìn trước đã.* Với mỗi dòng, vẽ một đường thẳng từ 100 đến 120 $kT$. Đánh dấu trung bình, và một lần độ phân tán về mỗi phía. Bằng mắt, bạn đặt $\Delta A$ ở đâu?
2. *Mở.* Coi công là một quả chuông và tính $\Delta A = \langle w\rangle - \sigma^2/(2kT)$ cho các dòng 1 đến 3.
3. *Đóng.* Đặt dấu trừ vào đúng chỗ. Chỉ ra rằng bây giờ $\Delta A$ là trung bình *cộng* $\sigma^2/(2kT)$. Tính các dòng 4 đến 6.
4. *Chắc đến đâu?* Một trung bình lệch chừng $\sigma/\sqrt n$, và một phương sai lệch chừng $\sqrt{2/n}$ của chính nó. Tìm sai số của con số bạn có cho dòng 3.
5. *Cách dễ.* Với mỗi tốc độ, lấy trung bình của mở và đóng, không cần đến độ phân tán. Khi nào được phép làm thế?
6. *Những lần kéo hiếm.* Với một quả chuông, bao nhiêu phần các lần kéo của dòng 2 nằm dưới 110,3? Còn của dòng 3?

:::

Hãy làm xong phần của mình rồi mới đọc tiếp.

## Một chương trình đã tìm thấy gì {#sec:ups-data-found}

Chưa có người nào làm thử bài này. Một chương trình đã làm các bước.

**Các quả chuông.**

| Dòng | Công trung bình | $\sigma^2/(2kT)$ | $\Delta A$ từ quả chuông | Từ trung bình của các thừa số |
| --: | --------: | ---------------: | ----------------: | ---------------------------: |
| 1 | 110,9 | 2,8 | 108,1 | 107,4 ± 0,7 |
| 2 | 113,8 | 3,5 | 110,3 | 109,7 ± 0,7 |
| 3 | 115,7 | 5,1 | 110,6 | 110,2 ± 0,7 |
| 4 | 108,7 | 2,4 | 111,1 | 110,9 ± 0,2 |
| 5 | 106,6 | 4,0 | 110,6 | 110,9 ± 0,5 |
| 6 | 104,1 | 6,1 | 110,2 | 108,6 ± 0,2 |

Table: Mọi con số tính bằng $kT$. Cột cuối do các tác giả tính từ từng lần kéo một.

::: figure fig:ups-six {fig=p6-12-six-rows width=1}
Sáu dòng của bảng [@collin2005]. Các chấm đặc: các trung bình đo được, với một lần độ phân tán về mỗi phía. Các hình thoi: năng lượng tự do mà quả chuông cho với mỗi dòng. Đường thẳng là giá trị tốt nhất của các tác giả, 110,3 $kT$.
:::

Các trung bình trải ra trên 11,6 $kT$. Bốn con số của hai tốc độ nhanh hơn nằm trong vòng 0,4 $kT$ của nhau. Trung bình của chúng là 110,4, còn các tác giả có 110,3 ± 0,5.

**Các dòng chậm.** Hãy nhìn dòng 1 và dòng 4. Chúng hao phí ít nhất mà lại khớp kém nhất: 108,1 và 111,1. Lần kéo chậm nhất chẳng phải là tốt nhất sao? Các tác giả có nhắc chúng ta. Ở tốc độ này, máy bị trôi, và sự trôi của chính nó đi vào độ phân tán. Độ phân tán ấy quá lớn so với một hao phí nhỏ như thế. Trôi cũng là một kiểu chao, nhưng nó không đến từ phân tử.

**Chắc đến đâu?** Với dòng 3, trung bình lệch chừng $3{,}2/\sqrt{700} = 0{,}12$, và nửa phương sai, tức 5,1, lệch chừng $5{,}1\times\sqrt{2/700} = 0{,}27$. Gộp lại là 0,3 $kT$. Vậy 110,6 và 110,3 khớp nhau.

**Cách dễ.** Trung bình của mở và đóng là 109,8; 110,2 và 109,9. Như thế là tốt, vì hai độ phân tán gần như bằng nhau. Khi ấy hai nửa phương sai triệt tiêu nhau. Hãy thử với sợi to hơn trong cùng bài báo: 191,3 và 145,9 cho 168,6, còn giá trị tốt nhất là 154,1.

**Những lần kéo hiếm.** Dòng 2: $(113{,}8 - 110{,}3)/2{,}63 = 1{,}33$ lần độ phân tán, và 9 % của một quả chuông nằm dưới đó. Dòng 3: 1,69 lần độ phân tán và 5 %. Vậy trong 700 lần kéo nhanh, có chừng 32 lần rẻ hơn mức mà định luật thứ hai cho phép, nếu bạn đọc định luật ấy sai cách.

::: check chk:ups-two-speeds
Có người tìm được các con số sau cho một sợi mới, tính bằng $kT$. Mở nhanh: trung bình 64, độ phân tán 4. Mở chậm: trung bình 58, độ phân tán 2. Các con số do chúng tôi đặt ra. *(a)* Hai bên có khớp nhau về $\Delta A$ không, nếu công là một quả chuông? *(b)* Ở tốc độ thứ ba, độ phân tán là 3. Bạn dự đoán trung bình là bao nhiêu? *(c)* Ở tốc độ thứ tư, người ấy thấy trung bình 57 và độ phân tán 0,5. Bạn ngờ điều gì?
:::

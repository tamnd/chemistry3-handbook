---
title: Kết quả ra sao
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/06-what-comes-out.md
source_hash: d20f2850
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã làm bằng tay điều mà một chương trình làm cho một phân tử có một trăm electron. Chỉ khác ở kích cỡ. Bây giờ hãy xem kết quả của những chương trình như vậy, trước hết ở chỗ phương pháp làm tốt, rồi ở chỗ nó không bao giờ đến được.

## Các nguyên tử và các lớp vỏ của chúng {#sec:scf-atoms}

Hãy lấy một bộ hàm lớn, lớn đến mức thêm hàm nữa cũng không làm thay đổi gì trên trang này. Khi đó gần như tất cả phần còn lệch là sai số của chính phương pháp. @fig:scf-atoms có năng lượng của mười nguyên tử đầu tiên tính từ một định thức, mỗi số viết thành tỉ lệ so với năng lượng đo được.

::: figure fig:scf-atoms {fig=q1-13-atoms-from-the-method width=1}
Năng lượng toàn phần của các nguyên tử từ hydrogen đến neon, một định thức với bộ cc-pV5Z, viết thành tỉ lệ so với năng lượng đo được. Các số tính bằng eV là phần còn thiếu. Năng lượng đo được của một nguyên tử là tổng của mọi năng lượng ion hoá của nó [@kramida2024].
:::

Hydrogen chỉ có một electron, và không thiếu gì. Helium được 98,6 phần trăm, và từ lithium trở đi thì được hơn 99,3 phần trăm. Nghe như câu chuyện đã xong. Nhưng hãy đọc các con số tính bằng eV. Phần còn thiếu tăng từ 1,1 eV ở helium đến 13,8 eV ở neon, mà một liên kết hoá học có 1 đến 10 eV. Tỉ lệ 99,6 phần trăm của một số lớn vẫn có thể là một câu trả lời tồi cho câu hỏi của nhà hoá học.

Không phải tất cả phần còn thiếu đều do đám mây trung bình. Ở gần một hạt nhân mạnh, electron chạy nhanh đến mức thuyết tương đối làm thay đổi năng lượng của nó, và phép tính của chúng tôi bỏ qua điều này. Một phép tính thứ hai có kể thuyết tương đối thì ra thấp hơn 3,7 eV với neon, và thấp hơn không đến 0,1 eV với helium và với beryllium. Vậy ở neon, đám mây trung bình chịu trách nhiệm cho chừng 10 eV trong 13,8 eV.

Các lớp vỏ tự hiện ra. Không ai bảo chương trình rằng argon có ba lớp. Lực đẩy, lực hút và quy tắc cho các electron cùng spin là đủ, và phân bố theo bán kính có ba ngọn đồi (@fig:scf-shells).

::: figure fig:scf-shells {fig=q1-13-shells-come-out width=1}
Phân bố theo bán kính của tất cả 18 electron của argon, từ một định thức với bộ cc-pVQZ. Ba ngọn đồi ở 0,06; 0,29 và 1,24 bohr. Diện tích đến thung lũng thứ nhất là 2,1 electron, đến thung lũng thứ hai là 10,3 electron, và đến hết là 18.
:::

## Các phân tử {#sec:scf-molecules}

Điều nhà hoá học muốn biết về một phân tử là hình dạng của nó. Phương pháp này cho hình dạng khá tốt. Hãy dịch chuyển các hạt nhân cho đến khi năng lượng thấp nhất, rồi so sánh.

| Phân tử | Một định thức, cc-pVTZ | Đo được | Hiệu số |
| --- | --- | --- | --- |
| $\ce{H2}$ | 73,4 pm | 74,1 pm | −0,7 pm |
| $\ce{HF}$ | 89,8 pm | 91,7 pm | −1,9 pm |
| $\ce{N2}$ | 106,7 pm | 109,8 pm | −3,1 pm |
| $\ce{CO}$ | 110,4 pm | 112,8 pm | −2,4 pm |
| $\ce{F2}$ | 132,9 pm | 141,2 pm | −8,3 pm |
| $\ce{H2O}$ | 94,1 pm; 106,0° | 95,8 pm; 104,5° | −1,7 pm |

Các độ dài đo được lấy từ WebBook [@huberherzberg2026], còn của nước thì lấy từ một bảng khác của NIST [@nistgeometry2022]. Hãy nhìn cột cuối. Mọi liên kết tính ra đều quá *ngắn*. Đó không phải là tình cờ. Đám mây trung bình không nhận ra khi cả hai electron của một liên kết cùng ở một nguyên tử, còn orbital có thể giữ chúng xa nhau, tức orbital phản liên kết, thì hoàn toàn không được dùng. Thêm một chút orbital ấy vào thì liên kết sẽ yếu đi và dài ra. Ở Chương 14, bạn sẽ tự tay đưa nó vào.

Năng lượng liên kết thì tệ hơn. Với $\ce{H2}$, một định thức tốt nhất cho 3,6 eV, còn đo được là 4,7 eV. Trong hai nguyên tử không có cặp electron nào phải tránh nhau. Trong phân tử thì có một cặp, và ở đây phương pháp không thấy gì. Vì vậy phân tử bị thiệt nhiều hơn các phần của nó, và khoản chênh ấy nằm lại trong câu trả lời. Một phần tư liên kết đã mất. Với $\ce{F2}$ thì mất cả: một định thức đặt phân tử cao hơn hai nguyên tử tách rời, vậy mà vẫn có một chất khí mang công thức này. Và nếu bạn kéo hai nguyên tử ra thật xa, định thức đơn đi đến một chỗ hoàn toàn sai, như Chương 11 đã cho thấy.

Điều này cho bạn biết khi nào nên tin phương pháp. Câu hỏi so sánh hai trạng thái có *cùng* các cặp electron thì có thể được trả lời tốt: một độ dài, một góc, hình dạng của một đám mây, dạng nào trong hai dạng nằm thấp hơn. Câu hỏi làm vỡ một cặp thì được trả lời tồi.

## Chương trình, từng dòng một {#sec:scf-program}

Đây là toàn bộ @sec:scf-five-rounds dưới dạng một chương trình. Ngôn ngữ là Python, và bạn không cần biết nó. Hãy đặt trang giấy của bạn bên cạnh, và tìm từng công thức (@fig:scf-program-and-card).

```text
from math import sqrt

S = 0.4508                                   # dữ liệu cho HeH+
H11, H12, H22 = -2.6527, -1.3472, -1.7318
J1, J2, J = 1.3072, 0.7746, 0.6057           # (11|11), (22|22), (11|22)
K, A, B = 0.1773, 0.4373, 0.3118             # (12|12), (11|12), (22|12)
nuclei = 2/1.4632

P11 = P12 = P22 = 0                          # chưa có tương tác giữa các electron
for number in range(1, 9):
    F11 = H11 + P11*J1/2 + P12*A + P22*(J - K/2)
    F22 = H22 + P22*J2/2 + P12*B + P11*(J - K/2)
    F12 = H12 + P11*A/2 + P22*B/2 + P12*(3*K - J)/2
    E = (P11*(H11 + F11) + 2*P12*(H12 + F12) + P22*(H22 + F22))/2
    a, b, c = 1 - S*S, F11 + F22 - 2*S*F12, F11*F22 - F12*F12
    level = (b - sqrt(b*b - 4*a*c))/(2*a)
    k = -(F12 - level*S)/(F11 - level)
    c2 = 1/sqrt(k*k + 2*k*S + 1)
    c1 = k*c2
    P11, P12, P22 = 2*c1*c1, 2*c1*c2, 2*c2*c2
    print(number, round(E, 4), round(E + nuclei, 4), round(level, 4), round(k, 3))
```

::: figure fig:scf-program-and-card {fig=q1-13-program-and-card width=1}
Các phần của chương trình và các dòng trên trang giấy của bạn. Chương trình không có phần nào mà bạn chưa tự làm.
:::

Khối đầu tiên là tấm thẻ. Trong đó `nuclei` là lực đẩy giữa các hạt nhân, và về sau `number` là số thứ tự của vòng, còn `level` là mức. Rồi mọi $P$ được đặt bằng không: đó là phỏng đoán sai. Từ `for` mở đầu vòng tròn, và tất cả các dòng lùi vào bên phải ở dưới nó được làm đi làm lại. Ba dòng có `F` là @eq:scf-f11 đến @eq:scf-f12, và dòng có `E` là @eq:scf-energy-from-p. Các dòng tiếp theo giải phương trình bậc hai và lập tỉ số. Dòng áp chót là mật độ mới, và vòng sau bắt đầu với nó. Chương trình làm tám vòng và không hỏi xem ba vòng đã đủ chưa. Một chương trình tốt hơn sẽ so sánh rồi dừng.

Nếu bạn chạy nó, nó in ra các vòng của @ex:scf-heh-round-by-round. Chúng tôi đã chạy, và dòng cuối của nó là

```text
8 -4.2274 -2.8605 -1.5974 2.381
```

Một chương trình cho các phân tử thật cũng có vòng tròn ấy. Cái nó thêm vào là công việc. Nó tự tính các tích phân, và nó có nhiều hàm hơn hẳn. Với $N$ hàm, số lực đẩy khác nhau tăng như $N^4/8$. Với nước và một bộ hàm tốt gồm 58 hàm, đó là 1,5 triệu con số, và với 1000 hàm thì là $1{,}3 \cdot 10^{11}$. Vì vậy các chương trình lớn bỏ đi những tích phân gần bằng không, và tính lại những tích phân khác khi cần đến chúng.

## Điều nó không bao giờ cho {#sec:scf-never}

Hãy lấy ngày càng nhiều hàm. Năng lượng đi xuống, vì khi *thêm* hàm vào, bộ hàm vẫn làm được mọi điều nó đã làm trước đó, và trong thực tế thì một bộ lớn hơn thuộc loại khác cũng làm tốt hơn. Năng lượng xuống ngày càng chậm, rồi nó dừng, và nó dừng ở *cao hơn* năng lượng thật (@fig:scf-never-gives).

::: figure fig:scf-never-gives {fig=q1-13-what-it-never-gives width=1}
Hydrogen ở 1,4 bohr với các bộ hàm lớn dần. Màu xanh: một định thức. Màu tím đỏ: mọi cách xếp hai electron vào cùng các hàm ấy. Nét đứt: năng lượng chính xác, −1,1745 $E_\mathrm{h}$. Các điểm màu xanh dừng lại ở chỗ cao hơn 0,041 $E_\mathrm{h}$.
:::

Chỗ mà các điểm màu xanh dừng lại là *giới hạn* của phương pháp. Phần còn lại là 0,041 $E_\mathrm{h}$ với hydrogen, tức 1,1 eV. Không bộ hàm nào xoá được nó, vì đó không phải lỗi của các hàm. Nó đến từ quyết định đầu tiên, tức đám mây trung bình. Các điểm màu tím đỏ dùng cùng những hàm ấy nhưng bỏ quyết định này, và chúng đi tiếp xuống đến giá trị chính xác.

Vậy bạn có hai sai số với hai cách chữa, và phân biệt chúng thì có lợi. Nếu có quá ít hàm, hãy lấy thêm. Nếu chỗ hỏng là đám mây trung bình thì thêm hàm chỉ là ném tiền qua cửa sổ. Sai số thứ hai chính là sự *tương quan* mà Chương 8 đã cân cho helium. Chương 14 cân nó cho các phân tử và cho thấy nó trông thế nào.

Với ion của ta cũng vậy. Tấm thẻ cho −2,8607 $E_\mathrm{h}$. Với một bộ hàm lớn, một định thức cho −2,9329, còn mọi cách xếp trong bộ ấy cho −2,9775. Trong chỗ lệch 0,117 $E_\mathrm{h}$, các hàm chịu 0,072 và đám mây trung bình chịu 0,045.

::: check chk:scf-limit
1. Bạn cần năng lượng của $\ce{HeH+}$ chính xác đến 0,01 $E_\mathrm{h}$. @fig:scf-check-limit có kết quả của hai cách tính. Bạn sẽ mua gì: thêm hàm, hay một phương pháp tốt hơn?
2. Một chương trình cho độ dài liên kết của một phân tử là 106,0 pm, từ một định thức và một bộ hàm lớn. Bạn nghĩ liên kết đo được sẽ dài hơn hay ngắn hơn?
3. Một định thức cho 99,6 phần trăm năng lượng của neon. Vì sao điều đó chưa chứng tỏ rằng nó cho năng lượng liên kết tốt?
4. Bạn sẽ sửa dòng nào của chương trình để đưa một nửa mật độ cũ vào vòng sau?
:::

::: figure fig:scf-check-limit {fig=q1-13-check-limit width=1}
Cho câu hỏi 1 của @chk:scf-limit. Năng lượng của $\ce{HeH+}$ ở 1,4632 bohr với bốn bộ hàm, tính theo hai cách.
:::

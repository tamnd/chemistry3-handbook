---
title: Đường cong đã biết
source: content/Q1-quantum-chemistry/11-two-pictures-of-h2/05-the-curve-that-is-known.md
source_hash: 4e0b50d0
translator: agent:vi-2026-12
reviewed_by: ""
---

Với hai electron thì không có công thức chính xác. Nhưng có một đường cong mà không ai nghi ngờ. Người ta tính nó với khoảng cách giữa hai electron nằm ngay trong hàm, đến hơn mười chữ số [@pachucki2010]. Chúng ta cần bốn chữ số.

## Năm hàm và một đường cong {#sec:pic-five-curves}

::: figure fig:pic-five-curves {fig=q1-11-five-curves width=1}
Năm hàm và đường cong đã biết. Nét mảnh: nguyên tử giữ nguyên. Nét đậm: kích thước tốt nhất. Cả năm nằm trên đường cong đã biết, đúng như Chương 7 đòi hỏi.
:::

Hãy đọc @fig:pic-five-curves từ đáy thung lũng. Hàm trộn là tốt nhất: 75,7 pm và 4,03 eV, trong khi giá trị đúng là 74,1 pm và 4,75 eV. Rồi hãy đọc hình ở 6 bohr. Ba đường cong ở đúng chỗ của chúng, còn hai đường của bức tranh thứ nhất thì không.

Con đường dẫn đến đường cong này có một lịch sử đáng để dừng lại một phút. Năm 1933, Hubert James và Albert Coolidge đưa khoảng cách giữa hai electron vào chính hàm sóng, với mười ba số hạng [@jamescoolidge1933]. Lúc ấy chưa có máy tính điện tử. Đường cong đã biết của ngày nay cũng đi theo lối ấy, với nhiều số hạng hơn hẳn.

## Còn thiếu điều gì {#sec:pic-what-is-missing}

Hàm trộn tốt nhất của chúng ta có các nguyên tử tròn và hai cách xếp. Nó thiếu 0,72 eV. Chúng tôi đã cho hai electron ngày càng nhiều hàm, và ghi lại mỗi loại mang đến bao nhiêu (@fig:pic-missing).

::: figure fig:pic-missing {fig=q1-11-what-is-still-missing width=1}
Phần còn lại của độ sâu đến từ đâu, ở 1,4 bohr. Bước thứ nhất cho các nguyên tử một hình dạng tốt hơn. Mỗi bước sau cho hai electron thêm một cách để tránh nhau. Thứ tự các bước là do chúng tôi chọn, và với một thứ tự khác thì các bước có độ lớn khác.
:::

| Hàm được phép làm gì | Độ sâu, eV | Bước, eV |
| ------------------------------------------ | --: | --: |
| hai cách xếp, nguyên tử tròn | 4,03 | |
| như trên, với nguyên tử có hình dạng tốt nhất | 4,14 | 0,11 |
| một electron ở gần đường thẳng qua hai proton, electron kia ở xa hơn | 4,39 | 0,25 |
| một electron ở phía này của đường thẳng, electron kia ở phía kia | 4,71 | 0,32 |
| đường cong đã biết | 4,75 | 0,04 |

Chương 8 đã tìm thấy đúng hai cách ấy trong helium (heli): trong và ngoài, trái và phải. Phân tử có thêm cách thứ ba, và đó là cách của chương này: mỗi *đầu* một electron. Một tích duy nhất với hình dạng tốt nhất có 3,63 eV. Cách xếp thứ hai mang lại 0,50 eV. Vậy trong 1,1 eV mà một tích duy nhất còn thiếu, hai cuốn sách chỉ cãi nhau về chưa đến một nửa.

Một phương pháp bắt được phần lớn chỗ thiếu này cho bất kì phân tử nào là cả một đề tài riêng. Chương 14 mở đầu đề tài ấy, và Tập Q3 đi tiếp.

## Triplet {#sec:pic-triplet}

Chúng ta còn một dấu trừ. Nếu hai spin như nhau thì phần vị trí lấy dấu trừ: $\mathrm{A}(1)\mathrm{B}(2) - \mathrm{B}(1)\mathrm{A}(2)$. Năng lượng là $E_-$ của @eq:pic-heitler-london.

::: remark rem:pic-triplet (Spin như nhau thì đẩy nhau)
Hai nguyên tử hydrogen có spin làm thành một triplet thì đẩy nhau ở mọi khoảng cách mà các nguyên tử liên kết với nhau.
:::

::: example ex:pic-triplet (Ba khoảng cách)
*Câu hỏi.* Lực đẩy này mạnh bao nhiêu?

*Phép tính* là cho 2 bohr. $Q = -1{,}0191$, $X = -0{,}4640$ và $S^2 = 0{,}3439$. Vậy $E_- = (-1{,}0191 + 0{,}4640)/(1 - 0{,}3439) = -0{,}846$. Hai nguyên tử có −1, và cặp này nằm cao hơn chúng 0,154 hartree, tức 4,19 eV.

| $R$, bohr | Singlet, $E_\mathrm{h}$ | Triplet, $E_\mathrm{h}$ | Triplet cao hơn hai nguyên tử, eV |
| --: | --: | --: | --: |
| 1,4 | −1,1055 | −0,6289 | 10,1 |
| 2 | −1,1036 | −0,8460 | 4,19 |
| 3 | −1,0417 | −0,9626 | 1,02 |

*Có hợp lí không?* Dấu trừ làm trống đường chéo của mặt phẳng. Hai electron không thể cùng có vùng ở giữa, mà chính việc cùng có vùng ấy là liên kết. Thứ đẩy nhau không phải là các nam châm của spin. Chúng yếu hơn mức ấy nhiều lắm.
:::

::: figure fig:pic-triplet {fig=q1-11-triplet-only-rises width=1}
Singlet và triplet từ các hàm đã biết: một thung lũng và một ngọn đồi. Hai nguyên tử gặp nhau với spin như nhau thì lại rời xa nhau.
:::

Khi hai nguyên tử hydrogen tình cờ gặp nhau, chúng thấy thung lũng thường xuyên đến đâu? Có bốn trạng thái spin, một của singlet và ba của triplet. Vậy bốn lần gặp thì có một lần. Trong ba lần kia, chúng gặp ngọn đồi của @fig:pic-triplet.

## Bây giờ liên kết là gì {#sec:pic-what-a-bond-is}

Điều này cho một quy tắc cũ một lí do. *Vì sao $\ce{H2}$ không nhận thêm nguyên tử thứ ba và thứ tư?*

Hãy đưa hai phân tử lại gần nhau. Một electron trong phân tử thứ nhất đã là bạn singlet của electron bên cạnh nó. Nó không thể đồng thời là bạn singlet của một electron trong phân tử kia. Với một cặp người lạ như thế, các spin được xếp ngẫu nhiên: một phần tư singlet và ba phần tư triplet. Theo các con số trong bảng, hai nguyên tử hydrogen của hai phân tử khác nhau ở cách nhau 2 bohr cảm thấy
$$ \tfrac14(\qty{-2.82}{}) + \tfrac34(+\qty{4.19}{}) = +\qty{2.4}{}\ \text{eV} . $$
Chúng đẩy nhau. Nguyên tử hydrogen có một bàn tay, và bàn tay ấy đã nắm (@fig:pic-hand). Đây là một phép đếm thô. Tập Q7 làm việc này cẩn thận, và tìm thấy cả một lực hút yếu ở khoảng cách xa.

::: figure fig:pic-hand {fig=q1-11-hand-of-hydrogen width=1}
Hai phân tử hydrogen không trở thành một $\ce{H4}$. Mỗi electron đã ghép cặp với electron bên cạnh trong phân tử của nó. Giữa những người lạ, lực đẩy của triplet chiếm ba phần tư, và nó thắng.
:::

Vậy sau hai chương, liên kết là gì?

- *Dùng chung* làm nên nó: một electron có hai nguyên tử thì trả giá thấp hơn (Chương 10).
- *Singlet* cho phép nó: hai electron trong cùng một vùng cần có spin ngược nhau.
- *Tránh nhau* làm nó tốt hơn: hai electron nhường chỗ cho nhau, và theo cách đếm của chúng tôi, điều đó đưa độ sâu từ 3,63 lên 4,75 eV.

Không điều nào trong ba điều ấy chỉ thuộc về một trong hai cuốn sách.

::: figure fig:pic-check-depths {fig=q1-11-check-depths width=0.95}
Cho câu 1 của phần tự kiểm tra. Bốn đường cong của $\ce{H2}$, không ghi tên.
:::

::: check chk:the-curve-that-is-known
1. Các đường cong trong @fig:pic-check-depths là: một orbital với nguyên tử giữ nguyên, mỗi nguyên tử một electron với nguyên tử giữ nguyên, hàm trộn với kích thước tốt nhất, và đường cong đã biết. Hãy trả lại tên cho từng đường. Hãy dùng độ sâu *và* đầu bên phải.
2. Một chương trình mới tìm được độ sâu 4,80 eV cho $\ce{H2}$, bằng một hàm và năng lượng trung bình của nó. Bạn nói gì?
3. Hãy tính $E_-$ ở 3 bohr từ $Q = -1{,}0069$, $X = -0{,}1613$ và $S^2 = 0{,}1215$.
4. Hai nguyên tử helium, mỗi nguyên tử có hai electron. Vì sao ở đó không có hai bàn tay nào chìa ra với nhau? Hãy dùng từ singlet.
:::

Bạn đã có các hàm, một lần trộn và đường cong. Còn lại hai mục: ba câu nói để thử, và một bài thực hành trong đó bạn là giám khảo.

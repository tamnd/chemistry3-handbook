---
title: Người ta đo nó ra sao
source: content/P6-statistical-thermodynamics/11-the-structure-of-a-liquid/04-how-it-is-measured.md
source_hash: 93583245
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mô hình được đếm thì biết từng nguyên tử ở đâu. Trong một cái cốc thật, không ai nhìn thấy các nguyên tử, và chúng đổi chỗ hàng tỉ lần trong một giây. Vậy đường cong của nước đã vào cuốn sách này bằng cách nào?

Bằng sóng. Tập S14 đã kể tia X làm gì với một tinh thể: các sóng từ những lớp nguyên tử của nó chỉ cùng nhịp ở một vài hướng, và tấm phim có những đốm (@def:brg-x-ray-diffraction). Chất lỏng không có những lớp xếp đều như thế. Cũng tia ấy mà chiếu vào nước thì các đốm biến mất. Nhưng tấm phim không xám đều. Nó có những vòng mờ (@fig:rdf-screen).

::: figure fig:rdf-screen {fig=p6-11-rings-on-a-screen width=1}
Những gì đến được phía sau mẫu. Trái: tinh thể cho các điểm. Phải: nước ở 20 °C cho những vòng mờ; chúng đậm nhạt theo đường cong đo được của [@benmorewater2019].
:::

Có vòng nghĩa là có những khoảng cách hay gặp hơn những khoảng cách khác. Hãy tìm xem đó là những khoảng cách nào.

## Hai nguyên tử {#sec:rdf-two-atoms}

Chỉ lấy hai nguyên tử. Một sóng đi tới, và mỗi nguyên tử gửi một phần của nó đi tiếp theo mọi hướng. Đến một cái màn ở xa, đường đi từ nguyên tử này dài hơn đường đi từ nguyên tử kia một chút. Nếu chênh lệch là đúng một sóng thì hai sóng làm nhau mạnh lên. Nếu là nửa sóng thì chúng triệt tiêu nhau.

::: figure fig:rdf-two-waves {fig=p6-11-waves-from-two-atoms width=1}
Hai nguyên tử và một sóng. Đoạn được đánh dấu là chênh lệch giữa hai đường đi. Nó phụ thuộc vào góc, vào khoảng cách, và vào việc cặp nguyên tử nằm theo hướng nào.
:::

Khi bạn nhìn chếch dần sang bên, điều ấy thay đổi nhanh đến đâu? Một con số cho biết. Như S14, gọi $2\theta$ là góc giữa chùm tia và chỗ đang xét trên màn, và $\lambda$ là bước sóng. Khi đó
$$ Q = \frac{4\pi\sin\theta}{\lambda}. $$ {#eq:rdf-q}
Đơn vị của nó là một chia cho độ dài. Hãy so với quy tắc Bragg, $\lambda = 2d\sin\theta$ (@law:brg-bragg): các lớp cách nhau $d$ có đốm đầu tiên ở $Q = 2\pi/d$. *Khoảng cách nhỏ thì $Q$ lớn.* Đã có $Q$ thì không ai cần biết người ta đã dùng bước sóng nào. (Tập P6 còn có một $Q$ khác, cái tổng trên các trạng thái của một mẫu. Trong mục này $Q$ chỉ là con số của @eq:rdf-q.)

Trong chất lỏng, các cặp nằm theo mọi hướng. Vậy ta cần trung bình.

::: derivation der:rdf-all-directions (Trung bình trên mọi hướng) {lean="none: một trung bình trên mặt cầu, tính bằng tích phân của một cosin"}
Gọi $\alpha$ là góc giữa đoạn nối hai nguyên tử và hướng mà $Q$ tính theo. Sóng này trễ hơn sóng kia một góc $Qr\cos\alpha$. Hai sóng gộp lại có cường độ bằng 2 cộng hai lần cosin của góc ấy: 4 khi cùng nhịp, và 0 khi ngược nhau.

Đoạn nối có thể chỉ đến bất kì chỗ nào trên một mặt cầu. Hãy cắt quả cầu thành những lát mỏng có cùng chiều cao. *Mọi lát có diện tích bằng nhau*; Archimedes đã biết điều này. Vậy $x = \cos\alpha$ nhận mọi giá trị từ $-1$ đến $1$ với khả năng như nhau. Trung bình của cosin là
$$ \tfrac12\int_{-1}^{1}\cos(Qrx)\,\mathrm{d}x = \frac{\sin(Qr)}{Qr}. $$ {#eq:rdf-mean-wave}
:::

@fig:rdf-pair-wave cho thấy hàm này. Nó bằng một ở ngay chùm tia, xuống dưới số không, và có cái đỉnh đầu tiên ở $Qr = 7{,}73$. Rồi nó tắt dần. Vậy một khoảng cách cho một vòng, sau đó là những vòng yếu hơn.

::: figure fig:rdf-pair-wave {fig=p6-11-one-distance-one-ring width=0.9}
Trung bình trên mọi hướng của một cặp, $\sin(Qr)/(Qr)$, tính ra. Thung lũng đầu tiên ở 4,49 và đỉnh đầu tiên ở 7,73.
:::

::: example ex:rdf-ring-of-a-pair (Vòng phải nằm ở đâu)
Hai láng giềng trong nước cách nhau 0,28 nm. Tia X có bước sóng 0,100 nm. Vòng nằm ở đâu?

$Q = 7{,}73/0{,}28\ \mathrm{nm} = 27{,}6$ trên nm. Khi đó $\sin\theta = Q\lambda/(4\pi) = 0{,}220$, và $\theta = 12{,}7°$. Vòng đứng ở $2\theta = 25{,}4°$ tính từ chùm tia.

Đường cong đo được có một đỉnh ở 29,5 trên nm, và một đỉnh nữa ở 21,0. Vậy cặp láng giềng gần nhất là một phần của câu chuyện. Nó không phải là cả câu chuyện, vì còn có những láng giềng ở xa hơn.
:::

## Mọi cặp, và đường trở về {#sec:rdf-way-back}

Bây giờ hãy cộng tất cả các cặp. Trong mỗi lớp, một phân tử có $4\pi r^2\rho\,g(r)\,\mathrm{d}r$ láng giềng, và mỗi láng giềng cho sóng của @eq:rdf-mean-wave. Hãy trừ đi phần mà một chất rải đều sẽ cho, vì phần này chỉ đi thẳng vào chùm tia. Cái còn lại gọi là *thừa số cấu trúc*:
$$ S(Q) = 1 + 4\pi\rho\int_0^\infty r^2\,\bigl(g(r) - 1\bigr)\,\frac{\sin(Qr)}{Qr}\,\mathrm{d}r. $$ {#eq:rdf-s-of-q}

(Nó không liên quan gì đến entropy. Lần nào chúng tôi cũng viết nó kèm $(Q)$.) Và bây giờ là tin vui. Tập F1 đã dạy bạn một công cụ tách một tiếng ngân ra thành các âm (@def:wav-fourier). Cũng công cụ ấy dùng được cho một đường cong của các khoảng cách. Nó còn chạy ngược lại được:
$$ g(r) = 1 + \frac{1}{2\pi^2\rho}\int_0^\infty Q^2\,\bigl(S(Q) - 1\bigr)\,\frac{\sin(Qr)}{Qr}\,\mathrm{d}Q. $$ {#eq:rdf-back}
*Từ những vòng trên màn đến những khoảng cách trong cốc.* Không ai phải đoán trước một cấu trúc nào.

::: figure fig:rdf-from-rings {fig=p6-11-from-rings-to-g width=1}
Nước ở 20 °C. Trái: $S(Q)$ đo được. Phải: $g(r)$ của các tác giả, và đường mà chương trình của chúng tôi làm từ đường cong bên trái bằng @eq:rdf-back. Dữ liệu của [@benmorewater2019], CC BY 4.0, đã đổi đơn vị.
:::

Chúng tôi đã thử (@fig:rdf-from-rings). Đường cong bên trái là đo được. Bên phải có hai đường: một của các tác giả, và một của chương trình chúng tôi làm từ đường bên trái. Đỉnh ở 0,280 nm trong đường của họ và ở 0,282 nm trong đường của chúng tôi. Nhưng đỉnh của chúng tôi cao 2,2, còn của họ cao 2,6. Ai sai?

Không ai cả. Tích phân đòi $Q$ đi đến vô cùng, còn máy đo dừng ở 202 trên nm. Nếu cắt ngang cái tổng ở đó, bạn được những gợn sóng giả nhỏ trên đường cong. (Hãy nhìn chỗ 0,23 nm: cả hai đường đều có một ngọn đồi nhỏ ở nơi không phân tử nào có thể đứng.) Nếu cho nó tắt dần, như chúng tôi đã làm, thì sóng giả mất đi, còn đỉnh thấp xuống và rộng ra. Các tác giả đã xử lí theo cách khác. *Vậy vị trí của một đỉnh thì chắc, còn chiều cao của nó kém chắc hơn.* Nếu bạn đọc thấy một đỉnh trong chất lỏng "cao 2,6", hãy hỏi họ đã đi từ $Q$ đến $r$ ra sao.

## Mỗi thí nghiệm nhìn thấy gì {#sec:rdf-who-sees-what}

| | nhìn thấy | không nhìn thấy |
| ---------------- | --------------------------------------- | -------------------------------------- |
| tia X | electron, nên chủ yếu là các nguyên tử nặng | hydrogen, gần như không |
| neutron | hạt nhân, cả hạt nhân của hydrogen | electron |
| một mô hình được đếm | từng tâm, ở từng khoảnh khắc | đường cong của cặp có đúng hay không |

Table: Hai phép đo và một mô hình.

Tia X gặp các electron của nguyên tử. Trong nước, gần như tất cả electron ở quanh oxygen. Vậy đường cong của chương này là đường cong từ oxygen đến oxygen. Neutron thì gặp các hạt nhân, và với chúng hydrogen không hề yếu. Hydrogen nặng cho một tín hiệu khác với hydrogen nhẹ, dù hoá học của chúng gần như nhau [@wikipedianeutrondiffraction2026]. Dùng cả hai, người ta tìm ra các nguyên tử hydrogen nằm ra sao.

Argon của Mục 3 do Yarnell và các cộng sự đo bằng neutron, năm 1973 [@yarnell1973]. Họ cũng gặp những gợn sóng giả, và họ dùng điều mà họ biết chắc: *bên trong một nguyên tử không có nguyên tử thứ hai*. Vậy gợn sóng nào ở $r$ nhỏ cũng phải là giả. Họ đặt chúng bằng không, quay lại với các vòng, và làm đi làm lại như thế cho đến khi không còn gì giả. Năm 2025, những người khác lấy lại chính các vòng ấy [@sullivan2025]. Họ tìm tất cả các đường cong khớp với các vòng, bằng không ở bên trong nguyên tử, và tiến đến một ở xa. Trung bình của các đường cong này là đường của chúng ta trong @fig:rdf-parts, và độ phân tán của chúng là dải xám. Hai cách cho ra gần như cùng một đường cong. (Chúng tôi đã đọc một phần bài báo năm 2025. Những gì chúng tôi nói về bài năm 1973 là lấy từ đó.)

::: check chk:rdf-soft-ring
1. @fig:rdf-check-soft-ring có hai hình từ nước, ở 293 K và ở 244 K. Loại thứ hai là nước vẫn còn lỏng ở nhiệt độ thấp hơn điểm đông đặc rất nhiều. Hình nào là của nước nào?
2. Một chất lỏng được làm ấm, và các láng giềng của nó ra xa nhau. Vòng đi vào trong hay đi ra ngoài?
3. Vì sao chất lỏng không cho những điểm riêng rẽ, dù bạn đợi bao lâu?
:::

::: figure fig:rdf-check-soft-ring {fig=p6-11-check-soft-ring width=1}
Cho câu hỏi thứ nhất. Độ đậm nhạt của cả hai hình theo các đường cong đo được của [@benmorewater2019].
:::

---
title: Cuộc đua chia phần
source: content/P9-photochemistry/02-a-map-after-the-flash/03-a-race-with-shares.md
source_hash: 15d2cb29
translator: agent:vi-2026-12
reviewed_by: ""
---

Một con số tốc độ phải có một ý nghĩa thì mới dùng được. Lấy $k_\mathrm{f} = 2 \times 10^{8}\ \mathrm{s^{-1}}$, tốc độ mà một phân tử nào đó phát ra ánh sáng của mình. Nó nói gì về *một* phân tử?

Nó nói xác suất lớn đến đâu. Trong một khoảng thời gian đủ ngắn, xác suất phát sáng bằng tốc độ nhân với thời gian. Trong một phần mười nanô giây, xác suất ấy là

$$ (2 \times 10^{8}\ \mathrm{s^{-1}})(1 \times 10^{-10}\ \mathrm{s}) = \qty{0.02}{} . $$

Trong một trăm phân tử, hai phân tử phát sáng trong một phần mười nanô giây kế tiếp. Những phân tử khác chờ, và trong một phần mười sau đó, xác suất lại là hai trên một trăm. Một phân tử không mệt đi, và nó không nhớ mình đã chờ bao lâu. Bạn đã biết quy tắc này. Đó là quy tắc của phản ứng bậc nhất (@eq:fas-first-order).

## Một căn phòng có ba cánh cửa {#sec:jab-three-doors}

Bây giờ hãy cho phân tử mọi lối ra khỏi bậc thấp nhất của S₁. Hãy hình dung một căn phòng đầy người nhắm mắt đi quanh. Căn phòng có ba cánh cửa. Người ta hay gặp một cánh cửa rộng, và ít gặp một cánh cửa hẹp. Không ai *chọn* cửa. Mỗi người đi ra qua cánh cửa mà mình gặp đầu tiên.

Độ rộng của các cánh cửa là các hằng số tốc độ:

- $k_\mathrm{f}$ cho sự phát sáng,
- $k_\mathrm{ic}$ cho sự mất năng lượng không có ánh sáng,
- $k_\mathrm{isc}$ cho sự lật spin.

::: figure fig:jab-streams {fig=p9-02-streams-with-widths width=1 interactive=streams-with-widths}
Các hằng số tốc độ vẽ thành độ rộng của ba dòng chảy rời S₁. Các độ rộng cộng lại bằng độ rộng của dòng đi vào. Trên trang web, bạn thay đổi từng dòng và đọc các phần và thời gian sống.
:::

Còn hai câu hỏi. Bao nhiêu phần đi ra qua mỗi cánh cửa? Và mất bao lâu thì căn phòng trống?

::: derivation der:jab-shares (Các phần và thời gian, từ các hằng số tốc độ) {lean="none: nghiệm của một định luật bậc nhất và hai phép chia"}
**Ta muốn gì.** $N$ phân tử nằm ở bậc thấp nhất của S₁. Mỗi phân tử có thể rời đi theo nhiều lối với các hằng số tốc độ $k_1, k_2, k_3, \dots$ Phần đi theo lối $i$ là bao nhiêu, và $N$ giảm như thế nào?

**Bước 1. Các xác suất cộng lại.** Trong một khoảng thời gian ngắn $\mathrm{d}t$, xác suất đi theo lối 1 là $k_1\,\mathrm{d}t$, xác suất đi theo lối 2 là $k_2\,\mathrm{d}t$, và cứ thế. Một phân tử chỉ đi được theo một lối. Vậy xác suất rời đi, theo bất kì lối nào, là tổng của chúng, và
$$ \frac{\mathrm{d}N}{\mathrm{d}t} = -(k_1 + k_2 + k_3 + \dots)\,N . $$ {#eq:jab-all-ways}

**Bước 2. Một sự suy giảm.** Đây là một định luật bậc nhất với *một* hằng số, là tổng ấy. Nghiệm của nó là
$$ N = N_0\,\mathrm{e}^{-t/\tau}, \qquad \frac{1}{\tau} = \sum_j k_j . $$ {#eq:jab-decay}

**Bước 3. Chia.** Trong mỗi khoảng thời gian ngắn, lối $i$ lấy đi $k_iN\,\mathrm{d}t$ phân tử, và mọi lối cùng nhau lấy đi $\left(\sum_j k_j\right) N\,\mathrm{d}t$. Hãy chia số thứ nhất cho số thứ hai. $N$ và $\mathrm{d}t$ mất đi, và phần ấy như nhau ở mọi thời điểm:
$$ \Phi_i = \frac{k_i}{\sum_j k_j} . $$ {#eq:jab-shares}

**Kiểm tra.** Cộng mọi phần lại. Tử số trở thành chính cái tổng ở mẫu số, và bạn được 1. Không mất phân tử nào.
:::

Phần $\Phi_\mathrm{f}$ là *hiệu suất lượng tử* của sự phát sáng (@def:glw-quantum-yield). Câu trả lời cho "trong một trăm photon, bao nhiêu đã thành ánh sáng?" là một hằng số tốc độ chia cho tổng của mọi hằng số tốc độ. Không ai tính được nó từ $k_\mathrm{f}$ nếu thiếu các hằng số khác.

Đây là con số thứ nhất trong hai con số quan trọng của một phân tử kích thích. Con số thứ hai đứng ở bước 2.

::: definition def:jab-lifetime (Thời gian sống của một trạng thái kích thích) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Thời gian sống của một trạng thái kích thích** là $\tau = 1/\sum_j k_j$, với hằng số tốc độ của mọi lối ra. Đó là thời gian để số phân tử kích thích giảm xuống còn $1/\mathrm{e}$, tức 0,368. Đó cũng là thời gian trung bình mà một phân tử chờ.
:::

Thời gian sống không phải là [[half-life|chu kì bán huỷ]]. Sau một chu kì bán huỷ còn lại 0,5, sau một thời gian sống còn 0,368. Chu kì bán huỷ ngắn hơn: $t_{1/2} = 0{,}693\,\tau$.

::: example ex:jab-three-ways (Ba lối ra)
*Câu hỏi.* Một chất màu chúng tôi tự nghĩ ra có $k_\mathrm{f} = 2 \times 10^{8}$, $k_\mathrm{isc} = 1 \times 10^{7}$ và $k_\mathrm{ic} = 3 \times 10^{8}\ \mathrm{s^{-1}}$. Một trăm phân tử kích thích sẽ ra sao, và mất bao lâu?

*Đoán trước đã.* Sự phát sáng và sự mất có cỡ như nhau, còn sự lật spin nhỏ hơn nhiều. Vậy gần một nửa sẽ phát sáng, và nhiều nhất là vài phần trăm trở thành triplet.

*Tính.* Tổng là $(2 + 0{,}1 + 3) \times 10^{8} = 5{,}1 \times 10^{8}\ \mathrm{s^{-1}}$. Các phần là

$$ \Phi_\mathrm{f} = \frac{2}{\qty{5.1}{}} = \qty{0.39}{}, \qquad \Phi_\mathrm{isc} = \frac{\qty{0.1}{}}{\qty{5.1}{}} = \qty{0.02}{}, \qquad \Phi_\mathrm{ic} = \frac{3}{\qty{5.1}{}} = \qty{0.59}{} . $$

Thời gian sống là $1/(5{,}1 \times 10^{8}\ \mathrm{s^{-1}}) = 1{,}96 \times 10^{-9}$ s, khoảng 2 ns.

*Kiểm tra.* Trong một trăm phân tử, 39 cho ánh sáng, 2 thành triplet và 59 làm ấm cái cốc. Tổng là 100.
:::

## Mọi cánh cửa, một đồng hồ {#sec:jab-one-clock}

Hãy nhìn lại bước 2, vì nó có một hệ quả làm phần lớn mọi người ngạc nhiên. Ba sản phẩm *không* xuất hiện với ba tốc độ khác nhau. Chỉ có một $\tau$. Ánh sáng, nhiệt và các triplet đều tăng theo cùng một đồng hồ. Chúng chỉ khác nhau ở chỗ dừng lại.

::: figure fig:jab-decay {fig=p9-02-decay-with-three-ways width=1}
Chất màu của @ex:jab-three-ways sau một ánh chớp, một mô hình. Các phân tử kích thích giảm với thời gian sống 1,96 ns. Ba sản phẩm tăng cũng theo 1,96 ns ấy và dừng ở 0,39; 0,59 và 0,02.
:::

Điều này rất có ích. Một nhà hoá học muốn biết S₁ sống bao lâu chỉ cần canh một cánh cửa. Ánh sáng là cánh cửa dễ canh nhất.

Bây giờ hãy thay đổi một cánh cửa và nhìn những cánh cửa khác.

::: figure fig:jab-shares-bars {fig=p9-02-shares-add-up width=1}
Bốn bộ hằng số tốc độ và các phần của chúng. Trong mỗi thanh, tổng là 1. Đầu tiên là chất màu của ví dụ, rồi sự phát sáng nhanh gấp đôi, rồi sự mất nhanh gấp mười, và cuối cùng sự lật spin nhanh hơn nhiều. Thời gian sống ghi ở cuối mỗi thanh. Một mô hình.
:::

Ở thanh thứ ba chỉ có sự mất thay đổi. Phân tử phát sáng với cùng $k_\mathrm{f}$ như trước, thế mà phần phát sáng đã giảm từ 0,39 xuống 0,06. Sự phát sáng không chậm đi. *Nó đã thua cuộc đua.* Khi một giáo viên viết "dung dịch dập tắt sự phát sáng", gần như lúc nào cũng là chuyện này.

## Hai lỗ trong một cái xô {#sec:jab-two-holes}

Bây giờ hãy lấy dự đoán của bạn ở đầu chương ra. Hai lối ra, mỗi lối nếu mở một mình là 10 ns. Với cả hai lối, phân tử sống bao lâu?

Mỗi lối có $k = 1/(10\ \mathrm{ns}) = 0{,}1\ \mathrm{ns^{-1}}$. Tổng là $0{,}2\ \mathrm{ns^{-1}}$, và $\tau$ là 5 ns.

::: misconception mis:jab-two-ways-double (Hai lối ra cho phân tử nhiều thời gian gấp đôi)
*Vì sao người ta nghĩ vậy.* Ta cộng những gì ta thấy, và ở đây ta thấy hai khoảng thời gian 10 ns.

*Sai ở đâu* (@sec:jab-two-holes). Các thời gian không cộng lại. Các tốc độ cộng lại. Một lỗ thứ hai trong cái xô không bao giờ làm nước ở lại lâu hơn.

*Một phép thử.* Hãy đóng dần lối thứ hai bằng cách làm nó chậm đi: 10 ns, 100 ns, 1000 ns. Thời gian sống phải tiến gần đến 10 ns của lối thứ nhất. Quy tắc $1/\tau = 1/10 + 1/1000$ cho 9,90 ns. Tổng các thời gian sẽ cho 1010 ns.
:::

::: figure fig:jab-bucket {fig=p9-02-two-holes-in-a-bucket width=1}
Ba cái xô với lượng nước như nhau. Bên trái có một lỗ, ở giữa có một lỗ cùng cỡ, và bên phải có cả hai lỗ. Cái xô bên phải cạn trước. Hình vẽ minh hoạ.
:::

Trong đó có một quy tắc mà bạn dùng được không cần máy tính. *Thời gian sống luôn ngắn hơn thời gian của lối nhanh nhất.* Nếu một lối cần 1 ns, trung bình không phân tử nào trong cốc sống lâu hơn 1 ns, bất kể các lối khác làm gì.

::: check chk:jab-two-ways-out
@fig:jab-check-two-ways cho thấy một trạng thái có hai lối ra. Một dòng rộng gấp ba lần dòng kia. Dòng rộng là sự phát sáng.

1. Hai phần là bao nhiêu?
2. Nếu mở một mình, lối hẹp có thời gian là 12 ns. Thời gian sống của trạng thái là bao nhiêu?
3. Có người làm dòng rộng rộng gấp đôi. Trong khoảnh khắc đầu tiên, *số phân tử mỗi giây* đi theo lối hẹp có thay đổi không? Phần của lối hẹp có thay đổi không?
:::

::: figure fig:jab-check-two-ways {fig=p9-02-check-two-ways-out width=0.9}
Cho @chk:jab-two-ways-out. Các độ rộng vẽ đúng tỉ lệ, 3 với 1.
:::

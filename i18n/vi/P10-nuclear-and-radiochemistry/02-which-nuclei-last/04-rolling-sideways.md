---
title: Lăn sang bên
source: content/P10-nuclear-and-radiochemistry/02-which-nuclei-last/04-rolling-sideways.md
source_hash: c29a5257
translator: agent:vi-2026-12
reviewed_by: ""
---

Technetium-99 có 43 proton và 56 neutron. Ruthenium-99 có 44 và 55. Chúng có cùng số hạt, và khối lượng của chúng chênh nhau một phần 300 000. Bậc nhỏ này quyết định rằng một loại biến đổi còn loại kia ở lại. *Làm sao đọc được một bậc như thế, và nó chỉ về lối nào?*

## Một neutron biến thành proton {#sec:nls-beta-decay}

Ở bên phải dải, một hạt nhân thừa một neutron. Trong **phân rã beta**, β⁻, neutron này biến thành proton. Đúng lúc ấy một electron được tạo ra, và cùng với nó là một phản neutrino, $\bar\nu$. Cả hai bay đi.

$$^{99}_{43}\mathrm{Tc} \longrightarrow {}^{99}_{44}\mathrm{Ru} + \mathrm{e}^- + \bar\nu$$

::: figure fig:nls-inside-beta {fig=p10-02-inside-a-beta-decay width=1}
Phân rã beta. Trước: một neutron trong một hạt nhân thừa neutron. Sau: một proton ở chỗ của nó, và hai hạt nhẹ đang bay đi. Số khối vẫn thế, số proton tăng thêm một.
:::

Các điện tích khớp nhau. Trước đó có 43 điện tích dương. Sau đó có 44, cùng một electron. Số khối không đổi, vì electron được tính là không.

Bao nhiêu năng lượng thoát ra? Hãy lấy khối lượng của cả *nguyên tử*. Nguyên tử technetium có 43 electron. Nguyên tử ruthenium có 44, và bây giờ có thêm đúng một electron: electron vừa bay đi. Vì vậy các electron triệt tiêu nhau, và quy tắc rất ngắn:

$$Q_{\beta^-} = (m_\text{mẹ} - m_\text{con})\,c^2 .$$

*Nguyên tử mẹ nặng hơn nguyên tử con.* Toàn bộ điều kiện chỉ có vậy.

Năng lượng chia cho hai hạt nhẹ, và phần chia mỗi lần phân rã một khác. Vì thế các electron của technetium-99 không có cùng một năng lượng. Chúng có đủ mọi năng lượng từ không đến 0,30 MeV. Suốt nhiều năm đây là một câu đố, vì có vẻ như một phần năng lượng bị thiếu. Năm 1930 Wolfgang Pauli đề xuất hạt thứ hai, một hạt mà chưa ai từng thấy. Người ta tìm ra nó vào năm 1956 [@wikipediabetadecay2026].

## Cắt ngang một thung lũng {#sec:nls-parabola}

Khối lượng của các nuclit đồng khối gần như bằng nhau, và những con số dài thì khó so sánh. Vì vậy các bảng cho một con số ngắn, *độ dư khối lượng*. Đó là khối lượng tính bằng u trừ đi số khối, viết thành năng lượng theo MeV. Theo định nghĩa, carbon-12 có giá trị không. Con số càng thấp, hạt nhân nằm càng sâu. *Hiệu của hai độ dư khối lượng trong một hàng đồng khối chính là $Q$.*

::: example ex:nls-mass-99 (Xuống một sườn dốc)
*Câu hỏi.* Nuclit nào có số khối 99 là bền, và các nuclit khác đi tới đó như thế nào?

*Các con số* [@wang2021b; @iaealivechart2026].

| Nuclit | Proton | Độ dư khối lượng, MeV | Chu kì bán rã |
| :--- | ---: | ---: | ---: |
| zirconium-99 | 40 | −77,617 | 2,1 s |
| niobium-99 | 41 | −82,335 | 15,0 s |
| molybdenum-99 | 42 | −85,970 | 65,9 h |
| technetium-99 | 43 | −87,328 | 211 100 năm |
| **ruthenium-99** | 44 | −87,625 | bền |
| rhodium-99 | 45 | −85,585 | 16,1 ngày |
| palladium-99 | 46 | −82,183 | 21,4 phút |

*Các bước.* Từ niobium sang molybdenum, $-82{,}335 - (-85{,}970) = 3{,}63$ MeV thoát ra. Các bước tiếp theo cho 1,36 và 0,30 MeV. Rồi đến ruthenium. Thêm một bước nữa sang rhodium sẽ tốn 2,04 MeV, nên bước ấy không đến. Từ phía bên kia, các bước cho 3,40 và 2,04 MeV.

*Nhìn lại.* Cả hai phía đều kết thúc ở ruthenium. Nó là nuclit bền duy nhất có số khối 99. Các bước cuối là nhỏ nhất, và cũng là chậm nhất: vài giây, rồi vài ngày, rồi 200 000 năm.
:::

::: figure fig:nls-mass-99 {fig=p10-02-parabola-of-mass-99 width=1 interactive=parabola-of-mass-99}
Thung lũng cắt ngang ở số khối 99. Mỗi điểm là một độ dư khối lượng đã đo [@wang2021b]. Đường cong là một parabol đi qua các điểm, một mô hình.
:::

Vì sao là parabol? Hai phần của năng lượng phụ thuộc vào tỉ lệ proton. Lực đẩy tăng theo bình phương số proton. Và hai cái thang càng lệch nhau thì càng tốn, cũng theo một bình phương. Tổng của hai bình phương như vậy là một parabol. Nó có một đáy.

Bản đồ cũng nói thế. Với mỗi số khối lẻ, bảng có *nhiều nhất một* nuclit bền. Có 244 nuclit bền, và trong đó không có một cặp đồng khối nào có số khối lẻ.

Quy tắc này tốt đến đâu? Hãy lấy nuclit có khối lượng thấp nhất cho mỗi số khối, rồi so với kiểu biến đổi đầu tiên ghi trong bảng. Chỉ có năm nuclit không đi về đáy ấy mà lại đi ra xa nó, và cả năm đều đứng cách đáy một ô: chlorine-36 (clo), kali-40, bạc-108, promethium-146 và americium-242. Lát nữa bạn sẽ gặp kali-40. Cả năm đều có số proton lẻ và số neutron lẻ, và @sec:nls-pairs sẽ giải thích chúng.

## Không bền không có nghĩa là hỏng {#sec:nls-not-broken}

Technetium-99 bị làm sao? Chẳng sao cả. Mỗi hạt của nó được giữ bằng 8,61 MeV, nhiều hơn ở chì-208, một nuclit bền. Nó có một láng giềng thấp hơn, thế thôi.

::: figure fig:nls-three-hills {fig=p10-02-three-hills-and-a-valley width=1}
Ba quả cầu. Quả thứ nhất nằm ở đáy thung lũng. Quả thứ hai nằm trên sườn dốc và lăn. Quả thứ ba nằm trong một hõm trên cao: có một chỗ thấp hơn, nhưng ở giữa có một bức tường. Cả ba quả cầu đều nguyên vẹn.
:::

Quả thứ ba là quả cần nhớ. Có một chỗ thấp hơn, vậy mà rất lâu vẫn không có gì xảy ra. Trong chương này, đường xuống có thể lâu vì bậc quá nhỏ, như với technetium, hoặc vì có một bức tường chắn giữa, như ở @sec:nls-wall.

## Phía bên kia: hai lối về {#sec:nls-other-side}

Ở bên trái dải, một hạt nhân thừa một proton. Proton này phải biến thành neutron, và một điện tích dương phải ra đi. Có hai lối.

*Positron.* Hạt nhân phát ra một positron, β⁺, hạt đối ứng của electron, mang điện dương (@sec:dec-three-kinds). Lối này có giá. Hãy đếm các electron: nguyên tử con có ít hơn nguyên tử mẹ một electron. Vậy thừa ra một electron, và một positron đã được tạo ra. Đó là hai khối lượng electron, 1,022 MeV:

$$Q_{\beta^+} = (m_\text{mẹ} - m_\text{con})\,c^2 - \qty{1.022}{}\ \mathrm{MeV}.$$

*Sự bắt.* Hạt nhân cũng có thể thu vào một electron của chính nguyên tử mình. Khi ấy không phải tạo ra gì ngoài một neutrino, và nguyên tử mẹ chỉ cần nặng hơn nguyên tử con.

::: definition def:nls-electron-capture (Sự bắt electron) {lean="none: một định nghĩa"}
Trong **sự bắt electron**, một hạt nhân thu vào một electron của chính nguyên tử mình, thường là từ lớp trong cùng. Một proton biến thành neutron, và một neutrino bay ra:
$$^{7}_{4}\mathrm{Be} + \mathrm{e}^- \longrightarrow {}^{7}_{3}\mathrm{Li} + \nu .$$
:::

::: figure fig:nls-capture {fig=p10-02-a-nucleus-takes-an-electron width=1}
Sự bắt electron. Bên trái, một electron của lớp trong bị thu vào. Bên phải, một electron lớp ngoài rơi vào chỗ trống, và một tia X bay ra. Hình vẽ không theo tỉ lệ.
:::

Làm sao thấy được việc này, nếu chỉ có một neutrino bay đi? Nhờ những gì đến sau đó. Lớp trong có một chỗ trống, và một electron lớp ngoài rơi vào đó. Nguyên tử phát ra một tia X, và năng lượng của tia này là của nguyên tố *con*. Luis Alvarez báo cáo sự bắt đầu tiên vào năm 1937, ở vanadium-48 [@wikipediaelectroncapture2026].

Đây là một điểm mà hạt nhân và hoá học chạm nhau. Hạt nhân lấy thứ mà lớp vỏ electron đưa ra.

Beryllium-7 và lithium-7 chênh nhau 0,862 MeV. Con số này nhỏ hơn 1,022 MeV, nên lối positron bị đóng, và sự bắt là lối duy nhất. Nếu có hơn 1,022 MeV thì cả hai lối đều mở, và các bảng in chúng chung với nhau. Trên bản đồ của chúng ta, cả hai đều màu tím.

## Kali đi cả hai lối {#sec:nls-both-ways}

::: example ex:nls-potassium (Hai con của một mẹ)
*Câu hỏi.* Kali-40 nằm giữa argon-40 và calcium-40. Nó đi về đâu?

*Các con số.* Độ dư khối lượng là −35,040 MeV cho argon, −33,535 MeV cho kali và −34,846 MeV cho calcium.

*Các bước.* Kali nằm cao hơn cả hai. Sang calcium là $-33{,}535 + 34{,}846 = 1{,}31$ MeV, theo lối xanh dương. Sang argon là $-33{,}535 + 35{,}040 = 1{,}50$ MeV (tính từ các khối lượng chưa làm tròn), theo lối tím.

*Điều đã đo.* Trong 100 hạt nhân, 89 thành calcium và 11 thành argon [@iaealivechart2026]. Chu kì bán rã là 1,25 tỉ năm.

*Nhìn lại.* Bậc *lớn hơn* lại có phần *nhỏ hơn*. Vậy $Q$ cho biết những lối nào mở, mà không cho biết mỗi lối nhanh đến đâu. Chuyện đó có những lí do khác, và chúng nằm bên trong các hạt nhân.
:::

::: figure fig:nls-potassium {fig=p10-02-potassium-goes-both-ways width=1}
Ba nuclit đồng khối có số khối 40. Kali-40 nằm cao nhất và bên nào cũng có lối xuống. Các con số cạnh mũi tên là tỉ lệ và năng lượng.
:::

Phân rã này đã để lại một dấu vết mà bạn hít thở được. Gần một phần trăm không khí là argon, và 99,6 phần trăm trong đó là argon-40. Hầu như toàn bộ số ấy từng là kali trong đá của Trái Đất [@wikipediaargon2026]. Ở Chương 3, chính phân rã này trở thành một chiếc đồng hồ.

Trong hình còn một điều nữa. Calcium-40 nằm *cao hơn* argon-40, cao hơn 0,19 MeV. Muốn tới đó, nó phải đổi hai proton cùng một lúc, vì lối đi qua kali là lối lên dốc. Chưa ai thấy điều này, và bảng gọi calcium-40 là bền. Nó chính là quả cầu thứ ba.

## Vì sao các neutron của bạn ở lại {#sec:nls-neutrons-stay}

Một neutron tự do nặng hơn một nguyên tử hydrogen (hiđro) 0,782 MeV. Vì thế nó biến đổi, với chu kì bán rã 614 giây. Cơ thể bạn đầy neutron. Sao chúng không biến hết thành proton?

Vì một neutron trong hạt nhân không tự do. Hãy nhìn helium-4 (heli). Nếu một neutron của nó biến thành proton, kết quả sẽ là lithium-4, có ba proton và một neutron. Proton mới sẽ thấy các chỗ thấp đã có người ngồi. Các khối lượng cho biết việc này tốn 22,9 MeV. Có 0,78 MeV thì quá ít để trả.

Vậy câu hỏi không bao giờ là "neutron có nặng hơn proton không?". Câu hỏi là "*hạt nhân* này có nặng hơn láng giềng của nó không?". Cái cân đo cả nguyên tử, và khối lượng của chúng giữ câu trả lời.

::: check chk:nls-which-way
::: figure fig:nls-check-way {fig=p10-02-check-which-way width=1}
Các nuclit đồng khối có số khối 61. Một điểm được đánh dấu.
:::

1. Đọc trên @fig:nls-check-way xem nuclit nào có số khối 61 là bền.
2. Nuclit được đánh dấu đi theo lối nào? Nêu tên nuclit con.
3. Độ dư khối lượng của đồng-61 và nickel-61 là −61,984 và −64,222 MeV. Lối có positron có mở không? Khi ấy còn lại bao nhiêu năng lượng cho các hạt?
4. Tritium, hydrogen-3, có độ dư khối lượng 14,950 MeV và helium-3 có 14,931 MeV. Loại nào trong hai loại là bền? So với bậc của đồng-61 thì bậc này lớn đến đâu?
:::

*Nhìn lại.* Các nuclit đồng khối tạo thành một thung lũng, và bạn thấy nó khi vẽ độ dư khối lượng lên đồ thị. Từ phía bên phải, một hạt nhân đi theo kiểu β⁻; từ bên trái, theo kiểu β⁺ hoặc bắt electron. Điều kiện là nguyên tử mẹ nặng hơn. Có một láng giềng thấp hơn nghĩa là "nó có thể", chứ không phải "nó làm ngay". Mọi bước này đều giữ nguyên số khối. Ở những hạt nhân nặng nhất còn một lối ra khác.

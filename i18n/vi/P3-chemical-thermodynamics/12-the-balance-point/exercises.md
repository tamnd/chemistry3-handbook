---
title: Bài tập
source: content/P3-chemical-thermodynamics/12-the-balance-point/exercises.md
source_hash: caa16aac
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cần $R = \qty{8.314}{J/(K mol)}$, $RT = \qty{2.479}{kJ/mol}$ ở 25 °C và $\qty{8.314}{kJ/mol}$ ở 1000 K. Trước khi tính, hãy nói điểm thấp nhất phải nằm ở phía nào của điểm giữa. Mọi phản ứng ở đây đều xảy ra trên giấy.

## Những bước đầu {#sec:ext-short-ones}

::: exercise exr:ext-three-constants {level=1 kind=computation}
Ở 25 °C, ba phản ứng của các chất khí có những $\Delta G^\circ$ sau: $\ce{N2O4 <=> 2NO2}$ có +4,73 kJ/mol, $\ce{CO + H2O <=> CO2 + H2}$ có −28,64 kJ/mol, và $\ce{N2 + O2 <=> 2NO}$ có +173 kJ/mol. Hãy tính $K$ cho từng phản ứng. Ở phản ứng thứ ba, máy tính bỏ túi của bạn có thể không chịu giúp. Làm sao để vẫn có được luỹ thừa của mười?
:::

::: exercise exr:ext-which-valley {level=1 kind=data}
@fig:ext-problem-which-valley có bốn đường cong của các phản ứng A ⇌ B ở 25 °C. Các hằng số, xếp lẫn lộn, là 0,20; 0,55; 1,8 và 5,0. Hằng số nào thuộc về đường cong nào? Bạn làm được mà không cần máy tính bỏ túi.
:::

::: figure fig:ext-problem-which-valley {fig=p3-12-problem-which-valley width=1}
Dùng cho @exr:ext-which-valley. Bốn phản ứng A ⇌ B, tổng cộng một mol, mỗi đường cong tính từ A tinh khiết.
:::

::: exercise exr:ext-salt-in-three-rooms {level=1 kind=context}
Muối copper(II) sulfate màu xanh lam, $\ce{CuSO4*5H2O}$, để hở nhiều tháng trong ba căn phòng ở 25 °C. Độ ẩm là 50, 25 và 10 phần trăm. Muối có năm nước và muối có ba nước cân bằng với nhau ở 33 phần trăm, muối có ba nước và muối có một nước ở 22 phần trăm. Phân tử nước cuối cùng chỉ đi khi độ ẩm xuống đến 0,04 phần trăm. Cuối cùng, bạn thấy muối nào trong mỗi phòng? Từ nào trong câu hỏi dễ đưa đến một câu trả lời sai?
:::

## Hai ý {#sec:ext-two-ideas}

::: exercise exr:ext-ammonia-error {level=2 kind=data}
Với khí ammonia ở 298,15 K, các bảng JANAF cho $\Delta_\mathrm{f}G^\circ = \qty{-16.367}{kJ/mol}$ [@janaf1998]. Uỷ ban CODATA cho nhiệt tạo thành của nó một sai số ±0,35 kJ/mol [@cox1989], và ta lấy luôn số ấy cho năng lượng Gibbs. Hãy tính $K$ cho $\ce{N2 + 3H2 <=> 2NH3}$, và nó nằm giữa hai giá trị nào. Bạn sẽ in ra bao nhiêu chữ số của $K$?
:::

::: exercise exr:ext-valley-to-table {level=2 kind=data views=true}
@fig:ext-problem-valley-to-table là thung lũng của $\ce{N2O4 <=> 2NO2}$ với một mol $\ce{N2O4}$ ở 25 °C và áp suất không đổi 1 bar. Hãy đọc điểm thấp nhất. Biến hình vẽ thành một bảng có lượng chất, phần mol và áp suất riêng phần của cả hai khí ở đó. Tính $K$ từ bảng của bạn. Đầu bên phải của đường cong cho bạn một giá trị thứ hai của $K$. Hai giá trị có khớp nhau trong phạm vi bạn đọc được không?
:::

::: figure fig:ext-problem-valley-to-table {fig=p3-12-problem-valley-to-table width=1}
Dùng cho @exr:ext-valley-to-table. Năng lượng Gibbs của hỗn hợp tạo thành từ một mol $\ce{N2O4}$, tính từ khí tinh khiết.
:::

::: exercise exr:ext-one-in-a-glass {level=2 kind=estimation}
Phản ứng A ⇌ B có $K = 10^{-30}$. Một cái cốc đựng 0,01 mol A. Khi cân bằng, có bao nhiêu phân tử B? Một con số như thế có thể có nghĩa gì? Bây giờ lấy $\ce{N2 + O2 <=> 2NO}$ với $K = 5 \times 10^{-31}$ và ước lượng số phân tử NO khi cân bằng trong một mét khối không khí ở 25 °C. Vì sao hai đáp số cách nhau xa đến vậy?
:::

::: exercise exr:ext-three-books {level=2 kind=derivation}
Ba cuốn sách cho hằng số của phản ứng tạo ammonia ở 25 °C là $5{,}4 \times 10^{5}$; 737 và $1{,}36 \times 10^{-3}$. Không cuốn nào in sai. Trước hết, hãy chứng tỏ rằng một phương trình nhân với một số $m$ thì có hằng số $K^m$. Dùng điều đó để tìm phương trình của mỗi cuốn sách. Trong ba con số, số nào cho bạn biết ammonia có được ưu tiên hay không mà không cần phương trình của nó?
:::

::: exercise exr:ext-copper-at-1200 {level=2 kind=computation}
Với $\ce{4Cu + O2 -> 2Cu2O}$, một bảng có $\Delta G^\circ$ là −249,8 kJ/mol ở 600 K và −191,0 kJ/mol ở 1000 K [@robie1995]. Hãy kẻ một đường thẳng qua cả hai rồi tính áp suất oxygen trên oxide ở 1200 K. Ở đó, chính bảng ấy có −162,4 kJ/mol. Đường thẳng của bạn làm áp suất sai bao nhiêu phần trăm? Ở 1200 K, trong chân không $10^{-7}$ bar, đồng có an toàn trước oxygen không?
:::

::: exercise exr:ext-two-starts {level=2 kind=derivation}
Một phản ứng của các khí lí tưởng có hằng số $K_p$ với trạng thái chuẩn 1 bar và $K_c$ với trạng thái chuẩn 1 mol/L. Gọi $\Delta\nu$ là tổng của mọi $\nu_\mathrm{B}$. Hãy dẫn ra $K_c = K_p\,(p^\circ/c^\circ RT)^{\Delta\nu}$. Tính $K_c$ và $\Delta G^\circ$ của nó cho phản ứng tạo ammonia ở 25 °C với $K_p = 5{,}43 \times 10^5$. Rồi chứng tỏ bằng một dòng rằng $\Delta G$ của một hỗn hợp cho trước là như nhau theo cả hai cách đếm.
:::

::: exercise exr:ext-jar-with-salt {level=2 kind=context}
Một cái lọ kín một lít ở 25 °C, và không khí trong lọ khô. Trong ý nghĩ, ta cho vào đó 1,00 g copper(II) sulfate màu xanh lam có năm nước (249,7 g/mol). Lấy các độ ẩm ở @exr:ext-salt-in-three-rooms, và 0,0313 bar cho không khí no hơi nước. Trong lọ, độ ẩm lên đến bao nhiêu, và phần nào của muối đã biến đổi? Bây giờ lấy 0,020 g muối. @fig:ext-problem-wet-salt cho thấy độ ẩm trên muối phụ thuộc thế nào vào lượng nước nó còn giữ. Phần muối nhỏ này dừng ở đâu?
:::

::: figure fig:ext-problem-wet-salt {fig=p3-12-problem-wet-salt width=1}
Dùng cho @exr:ext-jar-with-salt. Độ ẩm trên copper(II) sulfate ở 25 °C, theo lượng nước còn lại cho một $\ce{CuSO4}$. Mỗi bậc thuộc về hai muối cùng có mặt.
:::

## Ba sao {#sec:ext-hard-ones}

::: exercise exr:ext-two-paths {level=3 kind=computation}
Methane và hơi nước được tạo thành từ $\ce{CO}$ và hydrogen: $\ce{CO + 3H2 <=> CH4 + H2O}$. Hãy tìm $K$ ở 1000 K bằng hai lối. *Lối 1:* cộng các năng lượng Gibbs. Bạn cần $\Delta G^\circ = \qty{+19.492}{kJ/mol}$ của $\ce{C + 2H2 <=> CH4}$ và −7,685 kJ/mol của $\ce{C + H2O <=> CO + H2}$. *Lối 2:* tưởng tượng một chất khí cân bằng với carbon rắn qua cả hai phản ứng, rồi ghép hai thương số lại. Ở lối 2 có carbon. $K$ của bạn có đúng trong một bình không có chút carbon nào không? Bạn sẽ đưa lối nào cho một người còn nghi ngờ điều đó?
:::

::: exercise exr:ext-one-lowest-point {level=3 kind=derivation}
Hãy chứng tỏ rằng $G_\mathrm{sys}$ của *bất cứ* phản ứng đơn lẻ nào giữa các khí lí tưởng, ở $T$ và $p$ không đổi, đều có một điểm thấp nhất. Bắt đầu từ @eq:ext-slope với $p_\mathrm{B} = p\,n_\mathrm{B}/n$, rồi dẫn ra
$$ \frac{\mathrm{d}\,\Delta G}{\mathrm{d}\xi} = RT\left(\sum_\mathrm{B}\frac{\nu_\mathrm{B}^2}{n_\mathrm{B}} - \frac{(\Delta\nu)^2}{n}\right), \qquad \Delta\nu = \sum_\mathrm{B}\nu_\mathrm{B}. $$
Sau đó chứng tỏ rằng dấu ngoặc dương ở mọi điểm bên trong con đường.
:::

::: exercise exr:ext-steam-at-1200 {level=3 kind=computation}
Làm lại @ex:ext-steam-on-carbon cho 1200 K, nơi $\Delta G^\circ_1 = \qty{-36.394}{kJ/mol}$ và $\Delta G^\circ_2 = \qty{+3.146}{kJ/mol}$. Hãy tìm thành phần khí đến ba chữ số. Với một nhà máy, $\ce{CO2}$ trong khí này là phần mất đi. 200 K thêm vào đã đem lại gì, và nhiệt độ thấp nhất của một nhà máy như thế phụ thuộc vào điều gì, nếu không phải vào phép tính này?
:::

::: exercise exr:ext-impossible {level=3 kind=context}
**Hãy làm giám khảo.** Một báo cáo viết: "Chất A của chúng tôi có một đồng phân B. Phép tính cho $\Delta G^\circ = \qty{+12}{kJ/mol}$ với A → B ở 25 °C, vậy về mặt nhiệt động lực học, B không thể tạo thành. Tín hiệu mới, luôn ở mức 0,8 phần trăm của toàn bộ dù chúng tôi làm gì, do đó phải đến từ một tạp chất." Bước nào của lập luận này sai? Con số 0,8 phần trăm gợi ra điều gì? Nó có chứng tỏ rằng tín hiệu là B không? Hãy nêu một thí nghiệm có thể cho bạn biết thêm.
:::

::: exercise exr:ext-k-to-valleys {level=3 kind=data views=true}
@fig:ext-k-from-table có $K$ của phản ứng khí than ướt dưới dạng một đường cong. Hãy đọc nó ở 600, 1000 và 1400 K. Biến nó trở lại thành ba thung lũng: với một mol $\ce{CO}$ và một mol hơi nước ở 1 bar, hãy tính đầu bên trái (các khí đã trộn), đầu bên phải và điểm thấp nhất. Tính tất cả từ $\ce{CO}$ và hơi nước chưa trộn ở nhiệt độ ấy, rồi phác ba đường cong. Theo nhiệt độ, điểm thấp nhất dời về phía nào? Điều gì làm thung lũng ở 1400 K thấp nhất trong ba cái, dù $K$ ở đó nhỏ nhất?
:::

::: exercise exr:ext-ten-percent {level=3 kind=data}
Bạn cần $K$ của phản ứng khí than ướt với sai số không quá 10 phần trăm, ở 298 K và ở 1000 K. Ở mỗi nhiệt độ, bạn phải biết $\Delta G^\circ$ chính xác đến đâu? Nhiệt tạo thành của $\ce{CO}$ có sai số 0,17 kJ/mol, của $\ce{CO2}$ 0,13 và của hơi nước 0,04 [@cox1989]. Ở nhiệt độ nào trong hai nhiệt độ, các bảng này đủ tốt cho bạn? Bây giờ bạn được cải thiện một trong ba giá trị. Bạn chọn giá trị nào, và nó đưa sai số chung xuống đến đâu?
:::

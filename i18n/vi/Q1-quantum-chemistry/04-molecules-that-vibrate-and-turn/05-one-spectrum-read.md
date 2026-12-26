---
title: Đọc một phổ
source: content/Q1-quantum-chemistry/04-molecules-that-vibrate-and-turn/05-one-spectrum-read.md
source_hash: 550e9bd3
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chùm sóng vô tuyến đi qua một ống kín chứa carbon monoxide, và tần số của nó thay đổi chậm. Hầu hết thời gian không có gì xảy ra. Ở 115 271,2018 MHz, chất khí lấy đi một phần của sóng. Vạch kế tiếp đến ở 230 538,0000 MHz, và vạch sau nữa ở 345 795,9899 MHz (@fig:vib-equal-steps-of-co). Các con số lấy từ một danh mục công khai [@jplco2026]. Hãy nhìn các bước trước khi đọc tiếp. Bạn nhận ra điều gì?

::: figure fig:vib-equal-steps-of-co {fig=q1-04-equal-steps-of-co width=1}
Tám vạch đầu tiên của $\ce{CO}$ ở vùng vô tuyến và hồng ngoại xa. Mỗi vạch ứng với một bước lên trên cái thang của phân tử quay. Độ cao là độ mạnh của các vạch ở 300 K, do tính ra. Số liệu về vị trí: [@jplco2026].
:::

Các bước bằng nhau, gần như thế: 115 267 và 115 258 MHz. Các vạch đứng đều như cọc của một hàng rào.

## Vì sao các bước bằng nhau? {#sec:vib-fence}

Còn thiếu một quy tắc. Ánh sáng chỉ làm quay được một phân tử khi một đầu của nó dương hơn đầu kia, như ở $\ce{CO}$. Và một photon làm $J$ thay đổi *một* đơn vị. Photon mang theo một gói moment động lượng, và tập P5 cho thấy từ đó quy tắc này ra đời thế nào.

Vậy các vạch thuộc về các bước của cái thang, từ $J$ lên $J + 1$. Năng lượng của chúng là các hiệu trong @eq:vib-rotor-levels:
$$ h\nu = \frac{\hbar^2}{2I}\bigl[(J+1)(J+2) - J(J+1)\bigr] = \frac{\hbar^2}{2I}\,2(J+1) . $$ {#eq:vib-lines}
Với $J$ = 0, 1, 2, đó là 2, 4, 6 và tiếp nữa, nhân với cùng một hằng số. *Các bước lớn dần trên cái thang cho những bước bằng nhau trong phổ.* Khoảng cách giữa hai cọc bằng tần số đầu tiên, và nó chứa moment quán tính:
$$ I = \frac{\hbar}{2\pi\nu_1} . $$ {#eq:vib-inertia-from-line}

::: example ex:vib-co-from-a-line (Độ dài liên kết từ một con số)
Đặt vạch đầu tiên của $\ce{CO}$ vào @eq:vib-inertia-from-line:
$$ I = \frac{\const[5]{hbar}}{2\pi \times \qty{1.152712e11}{1/s}} = \qty{1.4560e-46}{kg.m^2}. $$
Khối lượng rút gọn là $\qty{1.13850e-26}{kg}$, nên
$$ R = \sqrt{\frac{I}{m_\mathrm{r}}} = \sqrt{\frac{\qty{1.4560e-46}{kg.m^2}}{\qty{1.13850e-26}{kg}}} = \qty{1.1309e-10}{m}. $$
Liên kết trong carbon monoxide dài 113,09 pm.
:::

Hãy xem phép đo này đã cần những gì (@fig:vib-step-to-length). Không ai nhìn thấy một nguyên tử nào. Có người đọc một mặt số tính bằng megahéc, tra hai khối lượng, và có được một khoảng cách ở trong phân tử với bốn chữ số.

::: figure fig:vib-step-to-length {fig=q1-04-step-to-length width=1}
Từ một bước trong phổ đến moment quán tính, rồi từ đó, với hai khối lượng, đến độ dài.
:::

Bảng của WebBook ghi 112,83 pm. Ai sai? Không ai cả. Bảng cho điểm thấp nhất của thung lũng. Con số của chúng ta thuộc về một phân tử thật ở trạng thái thấp nhất, và ở đó liên kết rung ra mỗi phía 3,4 pm. Vách ngoài của thung lũng thoải hơn, nên tính trung bình hai nguyên tử đứng xa nhau hơn một chút, ở đây là 0,26 pm. Bạn vừa nhìn thấy chuyển động điểm không trong một vạch vô tuyến.

## Hàng rào không hoàn hảo {#sec:vib-stretch}

Một phân tử cứng sẽ có các vạch ở đúng 1, 2, 3 lần vạch đầu tiên. Vậy hãy chia mỗi tần số cho $J + 1$. Các kết quả phải đều như nhau (@fig:vib-frequency-over-number).

::: figure fig:vib-frequency-over-number {fig=q1-04-frequency-over-number width=0.95}
Mỗi tần số chia cho $J + 1$. Trên thang này, một phân tử cứng cho một đường nằm ngang. Từ vạch thứ nhất đến vạch thứ tám, các giá trị thật giảm 4 phần trong 10 000.
:::

Chúng giảm, một lượng rất nhỏ và theo thứ tự hoàn hảo: 115 271,2 rồi 115 269,0 rồi 115 265,3, xuống đến 115 225,0 MHz. Phân tử không cứng. Khi nó quay nhanh hơn, hai nguyên tử kéo ra ngoài, và liên kết nhượng bộ như cái lò xo mà nó vốn là. Liên kết dài hơn thì các mức sát nhau hơn.

::: derivation der:vib-stretch (Liên kết nhượng bộ bao nhiêu?)
Một khối lượng $m_\mathrm{r}$ quay với moment động lượng $L$ ở khoảng cách $R$ cần một lực hướng vào trong là $L^2/(m_\mathrm{r}R^3)$. Lò xo cho lực ấy khi nó dài thêm $L^2/(m_\mathrm{r}R^3k_\mathrm{f})$. Một lò xo bị lực $F$ kéo giãn thì nhượng bộ, và làm năng lượng của cả hệ thấp đi $F^2/(2k_\mathrm{f})$. Với $L^2 = \hbar^2J(J+1)$, các mức trở thành
$$ E_J = \frac{\hbar^2}{2I}\,J(J+1) - hD\,J^2(J+1)^2, \qquad hD = \frac{\hbar^4}{2m_\mathrm{r}^2R^6k_\mathrm{f}} . $$ {#eq:vib-stretch}
Bước từ $J$ lên $J + 1$, chia cho $J + 1$, khi đó là
$$ \frac{\nu}{J+1} = 2B - 4D\,(J+1)^2, \qquad B = \frac{\hbar^2}{2Ih} . $$ {#eq:vib-stretch-line}
Vậy các giá trị phải nằm trên một đường thẳng theo $(J+1)^2$.
:::

Đúng là như thế (@fig:vib-stretch-in-the-turn). Trong tám điểm, không điểm nào lệch khỏi đường thẳng quá 0,001 MHz, mà bản thân các con số thì lớn gấp 100 triệu lần chừng ấy. Độ dốc cho $D = 0{,}1835$ MHz.

::: figure fig:vib-stretch-in-the-turn {fig=q1-04-stretch-in-the-turn width=0.95}
Vẫn các giá trị ấy, theo $(J+1)^2$. Chúng nằm trên một đường thẳng. Chỗ bắt đầu của nó cho độ dài của liên kết, và độ dốc của nó nói liên kết cứng đến đâu.
:::

Và bây giờ hai nửa của chương này gặp nhau. Độ dốc biết hằng số lực. @eq:vib-stretch cho $k_\mathrm{f} = 1880$ N/m từ các vạch vô tuyến, nơi chẳng có gì rung cả. Các vạch hồng ngoại của sự rung cho 1902 N/m. Hai thí nghiệm khác nhau, hai chuyển động khác nhau, và một lò xo.

::: check chk:vib-spectrum
1. Vạch đầu tiên của một phân tử ở 60 GHz. Nếu nó cứng thì vạch thứ hai và vạch thứ năm ở đâu?
2. Thay carbon-12 trong $\ce{CO}$ bằng carbon-13. Các vạch dời về phía tần số cao hơn hay thấp hơn, và độ dài của liên kết thay đổi thế nào?
3. @fig:vib-check-read-co là phổ của một chất khí khác. Hãy đọc bước của nó. Moment quán tính của nó lớn hơn hay nhỏ hơn của $\ce{CO}$?
:::

::: figure fig:vib-check-read-co {fig=q1-04-check-read-co width=0.95}
Dành cho câu hỏi thứ ba. Các vạch đầu tiên của chất khí thứ hai, tính ra từ các hằng số của nó [@huberherzberg2026]. Thang chia ở đây không phải là thang của @fig:vib-equal-steps-of-co.
:::

Vậy cái thang này có các bước bằng nhau, còn cái thang kia có các bước hơn kém nhau những lượng bằng nhau. Cả hai cùng ra từ một phương trình, một cái từ một thung lũng và một cái từ một quả cầu. Ở Chương 5, electron của hydrogen có cả một thung lũng *lẫn* một quả cầu, và bạn sẽ lại cần đến cả hai phần này.

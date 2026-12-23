---
title: K từ bảng
source: content/P3-chemical-thermodynamics/12-the-balance-point/03-k-from-the-table.md
source_hash: 5e68c802
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, với mỗi lúc đầu, ta lại tìm điểm thấp nhất từ con số không: một lần cho A tinh khiết, một lần cho một mol $\ce{CO}$ cùng một mol hơi nước. Còn hai mol hơi nước thì sao? Hay khi đã có sẵn một ít hydrogen từ đầu? Mỗi lần lại vẽ một thung lũng mới thì phí giấy. Có một con số dùng được cho tất cả, và bạn đã biết chữ cái của nó.

## Bốn dòng {#sec:ext-table}

Ta muốn một công thức chung cho chất khí, dung dịch và chất rắn. Chương 7 cho ba dạng của $\mu_\mathrm{B}$, và cả ba đều đọc là $\mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln a_\mathrm{B}$. Con số thuần tuý $a_\mathrm{B}$ là *hoạt độ*. Với khí lí tưởng, nó là $p_\mathrm{B}/p^\circ$ với $p^\circ = \qty{1}{bar}$. Trong dung dịch loãng, nó là $c_\mathrm{B}/c^\circ$ với $c^\circ = \qty{1}{mol/L}$. Với chất lỏng tinh khiết hay chất rắn tinh khiết, nó bằng 1. Chương 10 bàn về những trường hợp không lí tưởng, và công thức vẫn giữ nguyên.

Giá khởi đầu $\mu^\circ_\mathrm{B}$ thuộc về *trạng thái chuẩn*, trong đó hoạt độ bằng 1. Đó là chất tinh khiết ở 1 bar, hoặc chất tan ở 1 mol/L mà vẫn hành xử như trong dung dịch loãng.

::: derivation der:ext-k-from-g (Quy tắc nối bảng số với hỗn hợp) {lean="none: P2 đã kiểm tra phần đại số, ở đây chỉ có các thế hoá học là mới"}
*Dòng 1.* Độ dốc là tổng của các giá, @eq:ext-slope. Hãy đưa công thức của $\mu_\mathrm{B}$ vào:
$$ \Delta G = \sum_\mathrm{B}\nu_\mathrm{B}\,\bigl(\mu^\circ_\mathrm{B} + RT\ln a_\mathrm{B}\bigr) = \sum_\mathrm{B}\nu_\mathrm{B}\,\mu^\circ_\mathrm{B} + RT\sum_\mathrm{B}\nu_\mathrm{B}\ln a_\mathrm{B}. $$

*Dòng 2.* Tổng thứ nhất chỉ chứa các giá khởi đầu. Nó không phụ thuộc vào hỗn hợp. Ta gọi nó là $\Delta G^\circ$:
$$ \Delta G^\circ = \sum_\mathrm{B}\nu_\mathrm{B}\,\mu^\circ_\mathrm{B}. $$ {#eq:ext-standard}
Trong tổng thứ hai, thừa số đứng trước logarit trở thành số mũ ở bên trong, và tổng của các logarit trở thành logarit của một tích:
$$ \sum_\mathrm{B}\nu_\mathrm{B}\ln a_\mathrm{B} = \ln\prod_\mathrm{B} a_\mathrm{B}^{\nu_\mathrm{B}} = \ln Q_\mathrm{r}. $$

*Dòng 3.* Vậy với mọi hỗn hợp
$$ \Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}. $$ {#eq:ext-quotient}

*Dòng 4.* Độ dốc của $G_\mathrm{sys}$ tại bất cứ điểm nào trên con đường là $\Delta G$. Ở điểm thấp nhất, nó bằng không, và ở đó $Q_\mathrm{r}$ có giá trị $K$. Đưa cả hai vào dòng 3:
$$ 0 = \Delta G^\circ + RT\ln K, \qquad \Delta G^\circ = -RT\ln K. $$ {#eq:ext-rule}
:::

@fig:ext-proof-in-four-lines có bốn dòng ấy một lần nữa, mỗi dòng với lí do của nó.

::: figure fig:ext-proof-in-four-lines {fig=p3-12-proof-in-four-lines width=1}
Chứng minh như một cái thang. Bên trái là điều mỗi dòng nói, bên phải là lí do của bước ấy.
:::

Hãy xem ta đã dùng những gì. Hệ kín ở nhiệt độ và áp suất không đổi cho ta độ dốc. Logarit của Chương 7 cho dạng của $Q_\mathrm{r}$. Không cần gì khác, và không cần biết các phân tử phản ứng nhanh chậm ra sao hay theo lối nào.

Rồi hãy xem ta đã được gì. Vế trái của @eq:ext-rule thuộc về một bảng số: những chất tinh khiết ở trạng thái chuẩn, và trên đời không hỗn hợp nào phải ở trong những trạng thái ấy. Vế phải thuộc về một hỗn hợp đang cân bằng, trong đó không có gì phải tinh khiết. Hai vế mô tả hai trạng thái khác nhau của vật chất, và vì thế phương trình này đáng giá đến vậy. Nó *không phải* là câu "khi cân bằng, $\Delta G$ bằng $-RT\ln K$". Khi cân bằng, $\Delta G$ bằng không.

Vì $\Delta G^\circ$ chỉ chứa các giá khởi đầu, nó phụ thuộc vào nhiệt độ và không phụ thuộc vào gì khác. $K$ cũng vậy. Hai mol hơi nước, hay một ít hydrogen lúc đầu: những hỗn hợp như thế dừng ở những điểm khác nhau, với cùng một $K$.

## Q ở đâu và K ở đâu? {#sec:ext-q-and-k}

Ghép hai phương trình lại thì $\Delta G^\circ$ mất đi:
$$ \Delta G = RT\ln\frac{Q_\mathrm{r}}{K}. $$ {#eq:ext-q-over-k}
Trên một trục ghi $\ln Q_\mathrm{r}$, khoảng cách đến $\ln K$ nhân với $RT$ là độ dốc của mặt đất (@fig:ext-q-and-k). Ở bên trái $K$, phản ứng đi sang phải, và ở bên phải $K$, nó đi sang trái.

::: figure fig:ext-q-and-k {fig=p3-12-q-and-k-on-one-line width=1}
Ba hỗn hợp của phản ứng khí than ướt ở 1000 K trên một trục. Khoảng cách đến $K$ cho chiều và độ lớn của $\Delta G$.
:::

@ex:ext-which-way hỏi về 0,1; 0,1; 0,4 và 0,4 bar. Bây giờ chỉ cần một dòng: $Q_\mathrm{r} = 0{,}4^2/0{,}1^2 = 16$, còn $K = 1{,}44$, vậy $\Delta G = 8{,}314 \times \ln(16/1{,}44) = \qty{+20.0}{kJ/mol}$.

## Phản ứng khí than ướt từ 298 đến 1500 K {#sec:ext-k-water-gas}

Các bảng JANAF ghi $\Delta_\mathrm{f}G^\circ$ của từng chất, cách nhau 100 K. Vậy ta tính được $K$ ở những nhiệt độ mà không ai muốn đứng cạnh cái bình.

::: example ex:ext-k-from-table (K ở hai nhiệt độ)
Phản ứng là $\ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}$, và hệ là bốn khí này. $K$ bằng bao nhiêu ở 298,15 K và ở 1000 K?

Ở 298,15 K, các bảng có −137,163 cho $\ce{CO}$, −228,582 cho hơi nước và −394,389 kJ/mol cho $\ce{CO2}$ [@janaf1998]:
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \Delta G^\circ = -\qty{394.389}{} + 0 - (\qty{-137.163}{} - \qty{228.582}{}) = \qty{-28.644}{kJ/mol}, $$
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \ln K = \frac{\qty{28.644}{}}{\qty{2.479}{}} = \qty{11.55}{}, \qquad K = \qty{1.04}{} \times 10^5. $$
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
Ở 1000 K, ta đã có $\Delta G^\circ = \qty{-3.021}{kJ/mol}$, vậy
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \ln K = \frac{\qty{3.021}{}}{\qty{8.314}{}} = \qty{0.3634}{}, \qquad K = \qty{1.44}{}. $$

*Cách thứ hai.* Các bảng còn in logarit của hằng số tạo thành của từng chất, $\log_{10}K_\mathrm{f}$. Ở 1000 K, đó là 10,461; 10,060 và 20,679. Logarit của các hằng số cộng với nhau như năng lượng Gibbs: $20{,}679 - 10{,}461 - 10{,}060 = 0{,}158$, và $10^{0{,}158} = 1{,}44$.
:::

Cũng phép tính ấy cho các hàng khác của bảng cho ta @fig:ext-k-from-table.

::: figure fig:ext-k-from-table {fig=p3-12-k-from-table width=1 interactive=k-from-table}
Phản ứng khí than ướt từ 298 đến 1500 K. Bên trái là $\Delta G^\circ$, ở giữa là $K$ trên thang đi theo hệ số mười, bên phải là hỗn hợp có được từ mỗi khí một mol. Tính từ các bảng JANAF.
:::

Từ 298 đến 1500 K, hằng số giảm từ một trăm nghìn xuống 0,39. Gần 1097 K, nó đi qua 1. Đó là nhiệt độ mà $\Delta G^\circ$ đổi dấu, và *ở đó chẳng có gì đặc biệt xảy ra*. Hỗn hợp có được từ mỗi chất một mol đi êm từ 54,5 phần trăm ở 1000 K xuống 49,9 phần trăm ở 1100 K. Dấu của $\Delta G^\circ$ không phải là một cái công tắc. Chương 13 hỏi vì sao hằng số giảm.

## Một kilôjun là bao nhiêu? {#sec:ext-factor}

Trong @eq:ext-rule, năng lượng nằm ở số mũ. Vậy một *số cộng thêm* ở năng lượng là một *hệ số nhân* ở $K$:
$$ K_\text{mới} = K_\text{cũ}\;\mathrm{e}^{-\delta/(RT)}, $$ {#eq:ext-factor}
nếu $\Delta G^\circ$ tăng thêm $\delta$. Ở 25 °C, 5,71 kJ/mol làm thành hệ số mười. Ở 1000 K phải cần 19,1 kJ/mol. Cùng một năng lượng, ở nơi nóng nó kém giá trị hơn (@fig:ext-energy-as-a-factor).

::: figure fig:ext-energy-as-a-factor {fig=p3-12-energy-as-a-factor width=1}
Từ một năng lượng đến một hệ số của $K$, ở ba nhiệt độ. Một liên kết yếu giữa hai phân tử, khoảng 20 kJ/mol, đáng giá hệ số 3000 ở 25 °C.
:::

Bây giờ hãy lật câu ấy lại, vì nó có một mặt khắc nghiệt. Không bảng nào chính xác tuyệt đối. Nếu $\Delta G^\circ$ sai 1 kJ/mol thì ở 25 °C, $K$ sai theo hệ số $\mathrm{e}^{1/2{,}479} = 1{,}50$. Một sai số 5,7 kJ/mol, tức là một phần trăm của một năng lượng tạo thành lớn, làm $K$ lớn gấp mười hoặc chỉ còn một phần mười.

$K$ của chúng ta tốt đến đâu? Những chỗ không chắc nhất đến từ nhiệt tạo thành. Uỷ ban CODATA cho ±0,17 kJ/mol với $\ce{CO}$, ±0,13 với $\ce{CO2}$ và ±0,04 với hơi nước [@cox1989]. Giả sử các sai số này độc lập với nhau. Khi đó bình phương của chúng cộng lại (Tập F3):
$$ \delta = \sqrt{\qty{0.17}{}^2 + \qty{0.13}{}^2 + \qty{0.04}{}^2} = \qty{0.22}{kJ/mol}. $$
Ở 298 K, đó là hệ số $\mathrm{e}^{0{,}22/2{,}479} = 1{,}09$, vậy là 9 phần trăm ở $K$. Ở 1000 K, đó là 2,6 phần trăm. Các entropy góp thêm một ít nữa, và ta bỏ qua chúng. Vậy ta được viết $K(\qty{1000}{K}) = 1{,}44 \pm 0{,}04$, và các chữ số 1,438 mà máy tính bỏ túi hiện ra hứa hẹn quá nhiều. @fig:ext-error-becomes-factor vẽ dải sai số cho một sai số lớn hơn, 1 kJ/mol.

::: figure fig:ext-error-becomes-factor {fig=p3-12-error-becomes-factor width=1}
Một sai số 1 kJ/mol ở $\Delta G^\circ$ làm gì với hằng số của phản ứng khí than ướt. Trên thang này, dải hẹp dần khi khí nóng lên.
:::

Hỗn hợp thì cho ta yên lòng. Từ mỗi chất một mol, phần đã phản ứng là $\sqrt{K}/(1+\sqrt{K})$. Với $K = 1{,}40$ và $K = 1{,}48$, ta được 54,2 và 54,9 phần trăm. Người quản lí nhà máy sẽ không nhận ra khác biệt ấy.

## Hai bảng, cách nhau 53 năm {#sec:ext-two-tables}

Có thử được con số này không? Một bảng thứ hai không phải là một thí nghiệm, nhưng là một ý kiến thứ hai. Năm 1945, Donald Wagman và bốn đồng tác giả ở National Bureau of Standards tính cùng hằng số ấy từ những nhiệt, entropy và quang phổ mà lúc đó người ta biết [@wagman1945]. Ở 1000 K họ có 1,374, còn các bảng JANAF năm 1998 cho 1,438. @fig:ext-water-gas-two-tables so sánh hai bên ở mọi nhiệt độ.

::: figure fig:ext-water-gas-two-tables {fig=p3-12-water-gas-two-tables width=1}
Hằng số của phản ứng khí than ướt từ bài báo năm 1945 (các chấm) và từ các bảng năm 1998 (đường liền). Ở trên là cả hai hằng số, ở dưới là số mới chia cho số cũ. Chấm ở 500 K lệch hẳn ra. Vòng tròn rỗng là giá trị lấy từ một bảng khác trong cùng bài báo. Cả hai cột đều được tính từ nhiệt và quang phổ đo được. Không điểm nào là một chất khí mà có người đã cho phản ứng rồi phân tích.
:::

Các giá trị mới lớn hơn khoảng 5 phần trăm. Tính ra năng lượng, đó là 0,38 kJ/mol ở 1000 K, nhiều hơn con số 0,22 ở trên. Nó từ đâu đến? Hãy so các hằng số tạo thành, từng chất một. Hằng số của hơi nước và của $\ce{CO2}$ hầu như không dời. Toàn bộ thay đổi nằm ở $\ce{CO}$, và ở nhiệt độ nào nó cũng là 0,02 ở $\log_{10}K_\mathrm{f}$. Một bậc ở $\log K$ mà không phụ thuộc vào nhiệt độ là một bậc ở entropy. Ở đây nó là 0,02 × 2,303 × 8,314, khoảng 0,4 J/(K mol), còn toàn bộ entropy của $\ce{CO}$ là gần 198 J/(K mol). Vậy một giá trị mới, thay đổi rất ít, cho entropy của một chất khí đã dời cả đường cong. Hãy nói bạn đã dùng bảng nào, và đừng bao giờ lấy một số ở bảng này rồi số tiếp theo ở bảng khác.

Có một chấm không khớp. Ở 500 K, hằng số mới lớn hơn 9 phần trăm, còn ở 400 và 600 K thì 5. Một hằng số tính từ những nhiệt và entropy thay đổi êm thì không thể nhảy như thế. Ai sai? Chính bài báo trả lời, vì nó in cùng một thông tin hai lần. Bảng 11 của nó có $\log_{10}K = 2{,}10025$ cho phản ứng ở 500 K, vậy $K = 126{,}0$. Bảng 8 của nó có các hằng số tạo thành, và từ đó ta được
$$ \qty{41.25820}{} - \qty{16.25283}{} - \qty{22.88551}{} = \qty{2.11986}{}, \qquad K = \qty{131.8}{}. $$
Với 131,8, tỉ số là 1,045, như ở mọi nhiệt độ khác. Vậy chỗ sai nằm ở một hàng của Bảng 11, và nó chẳng liên quan gì đến hoá học. Chúng tôi không biết có bản đính chính nào của các tác giả. Trong @lab:ext-water-gas, bạn có thể tự tìm ra hàng ấy. Một con số sai giữa mười bốn con số hiện ra ngay khi bạn vẽ tỉ số, và hầu như không bao giờ hiện ra khi bạn chỉ đọc cột.

Chúng tôi đã tìm những hằng số mà có người *đo* được với phản ứng này, trong một nguồn ai cũng mở được. Chúng tôi không tìm thấy nguồn nào mình đọc được, nên trong hình không có.

## Một phản ứng, ba phương trình {#sec:ext-half}

Một cái bẫy cuối cùng. Một đồng nghiệp viết phản ứng thành
$$ \ce{1/2 CO + 1/2 H2O <=> 1/2 CO2 + 1/2 H2}. $$
Chất khí trong bình không quan tâm ta viết thế nào. Nhưng bây giờ mọi $\nu_\mathrm{B}$ chỉ lớn bằng một nửa, nên $\Delta G^\circ$ cũng bằng một nửa, và $K$ là căn bậc hai. @fig:ext-half-equation có ba cách viết.

::: figure fig:ext-half-equation {fig=p3-12-half-equation-half-power width=1}
Một hỗn hợp ở 1000 K, ba cách viết phản ứng, ba hằng số. Hỗn hợp ở đáy thung lũng là như nhau ở mọi hàng.
:::

Một hằng số không có phương trình của nó giống như một cái giá không ghi loại tiền. Và nếu bạn thấy ở hai cuốn sách hai giá trị $K$ cho một phản ứng, trước hết hãy xem số này có phải là bình phương hay nghịch đảo của số kia không.

::: check chk:k-from-the-table
1. @fig:ext-check-factor cho thấy $\ln K$ của hai phản ứng ở 25 °C trên một trục. $\Delta G^\circ$ của chúng khác nhau bao nhiêu?
2. Khi cân bằng, số nào trong các số này bằng không: $\Delta G$, $\Delta G^\circ$, $\ln Q_\mathrm{r}$, $\ln(Q_\mathrm{r}/K)$?
3. Với $\ce{CO2 + H2 <=> CO + H2O}$ ở 1000 K, $\Delta G^\circ$ và $K$ bằng bao nhiêu?
4. Ở 1100 K, $\Delta G^\circ$ của phản ứng khí than ướt là +0,11 kJ/mol. Có người kết luận rằng trên 1097 K, $\ce{CO}$ và hơi nước không phản ứng. Bạn trả lời thế nào?
:::

::: figure fig:ext-check-factor {fig=p3-12-check-factor width=0.85}
Dùng cho câu 1. Hai phản ứng ở 25 °C trên một trục.
:::

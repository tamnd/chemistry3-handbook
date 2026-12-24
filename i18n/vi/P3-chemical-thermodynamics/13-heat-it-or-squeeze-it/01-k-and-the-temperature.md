---
title: K và nhiệt độ
source: content/P3-chemical-thermodynamics/13-heat-it-or-squeeze-it/01-k-and-the-temperature.md
source_hash: 15e8dda7
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở 25 °C, bảng số cho $K = 5{,}4 \times 10^5$ với $\ce{N2 + 3H2 <=> 2NH3}$. Ở 450 °C, nó vào khoảng $5 \times 10^{-5}$. Từ một căn phòng ấm đến một cái ống nóng, hằng số giảm đi mười tỉ lần. Ở cả hai nhiệt độ phản ứng đều toả nhiệt, và phương trình vẫn thế. Hơi nóng làm gì với một hằng số?

## Vì sao hằng số giảm {#sec:sqz-why}

Chương 12 để lại cho ta $\ln K = -\Delta G^\circ/(RT)$. Cả tử số lẫn mẫu số đều thay đổi theo nhiệt độ, và nghe thì có vẻ nhiều việc. Nhưng Chương 6 đã làm xong việc ấy rồi. Ở đó ta hỏi độ dốc của $\Delta G/T$, và entropy biến mất.

::: derivation der:sqz-van-t-hoff (Độ dốc của ln K là một lượng nhiệt) {lean="none: hai dòng đại số dựa trên hệ thức mà Chương 6 đã dẫn ra"}
*Dòng 1.* Viết quy tắc của Chương 12 (@eq:ext-rule) sao cho nhiệt độ đứng cạnh năng lượng:
$$ \ln K = -\frac{1}{R}\,\frac{\Delta G^\circ}{T}. $$

*Dòng 2.* Hệ thức Gibbs-Helmholtz (@eq:gib-gibbs-helmholtz) đúng cho mỗi chất tinh khiết ở áp suất không đổi. Trạng thái chuẩn là ở 1 bar với mọi nhiệt độ, vậy áp suất *đúng là* không đổi. Cộng các chất lại cùng với $\nu_\mathrm{B}$ của chúng, và hệ thức đúng cho cả phản ứng:
$$ \frac{\mathrm{d}(\Delta G^\circ/T)}{\mathrm{d}(1/T)} = \Delta H^\circ. $$

*Dòng 3.* Chia cho $-R$:
$$ \frac{\mathrm{d}\ln K}{\mathrm{d}(1/T)} = -\frac{\Delta H^\circ}{R}. $$ {#eq:sqz-van-t-hoff}
Một bước nhỏ của $1/T$ là $-\mathrm{d}T/T^2$. Vậy với ai quen nghĩ bằng kelvin, cũng định luật ấy viết là
$$ \frac{\mathrm{d}\ln K}{\mathrm{d}T} = \frac{\Delta H^\circ}{RT^2}. $$ {#eq:sqz-van-t-hoff-t}
:::

Đây là phương trình van 't Hoff. Tập P2 đã dùng nó với nhiệt không đổi (@eq:far-van-t-hoff). Ở đây không có gì phải đứng yên và không có gì bị bỏ đi: $\Delta H^\circ$ là nhiệt của phản ứng ở đúng nhiệt độ mà bạn đang đứng.

Hãy nhìn dấu. Nếu phản ứng toả nhiệt thì $\Delta H^\circ$ âm, và $K$ giảm khi nóng lên. Nếu phản ứng thu nhiệt thì $K$ tăng. Nếu nó không toả cũng không thu, hơi nóng không lay chuyển được nó.

Nhưng vì sao? Một phương trình thì chưa phải là lí do. Hãy tách $\Delta G^\circ$ thành hai phần, và đếm entropy:
$$ R\ln K = -\frac{\Delta H^\circ}{T} + \Delta S^\circ. $$
Số hạng thứ nhất là entropy mà *môi trường* nhận được từ nhiệt của phản ứng. Số hạng thứ hai là phần mà chính các khí được thêm hay mất đi. Khi ammonia hình thành ở 25 °C, 91,8 kJ đi vào căn phòng, và ở đó $91\,800/298{,}15 = \qty{308}{J/K}$ entropy sinh ra. Các khí mất 198 J/K, vì bốn phân tử trở thành hai. Tổng là số dương, và $K$ lớn. Ở 450 °C, phản ứng còn toả nhiều nhiệt hơn, 105,7 kJ. Nhưng ở chỗ nóng, cũng ngần ấy nhiệt lại sinh ra ít entropy hơn: $105\,700/723{,}15 = \qty{146}{J/K}$. Các khí thì mất 229 J/K. Bây giờ tổng là số âm.

Vậy lượng nhiệt đâu có nhỏ đi. Nó mất *trọng lượng*. Vì thế hơi nóng chống lại mọi phản ứng toả nhiệt. Và cũng vì thế oxide nóng buông oxygen ra dễ hơn oxide nguội. Ở đó môi trường trả bằng nhiệt, mà cũng ngần ấy nhiệt thì một căn phòng nóng chỉ mất ít entropy hơn.

::: figure fig:sqz-up-or-down-with-heat {fig=p3-13-up-or-down-with-heat width=1}
Ba phản ứng, vẽ sao cho phía nóng ở bên trái. Đường của ammonia đi lên về bên phải, tức là về phía lạnh. Đường của phản ứng khí than ướt cũng vậy, với chưa đến một nửa lượng nhiệt. Đường của oxide thả oxygen ra thì đi xuống.
:::

Trong @fig:sqz-up-or-down-with-heat, đứng ở đầu kia căn phòng bạn cũng thấy được dấu của một lượng nhiệt. Đường nào leo lên về phía lạnh thì thuộc về một phản ứng toả nhiệt.

## Một nhiệt lượng kế nằm trong độ dốc {#sec:sqz-slope}

@eq:sqz-van-t-hoff dùng được theo cả hai chiều. Biết nhiệt, bạn tính được $K$ đi thế nào. Còn nếu biết $K$ ở vài nhiệt độ, bạn đọc được nhiệt của phản ứng từ độ dốc mà không cần nhiệt lượng kế. @fig:sqz-slope-is-heat làm việc ấy cho ammonia.

::: figure fig:sqz-slope-is-heat {fig=p3-13-slope-is-heat width=1}
Hai cây thước đặt lên đường cong của phản ứng tạo ammonia. Ở 25 °C, độ dốc là 11 041 K, nhân với $R$ thì được 91,8 kJ/mol. Ở 450 °C, nó là 12 718 K, và thành ra 105,7 kJ/mol.
:::

Hai độ dốc khác nhau 15 phần trăm, vậy đường này không thẳng. Nhìn thì khó mà thấy. Đó vừa là món quà vừa là cái bẫy. Là món quà vì với một bước ngắn, một đường thẳng là lời đoán đầu tiên khá tốt. Cái bẫy đến khi bước đi dài, và bây giờ ta sẽ mở to mắt mà bước vào nó.

Nếu trên đường từ $T_1$ đến $T_2$ mà $\Delta H^\circ$ không đổi thì đường cong sẽ là một đường thẳng, và
$$ \ln\frac{K_2}{K_1} = -\frac{\Delta H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right). $$ {#eq:sqz-integral}

## Từ bảng số đến lò {#sec:sqz-furnace}

::: example ex:sqz-k-at-450 (K ở 450 °C, theo hai cách)
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
Phản ứng là $\ce{N2(g) + 3H2(g) <=> 2NH3(g)}$, và hệ là các khí này. Cho 298,15 K, các bảng có $\Delta H^\circ = \qty{-91.80}{kJ/mol}$ và $\Delta S^\circ = \qty{-198.1}{J/(K mol)}$, cùng nhiệt dung của ba chất khí từ 298 đến 800 K [@janaf1998]. $K$ bằng bao nhiêu ở 450 °C, tức là 723,15 K?

*Tính đủ.* $\Delta C_p$ là −44,3 J/(K mol) ở 298 K và thu lại còn −21,3 ở 723 K. Diện tích dưới đường cong của nó là −13,94 kJ/mol. Chương 3 cho thấy cách tìm diện tích ấy (@eq:tab-kirchhoff-area, @ex:tab-kirchhoff-ammonia). Với entropy, ta cần diện tích dưới $\Delta C_p/T$, và nó là −30,6 J/(K mol). Vậy ở 723,15 K
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \Delta H^\circ = -\qty{91.80}{} - \qty{13.94}{} = \qty{-105.74}{kJ/mol}, \qquad \Delta S^\circ = -\qty{198.1}{} - \qty{30.6}{} = \qty{-228.7}{J/(K mol)}, $$
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \Delta G^\circ = -\qty{105.74}{} + \qty{723.15}{} \times \qty{0.2287}{} = \qty{+59.7}{kJ/mol}, $$
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \ln K = -\frac{\qty{59.7}{}}{\qty{6.013}{}} = -\qty{9.92}{}, \qquad K = \qty{4.9}{} \times 10^{-5}. $$
Với mọi chữ số của bảng, nó là $4{,}90 \times 10^{-5}$.

<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
*Đi tắt.* Lấy nhiệt ở 25 °C cho cả quãng đường, với $\ln K = 13{,}20$ ở điểm xuất phát (@eq:sqz-integral):
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \ln K = \qty{13.20}{} - \frac{91\,800}{\qty{8.314}{}}\left(\frac{1}{\qty{298.15}{}} - \frac{1}{\qty{723.15}{}}\right) = \qty{13.20}{} - \qty{21.76}{} = -\qty{8.56}{}, \qquad K = \qty{1.9}{} \times 10^{-4}. $$

<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
*Cách thứ hai.* Các bảng còn có hằng số tạo thành của ammonia. $\log_{10}K_\mathrm{f}$ của nó là −2,029 ở 700 K và −2,524 ở 800 K. Một đường thẳng theo $1/T$ cho −2,156 ở 723 K. Phương trình của ta tạo ra hai phân tử, vậy $\log_{10}K = -4{,}312$ và $K = 4{,}9 \times 10^{-5}$. Phép tính đủ là đúng.
:::

Cách đi tắt sai 3,9 lần (@fig:sqz-constant-heat-costs). Nó bảo rằng suốt quãng đường nhiệt là 91,8, trong khi ở cuối đường là 105,7. Tổng của mọi sai lệch nhỏ ấy đứng ở trên số mũ. Con số 3,9 chẳng liên quan gì đến số liệu xấu.

::: figure fig:sqz-constant-heat-costs {fig=p3-13-constant-heat-costs width=1}
Hằng số ở 450 °C, một lần tính với nhiệt của từng nhiệt độ, một lần với nhiệt ở 25 °C cho cả quãng đường.
:::

@fig:sqz-line-of-ln-k cho bạn thấy hai cách tách nhau ở đâu. Trong khoảng một trăm kelvin quanh điểm xuất phát, chúng là một đường. Nếu bạn bắt đầu từ 400 °C chứ không phải 25 °C thì bước đến 450 °C ngắn, và ngay cả khi coi nhiệt là không đổi, bạn cũng chỉ sai 7 phần nghìn.

::: figure fig:sqz-line-of-ln-k {fig=p3-13-line-of-ln-k width=1 interactive=line-of-ln-k}
$\ln K$ của phản ứng tạo ammonia theo $1/T$. Đường cong dùng nhiệt của từng nhiệt độ, đường thẳng dùng nhiệt ở 25 °C. Ở 450 °C chúng cách nhau 1,36 đơn vị, và đó chính là 3,9 lần.
:::

::: example ex:sqz-ten-degrees (Mười độ làm được gì)
Một nhiệt kế trong khí nóng chỉ 450 °C, trong khi khí ở 460 °C. Hệ vẫn là hỗn hợp ba chất khí ấy. $K$ bạn dùng sai bao nhiêu? Bước này ngắn, nên @eq:sqz-integral với nhiệt ở 450 °C là đủ tốt:
<!-- chb:allow N006, N007 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \ln\frac{K(460)}{K(450)} = 12\,718 \times \left(\frac{1}{\qty{733.15}{}} - \frac{1}{\qty{723.15}{}}\right) = -\qty{0.240}{}, \qquad \frac{K(460)}{K(450)} = \qty{0.79}{}. $$
Mười độ lấy đi 21 phần trăm của hằng số.

<!-- chb:allow N006, N007 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
*Cách thứ hai.* Độ dốc theo $T$ là $\Delta H^\circ/(RT^2) = \qty{-0.0243}{K^{-1}}$ (@eq:sqz-van-t-hoff-t), vậy mỗi kelvin là 2,4 phần trăm. Mười kelvin là khoảng 24 phần trăm, hơi nhiều quá, vì mỗi bước lại bắt đầu từ một $K$ nhỏ hơn.
:::

Larson và Dodge nói rằng họ biết nhiệt độ của mình đến nửa độ [@larson1923]. Trong $K$, đó là 1,2 phần trăm. Hãy nhớ con số này, ta sẽ cần nó ở @sec:sqz-budget.

## Thung lũng dời chỗ {#sec:sqz-valley}

Điều này có nghĩa gì trong hỗn hợp? @fig:sqz-valley-moves-with-t có năng lượng Gibbs của một mol nitơ cùng ba mol hydrogen ở 100 atmôtphe, dọc theo độ tiến triển của phản ứng, như Chương 12 đã vẽ (@sec:ext-valley).

::: figure fig:sqz-valley-moves-with-t {fig=p3-13-valley-moves-with-t width=1}
Một hỗn hợp ở 100 atmôtphe và ba nhiệt độ. Độ nghiêng của con đường đổi dấu, và điểm thấp nhất trượt về phía điểm đầu. Nó không nhảy.
:::

Ở 183 °C, hằng số đi qua 1. Ở nhiệt độ ấy trong bình chẳng có gì xảy ra. Hằng số bằng 1 hay không là do ta chọn 1 bar làm trạng thái chuẩn, mà chất khí thì không biết bar là gì. Ở 450 °C, hằng số là $5 \times 10^{-5}$, thế mà ở 100 atmôtphe một phần sáu khối khí vẫn là ammonia. Hằng số nhỏ đến vậy, sao có thể thế được? Đó là nhờ áp suất, và áp suất là câu hỏi tiếp theo.

::: check chk:k-and-temperature
1. @fig:sqz-check-slope có ba phản ứng. Phản ứng nào thu nhiệt? Phản ứng nào toả nhiều nhiệt nhất?
2. Hãy đọc hai điểm trên đường A và tính nhiệt của nó.
3. Một phản ứng có $\Delta H^\circ = 0$ và $K = 10$ ở 300 K. $K$ bằng bao nhiêu ở 600 K? Cái gì đẩy phản ứng này đi?
4. "Hơi nóng có lợi cho phản ứng thu nhiệt, vì phản ứng ấy cần nhiệt." Phần nào của câu này đúng, và nói bằng entropy thì lí do là gì?
:::

::: figure fig:sqz-check-slope {fig=p3-13-check-slope width=0.9}
Dùng cho câu 1 và câu 2. Ba phản ứng tự đặt ra, A, B và C.
:::

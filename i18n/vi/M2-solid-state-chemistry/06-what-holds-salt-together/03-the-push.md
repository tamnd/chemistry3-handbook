---
title: Lực đẩy, suy ra từ một lần nén
source: content/M2-solid-state-chemistry/06-what-holds-salt-together/03-the-push.md
source_hash: 030b3893
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai dạng cho một lực đẩy {#sec:hld-two-shapes}

Các điện tích hút nhau, và phải có cái gì chặn chúng lại. Khi đám mây electron của hai ion bắt đầu chồng lên nhau, năng lượng tăng rất dốc. Ở @sec:cyc-how-sudden, lực đẩy có dạng $b/r^n$, và số mũ Born $n$ lấy từ một bảng: với muối là 8. Bảng ghi một số tròn cho mỗi loại ion. Không phép đo nào trên muối góp vào con số ấy.

Ở đây có hai điều chưa ổn. Con số ấy là đi vay. Và thuyết lượng tử không cho lí do nào để có một luỹ thừa của $r$. Càng ra ngoài, đám mây electron càng loãng đi theo hàm mũ, vậy chỗ chồng lên nhau của hai đám mây cũng phải như thế. Năm 1932, Max Born và Joseph Mayer viết lực đẩy theo dạng này [@bornmayer1932]:

$$ E(r) = -\frac{M_\mathrm{A}C\,\lvert z_+z_-\rvert}{r} + b\,\mathrm{e}^{-r/\ell}. $$ {#eq:hld-born-mayer}

Độ dài $\ell$ nói lực đẩy tắt nhanh đến đâu. Cứ thêm một đoạn $\ell$ thì nó chỉ còn khoảng 37 %. Với nhiều muối, $\ell$ vào khoảng 30 pm, chừng một phần chín khoảng cách giữa các ion. Độ dài nhỏ nghĩa là ion cứng.

::: figure fig:hld-two-kinds {fig=m2-06-two-kinds-of-push width=1}
Năng lượng của muối với hai dạng của lực đẩy. Cả hai đều có điểm thấp nhất ở khoảng cách đo được, vì chúng tôi đặt nó ở đó. Hai độ sâu chênh nhau 10 kJ/mol.
:::

Ở đáy đường cong, lực hút và lực đẩy giữ nhau. Cũng như ở @der:cyc-born-lande, điều đó cho biết độ sâu. Với hàm mũ, độ sâu là

$$ E = -\frac{M_\mathrm{A}C\,\lvert z_+z_-\rvert}{r_0}\left(1-\frac{\ell}{r_0}\right). $$ {#eq:hld-born-mayer-bottom}

Vậy $\ell/r_0$ đã thế chỗ của $1/n$. Dạng này tốt hơn, nhưng chúng ta vẫn cần một con số. Không có bảng thì lấy nó ở đâu?

## Nén nó khó đến đâu? {#sec:hld-squeeze}

Hãy ép một tinh thể từ mọi phía. Các ion lại gần nhau hơn, và lực đẩy chống lại. Lực đẩy dốc cho một tinh thể hầu như không nhúc nhích. Vậy con số chúng ta cần nằm ẩn trong một đại lượng đo được bằng một máy ép và một cái thước.

::: definition def:hld-bulk-modulus (Môđun nén khối) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Môđun nén khối** $B$ cho biết một chất rắn hay chất lỏng khó nén từ mọi phía đến đâu. Đó là áp suất chia cho phần thể tích bị mất, tính cho một mất mát nhỏ:
$$ B = -V\,\frac{\mathrm{d}P}{\mathrm{d}V}. $$
Đơn vị của nó là đơn vị áp suất, GPa. Một GPa là 10 000 bar.
:::

Muối có $B = \qty{23.7}{GPa}$ ở 25 °C [@decker1972]. Nếu muốn lấy đi 1 % thể tích của nó, bạn cần khoảng 1 % của số này, tức 0,24 GPa, hay 2400 bar. Không khí quanh bạn ép với một bar, và nó lấy của muối một phần trong 237 000.

::: figure fig:hld-squeeze-curve {fig=m2-06-squeeze-a-crystal width=1}
Thể tích của muối dưới áp suất ở 25 °C, tính bằng phần của thể tích ban đầu. Các chấm lấy từ những phép đo bằng tia X [@decker1972]. Chấm cuối cùng nằm ngoài vùng đã đo. Đường thẳng giữ nguyên môđun nén khối lúc đầu. Đường cong là một mô hình của chúng tôi, trong đó $B$ tăng 4 GPa cho mỗi GPa.
:::

Các chấm sớm rời khỏi đường thẳng. Càng nén thì càng khó nén thêm, đúng như người ta dự đoán ở một lực đẩy leo dốc nhanh. Trong @lab:hld-squeeze bạn sẽ tự tìm ra số 23,7 từ các chấm.

## Từ phép nén đến số mũ {#sec:hld-from-squeeze}

Một đường cong có độ sâu và độ cong. Độ sâu là năng lượng. Độ cong ở đáy cho biết tinh thể khó nén đến đâu.

::: figure fig:hld-slope {fig=m2-06-slope-and-curve width=1}
Hai điều trong một đường cong. (a) Cùng độ sâu, hai độ cong: đường hẹp là tinh thể cứng. (b) Cùng độ cong, hai độ sâu. Đây là hình vẽ, không phải số đo.
:::

::: derivation der:hld-born-exponent (Số mũ Born từ môđun nén khối) {lean="none: một mô hình vật lí có một con số đo được ở đầu vào; phần giải tích được viết đầy đủ"}
*Bước 1. Từ thể tích sang khoảng cách.* Gọi $V$ là thể tích của một mol. Khi mọi khoảng cách lớn lên cùng một số lần, $V$ thay đổi theo $r^3$. Vậy
$$ \frac{\mathrm{d}V}{\mathrm{d}r} = \frac{3V}{r}. $$

*Bước 2. Khó nén tức là năng lượng cong nhiều.* Ở nhiệt độ thấp, áp suất là $P = -\mathrm{d}E/\mathrm{d}V$. Hãy đặt nó vào định nghĩa của $B$:
$$ B = V\,\frac{\mathrm{d}^2E}{\mathrm{d}V^2}. $$

*Bước 3. Chuyển sang $r$.* Ở đáy, đạo hàm bậc nhất của $E$ bằng 0, nên chỉ còn đạo hàm bậc hai, và mỗi $\mathrm{d}V$ đem theo một hệ số $3V/r_0$:
$$ B = V\,\frac{E''(r_0)}{(3V/r_0)^2} = \frac{r_0^2\,E''(r_0)}{9V}. $$

*Bước 4. Độ cong khi lực đẩy là một luỹ thừa.* Hãy viết $E = -A/r + b/r^n$. Đáy ở $r_0$ đòi hỏi $b = A\,r_0^{\,n-1}/n$. Khi đó
$$ E''(r_0) = -\frac{2A}{r_0^3} + \frac{(n+1)A}{r_0^3} = \frac{(n-1)A}{r_0^3}. $$

*Bước 5. Ghép lại.* $A/r_0$ là độ lớn của phần hút, $\lvert E_\text{hút}\rvert$. Vậy $9VB = (n-1)\,\lvert E_\text{hút}\rvert$, và
$$ n = 1 + \frac{9VB}{\lvert E_\text{hút}\rvert}. $$ {#eq:hld-exponent}

*Với hàm mũ*, bước 4 cho $E''(r_0) = (r_0/\ell - 2)\,A/r_0^3$, và do đó
$$ \frac{r_0}{\ell} = 2 + \frac{9VB}{\lvert E_\text{hút}\rvert}. $$ {#eq:hld-length}
:::

Bước 2 bỏ qua chuyển động của các ion. Ở nhiệt độ phòng, nó thêm một chút vào áp suất, nên số $n$ của chúng ta không chính xác hẳn.

::: example ex:hld-exponent (Số mũ của muối từ một máy ép)
Một mol muối chiếm $V = \qty{27.01}{cm^3}$. Có một điều tiện lợi: một GPa nhân với một cm³ là một kJ. Vậy
$$ 9VB = 9 \times \qty{27.01}{} \times \qty{23.7}{} = \qty{5761}{kJ/mol}. $$
Phần hút là 861,0 kJ/mol. @eq:hld-exponent cho
$$ n = 1 + \frac{5761}{\qty{861.0}{}} = \qty{7.7}{}. $$
Bảng ghi 8. Một máy ép và một danh sách các ion nói cùng một điều.

Ước tính của năng lượng là $-861{,}0 \times (1 - 1/7{,}69) = \qty{-749}{kJ/mol}$. Với số tròn 8 thì đó là −753.
:::

::: example ex:hld-exponential (Vẫn lần nén ấy, dạng kia)
@eq:hld-length cho $r_0/\ell = 2 + 6{,}69 = 8{,}69$. Vậy $\ell = 282{,}0/8{,}69 = \qty{32.4}{pm}$, và
$$ E = -\qty{861.0}{} \times \left(1 - \frac{1}{\qty{8.69}{}}\right) = \qty{-762}{kJ/mol}. $$
Chiếc thang làm từ các lượng nhiệt cho −787 (@sec:cyc-one-ladder). Dạng tốt hơn đã rút khoảng hở từ 38 xuống 25 kJ/mol, và không con số nào được chọn để khớp với một năng lượng.
:::

## Sáu muối {#sec:hld-six-salts}

Đó có phải là may không? Hãy lấy sáu muối mà cạnh ô mạng và môđun nén khối được đo ở gần độ không tuyệt đối [@doll1997].

| Muối | $r_0$, pm | $B$, GPa | phần hút | $n$ | $\ell$, pm | ước tính với $\ell$ | từ nhiệt |
| --- | --: | --: | --: | --: | --: | --: | --: |
| $\ce{LiF}$ | 200,5 | 69,9 | 1211 | ? | ? | 1039 | 1046 |
| $\ce{LiCl}$ | 255,3 | 35,4 | 951 | 7,7 | 29,3 | 842 | 861 |
| $\ce{NaF}$ | 230,4 | 51,4 | 1054 | 7,5 | 27,2 | 929 | 928 |
| $\ce{NaCl}$ | 279,8 | 26,6 | 868 | 8,3 | 30,2 | 774 | 787 |
| $\ce{KF}$ | 265,6 | 34,2 | 914 | 8,6 | 27,7 | 819 | 826 |
| $\ce{KCl}$ | 312,4 | 19,7 | 777 | 9,4 | 30,1 | 702 | 718 |

Các năng lượng tính bằng kJ/mol và không ghi dấu trừ. Hai ô còn trống của $\ce{LiF}$ là dành cho bạn (@exr:hld-lithium-fluoride).

::: figure fig:hld-six {fig=m2-06-six-salts-again width=1}
Ba cách ước tính lệch bao nhiêu so với giá trị từ nhiệt. Với $n$ lấy từ bảng, chúng hụt 3 đến 6 %, với lực đẩy hàm mũ thì hụt khoảng 2 % hoặc ít hơn.
:::

Hãy nhìn cột $\ell$. Các khoảng cách đi từ 200 đến 312 pm, mà $\ell$ vẫn ở giữa 27 và 30 pm. Số mũ $n$ thì lang thang từ 6 đến 9. Con số nào giữ nguyên từ muối này sang muối khác thì đã bắt được một điều gì đó của lực đẩy thật. Con số nào lang thang thì phải đi tra bảng.

Có một điều phải nói thật. Các lượng nhiệt ứng với 25 °C, còn các khoảng cách ứng với vài kelvin. Khoảng cách lúc lạnh thì ngắn hơn, và kết quả tốt một phần là nhờ đó: với $\ce{NaCl}$, nó làm phần hút lớn thêm 7 kJ/mol.

## Lực hút gấp bốn {#sec:hld-magnesia}

::: example ex:hld-magnesia (Điện tích gấp đôi làm gì với magnesium oxide)
$\ce{MgO}$, magnesium oxide (magie oxit), có hình mẫu của muối, $r_0 = \qty{210.65}{pm}$ [@swanson1953a], và các điện tích 2 và 2. Phần hút của nó là
$$ \qty{1.7476}{} \times \frac{138935 \times 4}{\qty{210.65}{}} = \qty{4611}{kJ/mol}, $$
gấp 5,4 lần của muối. Các điện tích đem lại hệ số 4, còn khoảng cách đem lại hệ số 1,34.

Với $n = 7$, ước tính là 3952 kJ/mol, và với $\ell = \qty{32}{pm}$ là 3910. Hai dạng chênh nhau 42 kJ/mol. Ở muối chúng chênh nhau 10. Chúng ta không nói được dạng nào đúng, vì không cốc nào chứa được ion oxide tự do, và ở chỗ ấy chiếc thang cần một con số tính ra (@sec:pul-second-electron). Trong @exr:hld-magnesia-squeezed bạn hỏi phép nén.
:::

::: check chk:the-push
@fig:hld-check-harder cho thấy ba muối mất thể tích ra sao dưới áp suất. Đó là $\ce{LiF}$, $\ce{NaCl}$ và $\ce{KCl}$ ở gần độ không tuyệt đối.

1. Đường nào là $\ce{LiF}$? Hãy lấy lí do từ các khoảng cách, đừng lấy từ bảng.
2. Ở 1 GPa, đường B mất 3,8 %. Môđun nén khối vào khoảng bao nhiêu?
:::

::: figure fig:hld-check-harder {fig=m2-06-check-harder-salt width=1}
Ba muối dưới áp suất. Các đường thẳng, tính từ môđun nén khối ở 4,2 K [@doll1997].
:::

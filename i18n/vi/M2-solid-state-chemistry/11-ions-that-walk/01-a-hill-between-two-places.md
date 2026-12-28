---
title: Một ngọn đồi giữa hai chỗ
source: content/M2-solid-state-chemistry/11-ions-that-walk/01-a-hill-between-two-places.md
source_hash: 04264290
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nghĩ đến một ion sodium trong muối. Sáu ion chloride giữ nó từ sáu phía. Nó không bao giờ đứng yên, vì mỗi giây nó dao động quanh chỗ của mình hơn một nghìn tỉ lần. Nó có đi khỏi đó được không?

## Không ion nào bay xuyên qua {#sec:hop-no-flight}

Trong một tinh thể hoàn hảo thì không. Mọi chỗ của sodium quanh nó đều đầy, và không ion nào chiếm chỗ của ion khác mà không mất gì. Nhưng một tinh thể thật có vài chỗ trống (@def:vac-vacancy). Giả sử một chỗ trống nằm ngay cạnh ion của chúng ta. Bây giờ nó có nơi để đến.

Quãng ấy ngắn, chỉ 399 pm, vậy mà vẫn khó đi. Hai ion chloride đứng sát hai bên đoạn thẳng nối hai chỗ. Thật ra ion đi hơi vòng: nó chui qua một hình tam giác gồm ba ion chloride để vào một hốc nhỏ của kiểu xếp (@sec:hol-all-small). Từ đó nó chui qua một hình tam giác thứ hai để vào chỗ trống.

Hãy nhìn thẳng vào hình tam giác ấy (@fig:hop-window). Trong tinh thể, một ion chloride và một ion sodium cách nhau 282 pm, tính từ tâm đến tâm. Ở giữa hình tam giác chỉ có 230 pm. Vậy ion phải đẩy ba ion chloride dạt ra. Việc này tốn năng lượng, và năng lượng ấy phải lấy từ nhiệt.

::: figure fig:hop-window {fig=m2-11-hill-and-window width=1}
Bên trái: một ion, một lối hẹp và một chỗ trống, bên dưới là năng lượng. Bên phải: điểm hẹp nhất trên lối đi trong muối. Vòng nét đứt là một ion sodium đúng cỡ thật của nó.
:::

Vậy có một ngọn đồi giữa hai thung lũng. Hai thung lũng là hai chỗ, còn đỉnh đồi là cái cửa sổ. Với một chỗ trống của sodium trong muối, ngọn đồi cao 0,80 eV, tức 77,2 kJ/mol [@dreyfus1962].

::: definition def:hop-hopping (Sự nhảy của ion) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự nhảy của ion** là cách ion đi qua một chất rắn. Một ion dao động rất lâu ở chỗ của nó. Thỉnh thoảng nó nhận đủ năng lượng từ nhiệt, vượt qua ngọn đồi để đến một chỗ còn trống bên cạnh, rồi ở lại đó. Năng lượng từ thung lũng lên đến đỉnh đồi là $E_\mathrm{m}$, năng lượng của chuyển động.
:::

Có hai cách nói cần để ý. *Ion nhảy* và *chỗ trống nhảy* chỉ cùng một sự kiện. Khi ion sang phải thì chỗ trống sang trái. Chúng ta thường đi theo chỗ trống, vì nó có thể đi tiếp ngay, còn ion thì phải đợi một chỗ trống khác đến.

## Thử nhiều lần, nhảy ít lần {#sec:hop-tries}

Bao lâu thì nhảy được một lần? Hãy coi mỗi dao động về phía cửa sổ là một lần thử. Con số điển hình là $10^{13}$ lần thử trong một giây [@good2011]. Phần lớn đều hỏng. Tỉ lệ có đủ năng lượng là thừa số Boltzmann của ngọn đồi (@eq:bol-factor). Vậy số cú nhảy trong một giây là
$$ \Gamma = \nu_0\,\mathrm{e}^{-E_\mathrm{m}/k_\mathrm{B}T} , $$ {#eq:hop-rate}
trong đó $\nu_0$ là số lần thử trong một giây. Bạn biết dạng này rồi. Đó là định luật Arrhenius (@eq:fas-arrhenius), cho một phản ứng mà trong đó không có gì thay đổi ngoài cái chỗ.

::: example ex:hop-hops (Một ngọn đồi 0,80 eV)
*Với $10^{13}$ lần thử trong một giây, một chỗ trống trong muối nhảy bao nhiêu lần ở 300 K, và bao nhiêu lần ở 1000 K?*

*Năng lượng của nhiệt.* $k_\mathrm{B}T$ là 0,02585 eV ở 300 K và 0,08617 eV ở 1000 K.

*Số mũ.* $0{,}80/0{,}02585 = 30{,}95$, và $0{,}80/0{,}08617 = 9{,}284$.

*Các cú nhảy.*
$$ \begin{aligned} \Gamma(\qty{300}{K}) &= 10^{13} \times \mathrm{e}^{-\qty{30.95}{}} = \qty{0.36}{s^{-1}} , \\ \Gamma(\qty{1000}{K}) &= 10^{13} \times \mathrm{e}^{-\qty{9.284}{}} = \qty{9.3e8}{s^{-1}} . \end{aligned} $$

Vậy khi lạnh, khoảng ba giây mới có một cú nhảy, còn khi nóng thì mỗi giây có gần một tỉ cú.

*Nhìn lại.* Nhiệt độ tăng gấp 3,3 lần, còn số cú nhảy tăng gấp 2,5 tỉ lần. Một hàm mũ làm được điều đó. Và ngay ở 1000 K, 11 000 lần thử mới có một lần nhảy được. Gần như lúc nào ion cũng ở nhà.
:::

::: figure fig:hop-tries {fig=m2-11-tries-and-hops width=1 interactive=tries-and-hops}
Ngọn đồi của muối bên cạnh năng lượng $k_\mathrm{B}T$, vẽ theo cùng một tỉ lệ. Trong hình động, bạn chọn ngọn đồi và nhiệt độ.
:::

Hãy thử những ngọn đồi khác trong hình động, hoặc xem @fig:hop-hills. Ở 300 K, một ngọn đồi 0,10 eV cho ion nhảy $2 \times 10^{11}$ lần trong một giây. Với 1,2 eV thì năm tháng nó mới nhảy một lần. Chất rắn này để các ion của nó chạy, chất rắn kia giữ chúng lại mãi. Giữa hai chất chỉ là một thừa số mười hai trong một con số nhỏ.

::: figure fig:hop-hills {fig=m2-11-hops-against-temperature width=1}
Số cú nhảy trong một giây với bốn ngọn đồi. Trục bên dưới chia đều theo $1/T$, nhờ vậy mỗi ngọn đồi cho một đường thẳng. Mọi đường đều xuất phát từ số lần thử, ở tận cùng bên trái.
:::

## Tìm ngọn đồi từ hai tốc độ {#sec:hop-find-hill}

Không ai nhìn thấy một ngọn đồi. Nhưng người ta đo được tốc độ ở hai nhiệt độ rồi chia cho nhau. Khi ấy số lần thử mất đi, và cái còn lại là
$$ E_\mathrm{m} = \frac{k_\mathrm{B}\ln(\Gamma_2/\Gamma_1)}{1/T_1 - 1/T_2} . $$ {#eq:hop-two-rates}
Đây là dạng hai điểm mà bạn đã biết từ các phản ứng (@eq:fas-arrhenius-two-point), với $k_\mathrm{B}$ thay cho $R$, vì ở đây ta tính cho một ion chứ không phải cho một mol.

Có một quy tắc để tính nhẩm. Ở 300 K, cứ thêm 0,060 eV thì các cú nhảy hiếm đi mười lần. Ở 1000 K thì phải thêm 0,198 eV. Vậy những khác biệt nhỏ giữa các ngọn đồi có ảnh hưởng nhất khi trời lạnh.

::: figure fig:hop-check-hill {fig=m2-11-check-which-hill width=0.8}
Số cú nhảy trong một giây của hai ion trong hai chất rắn.
:::

::: check chk:hop-which-hill
1. Đường nào trong @fig:hop-check-hill thuộc về ngọn đồi cao hơn?
2. Ngọn đồi của A cao bao nhiêu? Đọc hai đầu của đường và dùng @eq:hop-two-rates.
3. Hai đường có gặp nhau ở một nhiệt độ cao nào đó không? Điều ấy nói gì về số lần thử?
4. Một người bạn nói: "Ở 300 K ion không có đủ năng lượng cho ngọn đồi, nên nó không bao giờ nhảy." Bạn trả lời thế nào?
:::

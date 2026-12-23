---
title: Bài tập
source: content/Q1-quantum-chemistry/08-helium/exercises.md
source_hash: 32907e97
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể tốn cả một buổi tối, và phần lời giải có gợi ý cho mỗi bài ba sao. Hãy đoán đáp án trước khi tính, và viết phỏng đoán ra. Lúc nào bạn cũng có thể dùng $1\ E_\mathrm{h} = 27{,}2114$ eV và $1\ a_0 = 52{,}918$ pm.

## Những bước đầu tiên

::: exercise exr:hli-lithium-ion {level=1 kind=computation}
Ion Li⁺ có ba proton và hai electron.

- *(a)* Hãy tìm năng lượng của nó với lực đẩy trung bình, khi các đám mây không thay đổi.
- *(b)* Hãy tìm năng lượng của nó với kích thước tốt nhất của đám mây.
- *(c)* Hai cái giá trong bảng là 75,640 eV và 122,454 eV [@kramida2024]. Sau mỗi bước còn thiếu bao nhiêu?
:::

::: exercise exr:hli-which-function {level=1 kind=computation}
Người ta đã thử bốn hàm cho Li⁺. Có người làm lẫn lộn các kết quả: $-7{,}2487$; $-9{,}0000$; $-7{,}2682$ và $-7{,}2227$ hartree. Các hàm là:

- **P:** không có lực đẩy nào, và lời giải của phần còn lại;
- **Q:** một đám mây có kích thước tốt nhất;
- **R:** hai kích thước, viết theo cả hai cách;
- **S:** một kích thước và một số hạng có $r_{12}$.

- *(a)* Con số nào thuộc về hàm nào?
- *(b)* Bước nào là "trong và ngoài"? Ở đây, bước ấy được lợi nhiều hơn hay ít hơn ở helium (@fig:hli-what-each-step-wins)?
- *(c)* Năng lượng đo được là $-198{,}094$ eV. Trong bốn con số, những số nào không được phép so theo quy tắc "thấp hơn là tốt hơn"?
:::

::: exercise exr:hli-first-price {level=1 kind=computation}
*Trước khi tính.* Một ion có bảy proton và hai electron. Cái giá của electron thứ nhất gần 100, gần 500 hay gần 1000 eV? Hãy viết ra bạn đã đoán thế nào.

- *(a)* Hãy tính cái giá bằng @eq:hli-row.
- *(b)* Electron thứ hai tốn bao nhiêu?
- *(c)* Vì sao electron thứ nhất tốn ít hơn, dù cả hai ra khỏi cùng một đám mây?
:::

::: exercise exr:hli-third-electron {level=1 kind=computation}
Electron thứ ba của lithium (liti) phần lớn chuyển động ở bên ngoài một đám mây có hai electron (@fig:hli-problem-three-electrons).

- *(a)* Mỗi electron trong hai electron ở trong có $\zeta = 2{,}69$. Tỉ lệ nào của một đám mây ở trong nằm trong khoảng 1 bohr? Hãy dùng @eq:hli-cloud-charge.
- *(b)* Tính chung lại, điện tích nào đẩy và hút electron thứ ba ở 1 bohr, và điện tích nào khi nó ở xa bên ngoài?
- *(c)* Cái giá của electron thứ ba là 5,392 eV [@kramida2024]. Làm như với helium ở @sec:hli-not-the-nucleus, nhưng với $n = 2$: một nguyên tử một electron có cái giá này thì có điện tích nào?
- *(d)* Con số này *không* nói điều gì?
:::

::: figure fig:hli-problem-three-electrons {fig=q1-08-problem-three-electrons width=0.9}
Cho @exr:hli-third-electron. Điện tích tác dụng lên electron thứ ba của lithium ở khoảng cách $r$: ba proton trừ đi phần đám mây ở trong nằm gần hạt nhân hơn. Tính ra.
:::

## Hai ý cùng một lúc

::: exercise exr:hli-many-in-one-cloud {level=2 kind=derivation}
Chương 6 hỏi điều gì sẽ xảy ra nếu bao nhiêu electron cũng có thể ngồi ở 1s. Hãy cho $N$ electron dùng chung một hàm $\mathrm{e}^{-\zeta r}$ quanh điện tích $Z$.

- *(a)* Có bao nhiêu cặp electron?
- *(b)* Hãy viết ba hoá đơn cho $N$ electron.
- *(c)* Hãy chứng tỏ rằng kích thước tốt nhất là $\zeta = Z - \tfrac5{16}(N - 1)$ và năng lượng là $-\tfrac N2\zeta^2$.
- *(d)* Với $N$ nào thì $\zeta$ bằng 0? Điều đó có thể xảy ra ở một nguyên tử trung hoà, với $N = Z$, không?
:::

::: exercise exr:hli-sizes {level=2 kind=computation}
Lớp vỏ chứa nhiều điện tích nhất của một đám mây $\mathrm{e}^{-2\zeta r}$ nằm ở $1/\zeta$.

- *(a)* Hãy tìm khoảng cách này, tính bằng pm, cho H⁻, He, Li⁺ và Be²⁺, với một kích thước tốt nhất duy nhất.
- *(b)* Cả bốn đều có hai electron. Từ H⁻ đến Be²⁺, kích thước thay đổi bao nhiêu lần?
- *(c)* Với một trong bốn hệ này, một kích thước duy nhất là một hình ảnh kém. Đó là hệ nào, và vì sao?
:::

::: exercise exr:hli-virial {level=2 kind=derivation}
Ở kích thước tốt nhất của đám mây, chuyển động của helium có $+2{,}848$ hartree, còn lực hút và lực đẩy cộng lại có $-5{,}695$.

- *(a)* Tỉ số của hai con số là bao nhiêu?
- *(b)* Hãy chứng tỏ rằng đây không phải là tình cờ. Cho $\zeta$ là một kích thước kéo giãn cả hàm. Khi ấy chuyển động là $A\zeta^2$ và phần còn lại là $-B\zeta$, với $A$ và $B$ là hai số bất kì. Hãy tìm $\zeta$ tốt nhất.
- *(c)* Quy tắc này có đúng cả với @eq:hli-hylleraas không? Ở đó, cái gì phải giữ cố định trong khi bạn vặn $\zeta$?
- *(d)* Hãy thử nó với helium thật ở @sec:hli-three-costs.
:::

::: exercise exr:hli-rest-of-row {level=2 kind=data}
Hãy nhìn @fig:hli-rest-of-the-formula và bảng trong @ex:hli-row-of-ions.

- *(a)* Hãy tính phần còn lại theo phần trăm của cái giá, với He, C⁴⁺, Ne⁸⁺ và Ca¹⁸⁺. Công thức tốt nhất ở đâu?
- *(b)* Hãy bớt 1,5 eV, rồi so phần còn lại ở Ne⁸⁺ và ở Ca¹⁸⁺. Khi $Z$ tăng gấp đôi, nó tăng bao nhiêu lần? Đó là luỹ thừa bậc mấy của $Z$?
- *(c)* Hãy ước lượng phần còn lại của Mg¹⁰⁺, với $Z = 12$, rồi ước lượng cái giá của electron thứ nhất.
:::

::: exercise exr:hli-lithium-minus {level=2 kind=context views=true}
Một nguyên tử lithium có giữ được electron thứ tư không?

- *(a)* Hãy vẽ Li⁻ theo ba cách nhìn: thứ bạn sẽ đo, các đám mây, và một dòng kí hiệu cho biết mỗi electron ở đâu.
- *(b)* Hai electron ở trong một đám mây nhỏ và chặt. Khi hai electron kia ở xa bên ngoài, chúng còn thấy điện tích nào? Chúng gợi cho bạn nhớ đến ion nào của chương này?
- *(c)* Một nguyên tử lithium trả lại 0,618 eV khi nó nhận một electron [@pubchem2026]. H⁻ được giữ với 0,754 eV. Vì sao con số thứ nhất nhỏ hơn, dù hai hình ảnh giống nhau?
- *(d)* Hãy dùng cũng hình ảnh ấy cho helium. Vì sao He không nhận electron thứ ba?
:::

::: exercise exr:hli-hydride-in-salt {level=2 kind=context}
Có những muối chứa ion H⁻. Trong một tinh thể sodium hydride (natri hiđrua), NaH, hai hạt nhân cạnh nhau cách nhau 244 pm [@cod9008680]. (Đây là một bài tập trên giấy. Muối này phản ứng dữ dội với nước, và không ai cần đến nó để làm một phép tính.)

- *(a)* Ở ion tự do, đám mây lỏng có $b = 0{,}283$. Lớp vỏ chứa nhiều điện tích nhất của nó ở đâu, tính bằng pm?
- *(b)* Ion sodium chiếm khoảng 100 pm trong 244 pm. Còn lại bao nhiêu chỗ cho H⁻?
- *(c)* Tinh thể đã làm gì với ion này? Hoá đơn nào trong ba hoá đơn đã tăng, và cái gì trả cho nó?
- *(d)* Ion tự do mất electron với 0,754 eV. Đó là ánh sáng nào? Vì sao bạn nghĩ rằng ion ở trong muối cần những photon có năng lượng cao hơn?
:::

## Cho một buổi tối dài

::: exercise exr:hli-by-shells {level=3 kind=derivation}
Hãy tính năm phần tám theo một cách thứ hai, với câu "cái nào ở xa hơn thì cái ấy được tính".

- *(a)* Vì sao lực đẩy trung bình của hai lớp vỏ có bán kính $r_1 < r_2$ bằng $1/r_2$?
- *(b)* Hãy viết trung bình của $1/r_{12}$ thành một tích phân qua mọi cặp có $r_1 < r_2$, và nói vì sao bạn được phép nhân đôi nó.
- *(c)* Hãy làm tích phân ở trong. Bạn đã gặp kết quả rồi.
- *(d)* Hãy làm tích phân ở ngoài, và tìm ra $\tfrac5{16}\zeta$ cho một nửa.
:::

::: exercise exr:hli-critical-charge {level=3 kind=derivation}
Hãy cho hạt nhân có điện tích $Z$ bất kì, không chỉ là số nguyên.

- *(a)* Khi nào một electron tự rời đi? Hãy viết điều kiện cho hàm có một kích thước.
- *(b)* Hãy giải nó. $Z$ nhỏ nhất là bao nhiêu?
- *(c)* Hãy dùng @eq:hli-two-knobs với $t = 0{,}6$ và $Z = 1$. Ion nằm thấp hơn $-0{,}5$ hartree bao nhiêu?
- *(d)* Vẫn với $t$ ấy, hãy thử $Z = 0{,}98$ và $Z = 0{,}97$. Mỗi giá trị nằm ở phía nào của ranh giới? Vì sao ranh giới thật còn thấp hơn nữa?
:::

::: exercise exr:hli-with-the-angle {level=3 kind=computation views=true}
Có người thử hàm
$$ \Phi = \mathrm{e}^{-\zeta(r_1 + r_2)}\,(1 + c\,r_1r_2\cos\theta_{12}), $$
trong đó $\theta_{12}$ là góc giữa hai electron, nhìn từ hạt nhân.

- *(a)* Đây là cách tránh nào, trong và ngoài hay trái và phải? $c$ phải dương hay âm?
- *(b)* Hãy vẽ xác suất của electron thứ hai trên một đường tròn quanh hạt nhân, với electron thứ nhất ở 0 độ. Hãy so đường cong của bạn với @fig:hli-dent-around-the-other. Ở gần 0 độ có gì khác?
- *(c)* Các giá trị tốt nhất cho $-2{,}8625$ hartree với helium. So với @ex:hli-second-step, hàm này được lợi bao nhiêu eV? @eq:hli-split được lợi bao nhiêu eV? Cả hai cộng lại còn để ngỏ bao nhiêu?
- *(d)* Hãy nói, mỗi ý một câu: hàm này trông thế nào trước mắt bạn, nó nói gì về hai electron, và kí hiệu nào mang tin mới.
:::

::: exercise exr:hli-fit-the-rest {level=3 kind=data}
Phần còn lại trong @ex:hli-row-of-ions lúc đầu phẳng rồi tăng. Hãy thử $R = u + wZ^4$ với hai con số $u$ và $w$.

- *(a)* Hãy dùng He và Ca¹⁸⁺ để tìm $u$ và $w$.
- *(b)* Công thức của bạn cho gì với C⁴⁺, O⁶⁺ và Ne⁸⁺? Hãy so sánh.
- *(c)* Với một electron nhanh ở 1s, thuyết tương đối làm mức thấp xuống. Độ thay đổi vào khoảng $\tfrac14\alpha^2Z^2$ của năng lượng $\tfrac12Z^2$ hartree của nó, với $\alpha = \tfrac1{137}$. Hãy đổi điều này thành một con số $w$, tính bằng eV. Nó có giống con số của bạn không?
- *(d)* Bạn sẽ dùng con số nào trong hai con số cho một ion có 50 proton? Ở đó bạn có tin công thức không?
:::

::: exercise exr:hli-two-lamps-in-one {level=3 kind=context}
Ánh sáng của một cái đèn chứa helium có hai bộ vạch (@fig:hli-problem-helium-tunes). Các vạch của bộ này không bao giờ có chung một mức với các vạch của bộ kia.

- *(a)* Hãy nâng một electron của helium lên. Theo Chương 6, có hai loại mức nào?
- *(b)* Các mức 1s2p của loại thứ nhất nằm cao hơn trạng thái thấp nhất 20,964 eV, và 1s3d của loại này nằm cao hơn 23,074 eV. Với loại thứ hai, các con số là 21,218 và 23,074 eV [@kramida2024]. Hai vạch nào hiện ra?
- *(c)* Một electron nhảy nhờ ánh sáng thì giữ nguyên spin. Hãy dùng điều này để giải thích vì sao có hai bộ vạch.
- *(d)* Có người nói rằng cái đèn chứa hai chất khí khác nhau, mỗi bộ vạch một chất. Phép thử nào sẽ phân định được?
- *(e)* Trong hình có một vạch không thuộc bộ nào, ở 469 nm. Nó đến từ He⁺. Đó là bước nhảy nào?
:::

::: figure fig:hli-problem-helium-tunes {fig=q1-08-problem-helium-tunes width=0.97}
Cho @exr:hli-two-lamps-in-one. Vài vạch mạnh của helium trong phần ánh sáng mà ta nhìn thấy, xếp thành ba hàng. Tính ra từ các mức [@kramida2024]. Chiều cao không nói gì về độ sáng của một vạch.
:::

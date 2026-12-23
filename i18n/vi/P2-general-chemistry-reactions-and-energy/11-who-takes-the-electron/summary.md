---
title: Tóm tắt
source: content/P2-general-chemistry-reactions-and-energy/11-who-takes-the-electron/summary.md
source_hash: 98c82265
translator: agent:vi-2026-12
reviewed_by: ""
---

Khi các đồng xu chạm nhau thì có gì mới? Bây giờ bạn trả lời được câu hỏi của trang đầu. Kẽm lúc nào cũng nhường được electron, và acid lúc nào cũng nhận được chúng. Chồng xu bắt chúng đi qua đèn trên đường từ bên này sang bên kia, như trong @fig:ele-summary-three-views.

::: figure fig:ele-summary-three-views {fig=p2-11-summary-three-views width=1}
Chồng xu ở đầu chương, nhìn theo ba cách. Hình giữa là một lớp. Trong đó có hai điều chúng tôi đoán: rằng $\ce{H+}$ lấy electron, và rằng không có gì khác lấy.
:::

Bảy câu giữ cả chương lại với nhau.

1. Số oxi hoá đếm electron như thể không cặp nào được dùng chung. Khi nó tăng, nguyên tử đã mất electron theo cách đếm này (@def:ele-oxidation-number).
2. Một nửa nhường electron, nửa kia nhận, và hai số phải bằng nhau. Chừng ấy là đủ để cân bằng phương trình (@der:ele-half-reactions).
3. Khi bạn tách hai nửa ra, electron đi qua dây dẫn, còn ion mang điện tích trong chất lỏng. Không electron nào bơi.
4. Sức điện động là hiệu của hai độ cao. Hai mươi độ cao trên một cái thang cho 190 pin, và không bao giờ bạn nhân một độ cao.
5. Sức điện động nhân với điện tích là năng lượng, và nhiều nhất những gì một pin cho được là năng lượng Gibbs của phản ứng trong đó.
6. Sức điện động đi theo *logarit* của các nồng độ. Vì thế một cục pin đứng vững nhiều ngày rồi tắt trong một đêm.
7. Một pin hết là một phản ứng ở trạng thái cân bằng.

## Các công thức và giới hạn của chúng

| Công thức | Số | Dùng được khi |
| ------------------------ | ------------ | ------------------------------ |
| $E^\circ = E^\circ_\mathrm{right} - E^\circ_\mathrm{left}$ | @eq:ele-right-minus-left | cả hai thế điện cực là của những nửa *nhận* electron, ở cùng nhiệt độ |
| $\Delta G = -zFE$ | @eq:ele-gibbs | không có dòng điện, hoặc dòng điện rất nhỏ; pin phải làm việc nặng thì cho ít hơn |
| $\ln K = \frac{zFE^\circ}{RT}$ | @eq:ele-k | $z$ là số electron trong đúng phương trình của $K$ ấy |
| $E = E^\circ - \frac{RT}{zF}\ln Q_\mathrm{r}$ | @eq:ele-nernst | không có dòng điện, và dung dịch đủ loãng để các ion không tác dụng lên nhau |
| $E = \frac{RT}{zF}(\ln K - \ln Q_\mathrm{r})$ | @eq:ele-distance | như trên |

Ở 25 °C, bạn có thể viết $\frac{\qty{0.05916}{V}}{z}\log$ thay cho $\frac{RT}{zF}\ln$. Công thức đầu có được nhờ ta đã chọn một số không. Công thức thứ hai là một định luật về năng lượng, và ba công thức còn lại vẫn là công thức thứ hai, ghép với các phương trình của Chương 5.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $E$ | sức điện động của pin, phải trừ trái, hoặc thế điện cực của một nửa, V | @sec:ele-the-push |
| $E^\circ$ | cũng như thế, với 1 mol/L mỗi ion và 1 bar mỗi khí, V | @sec:ele-zero |
| $z$ | số electron trong phương trình như đã viết, không có đơn vị | @sec:ele-why-the-same |
| $F$ | điện tích của một mol electron, C/mol | @sec:ele-an-hour |
| $\Delta G$, $\Delta G^\circ$ | năng lượng Gibbs của phản ứng, lúc này và ở điều kiện chuẩn, kJ/mol | @sec:ele-why-the-same |
| $K$, $Q_\mathrm{r}$ | hằng số cân bằng, và thương số của hỗn hợp lúc này, không có đơn vị | @sec:ele-flat |

## Cái thang bằng số {#sec:ele-ladder-in-numbers}

Đây là các bậc của @fig:ele-potential-ladder cùng với phương trình của chúng, ở 25 °C. Chúng tôi tính chúng từ các năng lượng Gibbs trong bảng của Cục Tiêu chuẩn Quốc gia Mỹ [@wagman1968]. Các kim loại ở trên cùng dễ nhường. Các chất ở vế trái tại cuối bảng dễ nhận.

| Nhận electron | $E^\circ$, V |
| ------------------------------------------------ | ------------ |
| $\ce{Na+ + e- -> Na}$ | −2,715 |
| $\ce{Mg^2+ + 2e- -> Mg}$ | −2,357 |
| $\ce{Al^3+ + 3e- -> Al}$ | −1,676 |
| $\ce{Zn^2+ + 2e- -> Zn}$ | −0,762 |
| $\ce{Fe^2+ + 2e- -> Fe}$ | −0,409 |
| $\ce{Pb^2+ + 2e- -> Pb}$ | −0,127 |
| $\ce{2H+ + 2e- -> H2}$ | 0 |
| $\ce{AgCl + e- -> Ag + Cl-}$ | 0,222 |
| $\ce{Cu^2+ + 2e- -> Cu}$ | 0,339 |
| $\ce{I2 + 2e- -> 2I-}$ | 0,534 |
| $\ce{O2 + 2H+ + 2e- -> H2O2}$ | 0,695 |
| $\ce{Fe^3+ + e- -> Fe^2+}$ | 0,769 |
| $\ce{Ag+ + e- -> Ag}$ | 0,799 |
| $\ce{Br2 + 2e- -> 2Br-}$ | 1,077 |
| $\ce{O2 + 4H+ + 4e- -> 2H2O}$ | 1,229 |
| $\ce{Cl2 + 2e- -> 2Cl-}$ | 1,360 |
| $\ce{MnO4- + 8H+ + 5e- -> Mn^2+ + 4H2O}$ | 1,512 |
| $\ce{PbO2 + 4H+ + SO4^2- + 2e- -> PbSO4 + 2H2O}$ | 1,687 |
| $\ce{H2O2 + 2H+ + 2e- -> 2H2O}$ | 1,763 |
| $\ce{F2 + 2e- -> 2F-}$ | 2,889 |

## Gấp sách lại

Hãy lấy một tờ giấy và trả lời mà không nhìn sách. Một tuần sau làm lại.

1. Vẽ theo trí nhớ một pin của kẽm và bạc, với mọi thứ di chuyển trong đó. Mỗi electron bắt đầu ở đâu, và dừng ở đâu?
2. Vì sao sức điện động không tăng gấp đôi khi bạn nhân đôi phương trình?
3. Pin của bạn chỉ 0,30 V, và $z$ là 2. Thương số của hỗn hợp còn phải tăng mười lần bao nhiêu lượt nữa thì đến cân bằng?
4. Một miếng bìa ướt phải có gì để chồng xu thắp sáng được đèn? Hãy kể hai thứ.

Câu trả lời thứ ba là mười, vì mỗi lượt tốn 29,6 mV. Các câu còn lại có ở @sec:ele-an-hour, @sec:ele-reading và @sec:ele-coins.

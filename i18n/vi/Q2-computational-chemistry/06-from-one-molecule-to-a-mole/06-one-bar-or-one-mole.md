---
title: Một bar hay một mol
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/06-one-bar-or-one-mole.md
source_hash: "15670790"
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương trình của bạn đã in ra một $G$. Cho bao nhiêu khí, trong bao nhiêu chỗ? Bậc cuối cùng này không có chút cơ học lượng tử nào. Nó có một logarit, và người ta nhầm dấu của logarit ấy suốt.

## Một mol trong hai căn phòng {#sec:ens-two-rooms}

Entropy của chuyển động bay có áp suất trong đó, như bạn thấy ở @eq:ens-fly. Các chương trình cho chất khí lấy 1 bar, và một số lấy 1 atm. Nhà hoá học có một dung dịch thì đếm bằng mol trên lít. Vậy một mol được cấp căn phòng nào?

::: figure fig:ens-a-mole-in-two-rooms {fig=q2-06-a-mole-in-two-rooms width=1}
Cùng một số phân tử trong hai căn phòng ở 298,15 K. Ở 1 bar, một mol khí chiếm 24,79 lít. Ở 1 mol/L, nó có một lít. Trong căn phòng nhỏ hơn, mỗi phân tử có ít chỗ hơn, nên entropy thấp hơn và $G$ cao hơn.
:::

::: derivation der:ens-standard-state (Từ 1 bar đến 1 mol/L) {lean="none: nó thay số vào entropy của chuyển động bay, và P6 có công thức ấy"}
1. Một mol khí loãng ở áp suất $p$ chiếm $V = RT/p$. Với $T = \qty{298.15}{K}$ và $p = \qty{1}{bar}$, đó là 24,79 lít.
2. Ta nén nó vào một lít và giữ nguyên nhiệt độ. Năng lượng của một chất khí loãng không đổi, và $H$ cũng không.
3. Số chỗ dành cho mỗi phân tử giảm đi 24,79 lần. Chuyển động quay và dao động không để ý đến các bức tường. Vậy $\Delta S = -R\ln 24{,}79$.
4. $G = H - TS$, nên
$$ G(\qty{1}{mol/L}) - G(\qty{1}{bar}) = RT\ln \qty{24.79}{} = \qty{7.96}{kJ/mol} \quad\text{ở 298,15 K.} $$ {#eq:ens-litre}
:::

::: example ex:ens-litre (Bar và atmosphere)
Một atmosphere là 1,01325 bar, nên một mol chiếm $24{,}79/1{,}01325 = \qty{24.47}{L}$.
$$ RT\ln \qty{24.47}{} = \qty{2.479}{kJ/mol}\times \qty{3.1973}{} = \qty{7.93}{kJ/mol}. $$

*Nhìn lại.* Từ 1 bar thì được 7,96 và từ 1 atm thì được 7,93 kJ/mol. Bước giữa bar và atmosphere chỉ là $RT\ln 1{,}01325 = \qty{0.03}{kJ/mol}$. Tài liệu của GoodVibes ghi bước từ 1 atm đến 1 mol/L là 1,89 kcal/mol [@goodvibes2026]. Con số 7,93 kJ/mol của chúng ta là 1,895 kcal/mol, nên hai con số lệch nhau chưa đến một phần trăm.
:::

## Đếm các phân tử {#sec:ens-count-molecules}

Bước này như nhau với mọi mol khí, dù là khí gì. Vì thế trong một phản ứng, chỉ có một điều quan trọng: *số* phân tử thay đổi ra sao. Ta viết $\Delta n$ cho số mol sản phẩm trừ đi số mol chất phản ứng.

::: law law:ens-change-of-state (Đổi trạng thái chuẩn) {lean="none: nó đếm số mol và dùng một logarit của phần chứng minh trên"}
Ở 298,15 K,
$$ \Delta G(\qty{1}{mol/L}) = \Delta G(\qty{1}{bar}) + \Delta n\times\qty{7.96}{kJ/mol}. $$ {#eq:ens-change}
:::

Khi hai thành một, $\Delta n = -1$, và phản ứng trông *tốt hơn* ở 1 mol/L, tốt hơn 7,96 kJ/mol. Điều này hợp lẽ: trong căn phòng nhỏ, các bạn cặp gặp nhau thường hơn. Khi một phân tử rã ra thành hai, căn phòng nhỏ hơn lại bất lợi cho nó. Với $\ce{CO + H2O -> CO2 + H2}$ thì không có gì thay đổi, vì hai phân tử đi vào và hai phân tử đi ra.

::: figure fig:ens-two-become-one {fig=q2-06-two-become-one width=1}
Hai phân tử kết lại với nhau, trong một phản ứng nghĩ ra cho hình này. Mỗi phân tử tự do leo lên 7,96 kJ/mol khi đi từ 1 bar đến 1 mol/L. Cả cặp cũng leo đúng chừng ấy, nhưng chỉ một lần. Vì thế $\Delta G$ giảm 7,96 kJ/mol.
:::

::: figure fig:ens-check-sign-of-seven {fig=q2-06-check-sign-of-seven width=1}
Ba phản ứng trong pha khí, dành cho câu hỏi thứ hai.
:::

## Vào trong nước {#sec:ens-into-water}

Chương 8 đưa các phân tử vào nước. Các bảng cho bước ấy phần lớn ghi "từ 1 mol/L trong khí đến 1 mol/L trong nước": phân tử đi từ một lít khí vào một lít dung dịch, và không có gì khác thay đổi. Còn $G$ của bạn cho chất khí thì thuộc về 1 bar. Vậy là thiếu một mũi tên.

::: figure fig:ens-gas-to-water-arrow {fig=q2-06-gas-to-water-arrow width=1}
Bốn mũi tên cho một phản ứng trong nước. Bên trên: chất khí, đầu tiên ở 1 bar, rồi ở 1 mol/L. Bên dưới: chính các phân tử ấy trong nước ở 1 mol/L. Đường đi qua chất khí và đường đi thẳng kết thúc ở cùng một chỗ, nên các con số của những mũi tên cộng lại khớp nhau.
:::

Bỏ mũi tên ấy ra thì mỗi phân tử sai 7,96 kJ/mol. Trong một phản ứng có $\Delta n = 0$, bạn sẽ không bao giờ nhận ra. Trong một phản ứng mà hai thành một, đó là một thừa số 24,79 trong hằng số.

Một chất lỏng có căn phòng riêng của nó. Nước tinh khiết có 55 mol trong một lít, và một mol có 1/55 lít thì không phải là chất khí có một lít. Khi đó có thêm một logarit nữa, và tập P3 có các quy tắc cho nó.

::: pitfall pit:ens-twice (Bước đi hai lần)
Một số chương trình tự đổi trạng thái chuẩn cho bạn khi bạn yêu cầu một dung môi, một số chỉ làm khi có từ khoá, và một số không bao giờ làm. Nếu bạn cộng 7,96 vào một con số đã có nó rồi, thì sai số lớn đúng bằng khi bạn quên mất nó. Hãy tìm áp suất hoặc nồng độ trong kết quả in ra, và viết nó cạnh mỗi $G$.
:::

::: check chk:one-bar-or-one-mole
1. Bạn có $\Delta G = \qty{-5.0}{kJ/mol}$ ở 1 bar và 298,15 K cho $\ce{A + B -> C}$. Ở 1 mol/L thì nó là bao nhiêu? Cặp ấy được ưu tiên nhiều hơn hay ít hơn?
2. @fig:ens-check-sign-of-seven có ba phản ứng. Khi đi từ 1 bar đến 1 mol/L, thay đổi của mỗi phản ứng có dấu gì?
3. Có người nói rằng $K_p$ thay đổi khi ta đổi từ bar sang atmosphere, vậy hoá học phụ thuộc vào đơn vị. Bạn trả lời thế nào?
:::

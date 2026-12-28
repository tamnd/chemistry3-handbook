---
title: Hai, ba, sáu
source: content/M2-solid-state-chemistry/07-from-molecule-to-band/01-two-three-six.md
source_hash: ded800ad
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy bắt đầu với những thứ bạn nhắm mắt cũng vẽ được, và nhìn chúng với một câu hỏi mới. Trong Q1 bạn hỏi phân tử nào bền. Bây giờ chỉ hỏi điều này: *các mức nằm ở đâu, và chúng không bao giờ nằm ở đâu?*

## Bốn vòng trên một thang {#sec:rtb-four-rings}

@fig:rtb-small-rings có các vòng gồm 3, 4, 6 và 10 nguyên tử như nhau. Tất cả có cùng $\alpha$ và cùng $\beta$. Các mức đậm giữ electron, nếu mỗi nguyên tử mang đến một electron.

::: figure fig:rtb-small-rings {fig=m2-07-levels-of-small-rings width=1}
Các mức của bốn vòng trên một thang. Hai vạch nằm cạnh nhau là hai mức có cùng năng lượng. Vòng nào cũng có số mức bằng số nguyên tử.
:::

Trước hết hãy đếm. Ba nguyên tử, ba mức. Mười nguyên tử, mười mức. Phải như thế, vì một orbital của vòng là một hỗn hợp các orbital của nguyên tử, và từ $N$ thứ bạn pha được $N$ hỗn hợp độc lập, không hơn và không kém.

Rồi hãy nhìn vào đáy. Cả bốn vòng đều có một mức ở $\alpha + 2\beta$, và không vòng nào xuống thấp hơn. Có phải tình cờ không? Hãy đứng về phía nguyên tử một lát. Nó có hai hàng xóm. Điều tốt nhất có thể xảy ra là cả hai hàng xóm mang cùng dấu với nó, và khi ấy electron được lợi một $\beta$ từ mỗi bên. Không thể được lợi hơn, vì không có hàng xóm thứ ba. *Năng lượng thấp nhất do số hàng xóm quyết định, không phải do độ dài của vòng.*

Phía trên cũng vậy. Trường hợp xấu nhất là cả hai hàng xóm mang dấu ngược lại, và điều này tốn một $\beta$ cho mỗi bên. Trong vòng ba thì không làm được. Cho nguyên tử thứ nhất dấu cộng, nguyên tử thứ hai dấu trừ, thì nguyên tử thứ ba không có câu trả lời nào ổn. Nó đứng cạnh cả hai. Vì vậy vòng ba dừng ở $\alpha - \beta$, còn các vòng có số nguyên tử chẵn đi lên đến $\alpha - 2\beta$.

::: informal (Mức này được lợi thì mức khác phải trả)
Cộng mọi mức của một vòng lại, và tổng là $N\alpha$. Bạn kiểm tra được điều này với từng cột của @fig:rtb-small-rings. Các mối nối giữa những nguyên tử đẩy các mức ra xa nhau, nhưng không dời trung bình của chúng. Vì vậy một chiếc thang đầy, với hai electron ở mỗi mức, không được lợi gì từ các mối nối.
:::

Câu cuối đáng để đọc lại. Trong helium (heli) mọi chỗ đều có người ngồi, và hai nguyên tử helium không giữ nhau. Một chuỗi đã hết chỗ cũng ở vào hoàn cảnh ấy. Bạn sẽ cần điều này trong Chương 8.

::: check chk:rtb-ring-of-four
::: figure fig:rtb-check-four {fig=m2-07-check-ring-of-four width=1}
Bốn cột, mỗi cột có bốn mức.
:::

1. Cột nào thuộc về vòng bốn nguyên tử?
2. Một trong những cột kia thuộc về một chuỗi hở có bốn nguyên tử. Cột nào? Hãy nghĩ đến nguyên tử đầu và nguyên tử cuối, chúng chỉ có một hàng xóm.
3. Cột nào không thể thuộc về bộ bốn nguyên tử như nhau nào, dù các mối nối thế nào đi nữa?
:::

## Tự tay thử quy tắc {#sec:rtb-by-hand}

Quy tắc cho vòng đến từ Q1, và ở đó nó có phần suy ra (@der:huc-ring). Cả chương này sẽ dựa vào nó, nên hãy tự tay thử nó một lần. Vòng bốn đủ nhỏ để làm việc ấy.

::: derivation der:rtb-ring (Các mức của một vòng, thử với bốn nguyên tử) {lean="none: nhắc lại từ @der:huc-ring và thử ở đây với bốn nguyên tử"}
Quy tắc nói $E_j = \alpha + 2\beta\cos(2\pi j/N)$. Với $N = 4$, các góc là 0°, 90°, 180° và 270°. Các cosin là 1, 0, −1 và 0, và các mức là
$$ \alpha + 2\beta, \qquad \alpha, \qquad \alpha - 2\beta, \qquad \alpha. $$

Bây giờ đến phép thử. Một orbital có năng lượng $E$ nếu ở *mỗi* nguyên tử, hai hàng xóm nhân với $\beta$ cho ra $(E - \alpha)$ lần con số của chính nguyên tử ấy. Hãy đi một vòng quanh hình vuông với bốn con số.

- $(1, 1, 1, 1)$: nguyên tử nào cũng có số 1, và các hàng xóm của nó cộng lại bằng 2. Vậy $E - \alpha = 2\beta$.
- $(1, -1, 1, -1)$: các hàng xóm của một số 1 cộng lại bằng $-2$. Vậy $E - \alpha = -2\beta$.
- $(1, 0, -1, 0)$: các hàng xóm của số 1 là hai số 0. Các hàng xóm của một số 0 là 1 và $-1$, cộng lại bằng 0. Vậy $E - \alpha = 0$.
- $(0, 1, 0, -1)$: vẫn như thế, quay đi một nguyên tử. Lại có $E = \alpha$.

Bốn orbital khác nhau, bốn mức, và tất cả đều nằm đúng chỗ quy tắc nói.
:::

Việc này mất một phút. Nếu thích, hãy làm cả với vòng sáu: $(2, 1, -1, -2, -1, 1)$ có năng lượng $\alpha + \beta$. Hãy thử ở nguyên tử mang số 2, rồi ở nguyên tử mang số 1.

Trong orbital thứ ba và thứ tư còn giấu một điều nữa. Chúng có cùng năng lượng, và orbital này là orbital kia dời đi một nguyên tử. Hãy coi chúng như hai làn sóng chạy quanh vòng, một làn sang trái và một làn sang phải. Làn sóng chạy sang trái có cùng năng lượng với ảnh gương của nó. Vì thế các mức đi thành cặp, và điều ấy vẫn đúng với một vòng có một triệu nguyên tử.
